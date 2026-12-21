// Test of the Week 3 Review app (app/index.html, or the live /review/gate/ page) in headless Chrome, at phone and
// desktop size, in light and dark. In every topic of all six parts it answers each keyed question (GATE, similar
// GATE, checks, practice) with its key, one check wrong on purpose, presses Evaluate and checks the score, the
// wrong-answer card and its solution, the maths, sideways scrolling and the topic segments. Then the practice paper:
// six sets, 18/18/18/18/18/10 questions; one set answered with one wrong, one left blank, evaluated, and each
// question's worked solution shown (open on the wrong and blank ones). Square corners, 16px text fields.
// Firebase is never reached: the host is mapped to 127.0.0.1 and every request is answered by a local route; the
// writes the page tries are recorded and must all go to gate_week3_review or gate_sessions.
// Fails on any console error; writes screenshots.
// Run: NODE_PATH=~/.cache/review-html/node_modules node test_review_app.js [url] [outdir]
const {chromium} = require('playwright-core');
const path = require('path');
const fs = require('fs');
const URL = process.argv[2] || 'file://' + path.join(__dirname, 'app', 'index.html');
const OUT = process.argv[3] || path.join(__dirname, 'build', 'app-shots');
fs.mkdirSync(OUT, {recursive: true});
const SIZES = {phone: {viewport: {width: 390, height: 844}, deviceScaleFactor: 2, isMobile: true, hasTouch: true},
               desktop: {viewport: {width: 1366, height: 900}, deviceScaleFactor: 1}};
// practice keys straight from practice.md
const PKEYS = [];
for (const ln of fs.readFileSync(path.join(__dirname, 'practice.md'), 'utf8').split('\n')) {
  if (/^## S\d/.test(ln)) PKEYS.push([]);
  const m = ln.match(/^\s+Answer:\s*([A-D])\s*$/); if (m) PKEYS[PKEYS.length - 1].push(m[1]);
}
const WRONG_AT = 'w3d4-2';   // the section where one check is answered wrong on purpose (topic 2, first check)

const MATH_AUDIT = (sel) => {
  const root = document.querySelector(sel);
  const out = {raw: [], texerr: 0, zero: 0, lowContrast: [], n: 0};
  out.texerr = root.querySelectorAll('code.texerr').length;
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let t;
  while ((t = walker.nextNode())) {
    if (t.parentElement.closest('pre,code,script,.fx-expr')) continue;
    if (/\$[^$\s][^$]*\$|\\(frac|text|mathbb|Pi|pi|le|sqrt)\b|\x00M/.test(t.nodeValue)) out.raw.push(t.nodeValue.slice(0, 60));
  }
  const lum = (c) => { let m = c.match(/[\d.]+/g).map(Number); if (/^color\(srgb/.test(c)) m = m.map(v => v * 255); const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); };
    return .2126 * f(m[0]) + .7152 * f(m[1]) + .0722 * f(m[2]); };
  const bgOf = (el) => { for (let e = el; e; e = e.parentElement) { const b = getComputedStyle(e).backgroundColor;
    const a = b.match(/rgba\([^)]*,\s*([\d.]+)\)/); if (a && +a[1] < 0.5) continue; if (b && b !== 'transparent') return b; }
    return getComputedStyle(document.documentElement).backgroundColor; };
  root.querySelectorAll('svg').forEach(s => {
    if (!s.querySelector('use') || s.parentElement.closest('svg')) return;
    if (!s.getClientRects().length || s.closest('details:not([open])')) return;
    out.n++;
    const r = s.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) out.zero++;
    const c = getComputedStyle(s).color, b = bgOf(s);
    const L1 = lum(c), L2 = lum(b), ratio = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
    if (ratio < 3) out.lowContrast.push(c + ' on ' + b + ' in ' + (s.closest('[class]') || s).className);
  });
  out.lowContrast = [...new Set(out.lowContrast)].slice(0, 6);
  out.raw = out.raw.slice(0, 6);
  return out;
};

const errors = [];
const report = {};
const T0 = Date.now();
(async () => {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome-stable',
    args: ['--no-sandbox', '--host-resolver-rules=MAP *.firebaseio.com 127.0.0.1']});
  const answerQ = async (q, wrongOnPurpose) => {
    const nat = await q.getAttribute('data-nat');
    if (nat !== null) { await q.locator('.nat input').fill(wrongOnPurpose ? String(+nat.split('(')[0] + 7) : nat.split('(')[0]); return; }
    const key = (await q.getAttribute('data-key')) || '';
    const letters = key.split('');
    if (wrongOnPurpose) {
      const other = ['a', 'b', 'c', 'd'].map(x => key === key.toUpperCase() ? x.toUpperCase() : x).find(x => !letters.includes(x));
      await q.locator(`.opt[data-o="${other}"]`).click(); return;
    }
    for (const L of letters) await q.locator(`.opt[data-o="${L}"]`).click();
  };
  const tags = [];
  for (const [size, dev] of Object.entries(SIZES)) for (const scheme of ['light', 'dark'])
    if (!process.env.ONLY || process.env.ONLY === size + '-' + scheme) tags.push([size, dev, scheme]);
  for (const [size, dev, scheme] of tags) {
    const tag = `${size}-${scheme}`;
    const ctx = await browser.newContext({...dev, colorScheme: scheme});
    const writes = [];
    await ctx.route(/firebaseio\.com/, r => { const q = r.request();
      if (q.method() !== 'GET') writes.push(q.method() + ' ' + q.url().replace(/^https:\/\/[^/]+/, ''));
      return /event-stream/.test(q.headers().accept || '')
        ? r.fulfill({status: 200, contentType: 'text/event-stream', body: ''})
        : r.fulfill({status: 200, contentType: 'application/json', body: 'null'}); });
    await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    const page = await ctx.newPage();
    page.on('console', m => { if (m.type() === 'error' && !/net::ERR_FAILED|ERR_BLOCKED|fonts\./.test(m.text())) errors.push(tag + ': ' + m.text()); });
    page.on('pageerror', e => errors.push(tag + ' pageerror: ' + e.message));
    await page.goto(URL, {waitUntil: 'load'});
    await page.waitForSelector('.mod');
    const shot = name => page.screenshot({path: path.join(OUT, `${tag}-${name}.png`)});
    await shot('01-home');
    const init = await page.evaluate(() => ({
      mods: document.querySelectorAll('.mod').length, secs: [...document.querySelectorAll('.unit')].map(u => u.id),
      practiceTab: !!document.querySelector('#nav button[data-view="practice"]').offsetParent,
      title: document.title, h1: (document.querySelector('h1') || {}).textContent,
      rounded: [...document.querySelectorAll('.unit .uh, .btn, #top, .mh')].filter(e => parseFloat(getComputedStyle(e).borderTopLeftRadius) > 0).length,
      body: parseFloat(getComputedStyle(document.body).fontSize),
      manifest: (document.querySelector('link[rel=manifest]') || {}).href || '',
    }));
    report[tag + ' init'] = {mods: init.mods, secs: init.secs.length, h1: init.h1, title: init.title};
    if (init.mods !== 6 || init.secs.length !== 25) errors.push(`${tag}: expected 6 parts and 25 sections, got ${init.mods} / ${init.secs.length}`);
    if (!init.practiceTab) errors.push(tag + ': practice tab hidden');
    if (!/Week 3/.test(init.h1 || '')) errors.push(tag + ': headline ' + init.h1);
    if (init.rounded) errors.push(`${tag}: ${init.rounded} elements with rounded corners`);
    if (size === 'phone' && (init.body < 14 || init.body > 17)) errors.push(`${tag}: phone body text ${init.body}px`);

    let answered = 0, evaluated = 0;
    for (const sid of init.secs) {
      const part = await page.locator(`#${sid}`).evaluate(e => e.closest('.mod').id);
      if (!(await page.locator(`#${part}`).evaluate(e => e.classList.contains('open')))) { await page.click(`#${part} .mh`); await page.waitForTimeout(150); }
      if (!(await page.locator(`#${sid}`).evaluate(e => e.classList.contains('open')))) { await page.click(`#${sid} .uh`); await page.waitForTimeout(200); }
      const topics = await page.locator(`#${sid} .tunit`).count();
      for (let t = 0; t < topics; t++) {
        const tu = page.locator(`#${sid} .tunit[data-t="${t}"]`);
        if (!(await tu.evaluate(e => e.classList.contains('open')))) { await tu.locator('.th').click(); await page.waitForTimeout(120); }
        const qs = tu.locator('.wg.q');
        const n = await qs.count();
        let wrong = 0;
        for (let k = 0; k < n; k++) {
          const q = qs.nth(k);
          if (!(await q.getAttribute('data-key')) && (await q.getAttribute('data-nat')) === null) { errors.push(`${tag} ${sid} t${t}: question ${k + 1} has no key`); continue; }
          const w = sid === WRONG_AT && t === 2 && k === 0;
          await answerQ(q, w); if (w) wrong++; else answered++;
        }
        const ev = tu.locator('[data-evalt]');
        if (!(await ev.count())) {
          if (n) errors.push(`${tag} ${sid} t${t}: questions but no evaluate button`);
          const nx = tu.locator('[data-next]');      // a reading topic is done with its "next" button
          if (await nx.count()) { await nx.first().scrollIntoViewIfNeeded(); await nx.first().click(); await page.waitForTimeout(150); }
          else { const tk = page.locator(`#${sid} [data-tick="${sid}"]`).first(); if (await tk.count()) { await tk.scrollIntoViewIfNeeded(); await tk.click(); await page.waitForTimeout(150); }
                 else errors.push(`${tag} ${sid} t${t}: reading topic with no next button and no tick`); }
          continue; }
        const early = await tu.evaluate(e => [...e.querySelectorAll('.wg.q details.reveal, details[data-sol]')].filter(d => d.offsetParent).length);
        if (early) errors.push(`${tag} ${sid} t${t}: ${early} answers visible before evaluation`);
        await ev.scrollIntoViewIfNeeded(); await ev.click(); await page.waitForTimeout(150);
        if (await tu.locator('.evwarn').count() && await tu.locator('.evwarn').isVisible()) { errors.push(`${tag} ${sid} t${t}: warning ${await tu.locator('.evwarn').textContent()}`); await ev.click(); }
        evaluated++;
        const score = await tu.locator('.evscore').textContent();
        const total = (await tu.evaluate(e => !!e.querySelector('details[data-sol]'))) ? 1 : n;
        const want = `${total - wrong} / ${total}`;
        if (!score.startsWith(want)) errors.push(`${tag} ${sid} t${t}: score "${score}", expected ${want}`);
        const wl = await tu.locator('.wronglist .wrong').count();
        if (wl !== wrong) errors.push(`${tag} ${sid} t${t}: wrong list has ${wl}, expected ${wrong}`);
        if (wl) {
          const card = await tu.evaluate(e => { const w = e.querySelector('.wronglist .wrong');
            return {sol: !!w.querySelector('.wsol'), opts: w.querySelectorAll('.wo').length, stem: (w.querySelector('.wq') || {}).textContent.length}; });
          if (!card.sol || card.stem < 15 || card.opts !== 4) errors.push(`${tag} ${sid} t${t}: wrong card ${JSON.stringify(card)}`);
          if (scheme === 'light') await tu.locator('.evalbar').screenshot({path: path.join(OUT, `${tag}-04-wrong-card.png`)});
        }
      }
      process.stderr.write(`${tag} ${sid} ${Date.now() - T0}ms\n`);
      const m = await page.evaluate(MATH_AUDIT, `#${sid}`);
      if (m.texerr || m.raw.length || m.zero || m.lowContrast.length) errors.push(`${tag} ${sid}: maths ${JSON.stringify(m)}`);
      const wide = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      if (wide > 2) errors.push(`${tag} ${sid}: page scrolls sideways by ${wide}px`);
      const segs = await page.locator(`#${sid} .uh .segs i`).count(), on = await page.locator(`#${sid} .uh .segs i.on`).count();
      if (segs && on !== segs) errors.push(`${tag} ${sid}: ${on} of ${segs} topic segments lit`);
    }
    report[tag + ' answered / evaluated'] = answered + ' / ' + evaluated;
    report[tag + ' progress'] = (await page.locator('#ringpct').textContent()).trim();
    if (report[tag + ' progress'] !== '100%') errors.push(`${tag}: progress ${report[tag + ' progress']} after every topic`);
    const inputs = await page.evaluate(() => [...document.querySelectorAll('input[type=text], input:not([type]), textarea')]
      .filter(e => e.offsetParent).map(e => parseFloat(getComputedStyle(e).fontSize)).filter(f => f < 16).length);
    if (size === 'phone' && inputs) errors.push(`${tag}: ${inputs} text fields under 16px (iOS zoom)`);

    // close-ups of the boxes, light only
    if (scheme === 'light') for (const [sid, t, sel, name] of [['w3d1-1', 0, '.wg.exam', '05-exam'], ['w3d3-2', 0, '.wg.exam', '06-exam-tables'],
        ['w3d2-1', 2, '.note.look', '07-look'], ['w3d4-3', 2, '.fig', '08-figure'], ['w3d3-2', 2, '.note.see', '09-see-tables'],
        ['w3d4-2', 2, '.cue', '10-cue'], ['w2-repair-1', 2, '.wg.prac', '11-code-question'], ['w2-repair-1', 1, '.ex, .note, .example', '12-trace']]) {
      const tu = page.locator(`#${sid} .tunit[data-t="${t}"]`);
      if (!(await page.locator(`#${sid}`).evaluate(e => e.classList.contains('open')))) await page.click(`#${sid} .uh`);
      if (!(await tu.evaluate(e => e.classList.contains('open')))) await tu.locator('.th').click();
      await page.waitForTimeout(150);
      const el = tu.locator(sel).first();
      if (await el.count()) { await el.scrollIntoViewIfNeeded(); await page.waitForTimeout(150); await el.screenshot({path: path.join(OUT, `${tag}-${name}.png`)}); }
      else errors.push(`${tag}: missing ${sid} t${t} ${sel}`);
    }

    // the practice paper
    await page.click('#nav [data-view="practice"]');
    await page.waitForSelector('.prac-sec-card');
    const nsec = await page.locator('.prac-sec-card').count();
    if (nsec !== 6) errors.push(`${tag}: ${nsec} practice sets, expected 6`);
    if (scheme === 'light') await shot('13-practice-sets');
    const SETS = size === 'phone' && scheme === 'light' ? [0, 1, 2, 3, 4, 5] : [4];
    for (const si of SETS) {
      const keys = PKEYS[si];
      await page.click(`[data-p-open="s${si + 1}"]`); await page.waitForTimeout(150);
      let wrong = 0, blank = 0;
      for (let i = 0; i < keys.length; i++) {
        if (si === 4 && i === 2) { blank++; }
        else if (si === 4 && i === 0) { await page.click(`.prac-opt[data-p-opt="${keys[i] === 'A' ? 'B' : 'A'}"]`); wrong++; }
        else await page.click(`.prac-opt[data-p-opt="${keys[i]}"]`);
        if (si === 4 && i === 0 && scheme === 'light') await shot('14-practice-code-question');
        if (i < keys.length - 1) await page.click(`[data-p-go="${i + 1}"]`);
      }
      const pm = await page.evaluate(MATH_AUDIT, '#prac-root');
      if (pm.texerr || pm.raw.length || pm.zero) errors.push(`${tag} s${si + 1}: practice maths ${JSON.stringify(pm)}`);
      await page.click('[data-p-eval="1"]');
      if (await page.locator('[data-p-eval="force"]').count()) await page.click('[data-p-eval="force"]');
      await page.waitForSelector('.prac-scorebig');
      const sc = (await page.locator('.prac-scorebig b').textContent()).trim();
      const want = `${keys.length - wrong - blank}`;
      if (!new RegExp('^' + want + '\\s*/\\s*' + keys.length).test(sc)) errors.push(`${tag} s${si + 1}: score ${sc}, expected ${want}/${keys.length}`);
      const sol = await page.evaluate(() => ({n: document.querySelectorAll('#prac-root details.reveal.sol').length,
        open: document.querySelectorAll('#prac-root details.reveal.sol[open]').length}));
      if (sol.n !== keys.length || sol.open !== wrong + blank) errors.push(`${tag} s${si + 1}: solutions ${JSON.stringify(sol)}`);
      const pm2 = await page.evaluate(MATH_AUDIT, '#prac-root');
      if (pm2.texerr || pm2.raw.length || pm2.zero || pm2.lowContrast.length) errors.push(`${tag} s${si + 1}: review maths ${JSON.stringify(pm2)}`);
      const wide = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      if (wide > 2) errors.push(`${tag} s${si + 1}: practice scrolls sideways by ${wide}px`);
      if (si === 4 && scheme === 'light') { const c = page.locator('.prac-revcard').first(); await c.scrollIntoViewIfNeeded(); await c.screenshot({path: path.join(OUT, `${tag}-15-practice-solution.png`)}); }
      await page.click('[data-p-back="1"]'); await page.waitForTimeout(100);
    }
    const bad = writes.filter(w => !/\/(gate_week3_review|gate_sessions)\//.test(w));
    report[tag + ' writes'] = writes.length + ' (' + [...new Set(writes.map(w => w.split('/').slice(0, 2).join('/')))].join(', ') + ')';
    if (bad.length) errors.push(`${tag}: writes outside the review paths: ${bad.slice(0, 3).join(' | ')}`);
    await ctx.close();
  }
  await browser.close();
  console.log(JSON.stringify(report, null, 1));
  if (errors.length) { console.log('PROBLEMS (' + errors.length + '):\n' + errors.slice(0, 60).join('\n')); process.exit(1); }
  console.log('all checks passed; screenshots in', OUT);
})().catch(e => { console.error(e); console.log('PROBLEMS so far:\n' + errors.slice(0, 40).join('\n')); process.exit(2); });
