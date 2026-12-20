// Test of the Thermodynamics Module 1 reader (reader/index.html, or the live /physics/thermodynamics/module-1/ page)
// in headless Chrome, at phone and desktop size, in light and dark.
// Every check is an MCQ: it answers each one with its key, with one check wrong and one blank on purpose, and
// evaluates every topic. Practice is free-response: it writes an answer in a box, checks that the self-check MCQs
// and the model answers are hidden, taps Evaluate (stage 1), checks that the self-checks appear and the model answers
// stay hidden, answers them (one wrong on purpose), evaluates (stage 2) and checks the score, the full wrong card
// and the model answers. Also: 16 readings, 127 past-paper questions with a date and no answer, square corners,
// phone text size, topic-level progress, maths in every widget, no sideways scrolling, a saved answer box after a
// reload, a long-press pin with drag and resize, the calculator, cue cards, the sharp image viewer, phone zoom
// guards (16 px fields, no double-tap zoom). Fails on any console error.
// The cloud database is blocked at DNS level: the page's last keepalive save on close is not caught by page.route
// and once wrote this test's answers into the real shared state (2026-12-20).
// Run: NODE_PATH=~/.cache/review-html/node_modules node test_reader.js [url] [outdir]
const {chromium} = require('playwright-core');
const path = require('path');
const fs = require('fs');
const URL = process.argv[2] || 'file://' + path.join(__dirname, 'reader', 'index.html');
const OUT = process.argv[3] || path.join(__dirname, 'build', 'reader-shots');
fs.mkdirSync(OUT, {recursive: true});
const NSEC = 16;
const SECS = Array.from({length: NSEC}, (_, i) => `thermo-${i + 1}`);
const SIZES = {phone: {viewport: {width: 390, height: 844}, deviceScaleFactor: 2, isMobile: true, hasTouch: true},
               desktop: {viewport: {width: 1366, height: 900}, deviceScaleFactor: 1}};

const MATH_AUDIT = (sel) => {
  const root = document.querySelector(sel);
  const out = {raw: [], texerr: 0, zero: 0, lowContrast: [], n: 0};
  out.texerr = root.querySelectorAll('code.texerr').length;
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let t;
  while ((t = walker.nextNode())) {
    if (t.parentElement.closest('pre,code,script,textarea')) continue;
    if (!t.parentElement.getClientRects().length) continue;
    if (/\$[^$\s][^$]*\$|\\(frac|text|mathrm|Delta|gamma|le|sqrt|left|right)\b|\x00M/.test(t.nodeValue)) out.raw.push(t.nodeValue.slice(0, 60));
  }
  const lum = (c) => { const m = c.match(/[\d.]+/g).map(Number); const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); };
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
(async () => {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome-stable', args: ['--no-sandbox', '--host-resolver-rules=MAP *.firebaseio.com 127.0.0.1']});
  for (const [size, dev] of Object.entries(SIZES)) for (const scheme of ['light', 'dark']) {
    const tag = `${size}-${scheme}`;
    const ctx = await browser.newContext({...dev, colorScheme: scheme});
    await ctx.route(/firebaseio\.com/, r => /event-stream/.test(r.request().headers().accept || '')
      ? r.fulfill({status: 200, contentType: 'text/event-stream', body: ''})
      : r.fulfill({status: 200, contentType: 'application/json', body: 'null'}));
    await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    const page = await ctx.newPage();
    page.on('console', m => { if (m.type() === 'error' && !/net::ERR_FAILED|ERR_BLOCKED|ERR_CONNECTION_REFUSED|ERR_NAME_NOT_RESOLVED|fonts\.|firebaseio/.test(m.text())) errors.push(tag + ': ' + m.text()); });
    page.on('pageerror', e => errors.push(tag + ' pageerror: ' + e.message));
    await page.goto(URL, {waitUntil: 'load'});
    await page.waitForSelector('.mod');
    const shot = name => page.screenshot({path: path.join(OUT, `${tag}-${name}.png`)});
    const isOpen = (loc) => loc.evaluate(e => e.classList.contains('open'));
    const openSec = async (sid) => { if (!(await isOpen(page.locator(`#${sid}`)))) { await page.click(`#${sid} .uh`); await page.waitForTimeout(220); } };
    const openT = async (sid, t) => { await openSec(sid); const tu = page.locator(`#${sid} .tunit[data-t="${t}"]`);
      if (!(await isOpen(tu))) { await tu.locator('.th').click(); await page.waitForTimeout(140); } return tu; };
    await shot('01-home');
    const init = await page.evaluate(() => ({
      mods: document.querySelectorAll('.mod').length, secs: document.querySelectorAll('.unit').length,
      practiceTab: !!document.querySelector('#nav button[data-view="practice"]').offsetParent,
      segs: document.querySelectorAll('#tsegs i').length,
      rounded: [...document.querySelectorAll('.unit .uh, .btn, #top, .mh')].filter(e => parseFloat(getComputedStyle(e).borderTopLeftRadius) > 0).length,
      body: parseFloat(getComputedStyle(document.body).fontSize),
      logo: !!document.querySelector('#brand img.logo'),
      touch: getComputedStyle(document.documentElement).touchAction,
    }));
    report[tag + ' init'] = init;
    if (init.mods !== 1 || init.secs !== NSEC) errors.push(`${tag}: expected 1 part with ${NSEC} readings, got ${init.mods} / ${init.secs}`);
    if (init.practiceTab) errors.push(tag + ': OMR practice tab should be hidden');
    if (init.rounded) errors.push(`${tag}: ${init.rounded} elements with rounded corners`);
    if (!init.logo) errors.push(tag + ': no logo in the top bar');
    if (init.touch !== 'manipulation') errors.push(`${tag}: double-tap zoom is on (touch-action ${init.touch})`);
    if (size === 'phone' && (init.body < 14 || init.body > 16)) errors.push(`${tag}: phone body text ${init.body}px`);
    await page.click('#part-0 .mh');
    let pyqs = 0, evaluated = 0, topicsTotal = 0;
    for (const [si, sid] of SECS.entries()) {
      await openSec(sid);
      if (si === 0) {
        const tk = await page.evaluate(() => { const t = document.querySelector('.unit.open>.uh .tick'); return t ? getComputedStyle(t).backgroundColor : 'none'; });
        if (/rgb\(25[0-5], 25[0-5], 25[0-5]\)|rgb\(253, 249, 242\)/.test(tk)) errors.push(`${tag}: the mark-done box in the open reading head is a white square (${tk})`);
      }
      const openUnits = await page.locator('.unit.open').count();
      if (openUnits !== 1) errors.push(`${tag} ${sid}: ${openUnits} readings open, expected 1`);
      const topics = await page.locator(`#${sid} .tunit`).count();
      topicsTotal += topics;
      for (let t = 0; t < topics; t++) {
        const tu = await openT(sid, t);
        const open = await page.locator(`#${sid} .tunit.open`).count();
        if (open !== 1) errors.push(`${tag} ${sid} topic ${t}: ${open} topics open, expected 1`);
        // past-paper questions: dated, never an answer or an option button
        const pq = await tu.evaluate(e => [...e.querySelectorAll('.pyq')].map(p => ({date: (p.querySelector('.pyqd') || {}).textContent || '',
          btn: p.querySelectorAll('button,details').length})));
        for (const p of pq) { pyqs += p.date.split(' · ').length; if (!/(January|February|March|April|May|June|July|August|September|October|November|December) \d{4}/.test(p.date) || p.btn) errors.push(`${tag} ${sid}: past-paper question ${JSON.stringify(p)}`); }
        const isPrac = await tu.evaluate(e => !!e.querySelector('.frp'));
        if (isPrac) {
          const fz = await tu.evaluate(e => Math.min(...[...e.querySelectorAll('textarea')].map(t => parseFloat(getComputedStyle(t).fontSize))));
          if (fz < 16) errors.push(`${tag} ${sid}: answer box text ${fz}px (a phone zooms in on a field under 16 px)`);
          const n = await tu.locator('.frp').count();
          const hidden = await tu.evaluate(e => ({frq: [...e.querySelectorAll('.frq')].filter(x => x.offsetParent).length,
            model: [...e.querySelectorAll('.model')].filter(x => x.offsetParent).length, boxes: e.querySelectorAll('.frp textarea').length}));
          if (hidden.frq || hidden.model || hidden.boxes !== n) errors.push(`${tag} ${sid}: practice before Evaluate ${JSON.stringify(hidden)}`);
          await tu.locator('.frp textarea').first().fill(`My answer to ${sid} practice 1`);
          await page.waitForTimeout(500);
          const bar = tu.locator('[data-frshow]');
          if ((await bar.count()) !== 1) { errors.push(`${tag} ${sid}: no stage-1 Evaluate button in Practice`); continue; }
          const wrote = await tu.locator('.evalbar p').first().textContent();
          if (!wrote.startsWith(`1 of ${n} answers written`)) errors.push(`${tag} ${sid}: stage-1 bar says "${wrote.slice(0, 40)}"`);
          if (sid === 'thermo-9' && scheme === 'light') { await tu.locator('.frp').first().screenshot({path: path.join(OUT, `${tag}-10-practice-before.png`)}); }
          await bar.scrollIntoViewIfNeeded(); await bar.click(); await page.waitForTimeout(250);
          const after = await tu.evaluate(e => ({frq: [...e.querySelectorAll('.frq')].filter(x => x.offsetParent).length,
            model: [...e.querySelectorAll('.model')].filter(x => x.offsetParent).length}));
          if (after.frq !== n || after.model) errors.push(`${tag} ${sid}: after stage 1 ${JSON.stringify(after)} (want ${n} self-check blocks, 0 model answers)`);
        }
        const qs = tu.locator('.wg.q');
        const nq = await qs.count();
        let wrong = 0, blank = 0;
        for (let k = 0; k < nq; k++) {
          const q = qs.nth(k);
          const key = await q.getAttribute('data-key');
          if (!key) { errors.push(`${tag} ${sid} t${t}: question ${k + 1} has no key`); continue; }
          const opts = await q.locator('.opt').count();
          if (opts < 2 || opts > 4) errors.push(`${tag} ${sid} t${t}: question ${k + 1} has ${opts} options`);
          let choice = key;
          if ((si === 0 && t === 1 && k === 0) || (isPrac && si === 1 && k === 0)) { choice = ['a', 'b', 'c', 'd'].find(x => x !== key); wrong++; }
          else if (si === 2 && !isPrac && k === nq - 1 && !blank && t === 1) { blank++; continue; }
          await q.locator(`.opt[data-o="${choice}"]`).click();
        }
        const early = await tu.evaluate(e => [...e.querySelectorAll('.wg.q details.reveal')].filter(d => d.offsetParent).length);
        if (early) errors.push(`${tag} ${sid} t${t}: ${early} answers visible before evaluation`);
        const ev = tu.locator('[data-evalt]');
        if (!(await ev.count())) { if (nq) errors.push(`${tag} ${sid} t${t}: no evaluate button`); continue; }
        if (blank) {
          const ua = tu.locator('.unans [data-gotoq]');
          if ((await ua.count()) !== 1) errors.push(`${tag}: unanswered list has ${await ua.count()} links, expected 1`);
          else { if (scheme === 'light') await tu.locator('.evalbar').screenshot({path: path.join(OUT, `${tag}-03-unanswered.png`)});
            await ua.click(); await page.waitForTimeout(700);
            const top = await page.locator('#' + (await ua.getAttribute('data-gotoq'))).evaluate(e => e.getBoundingClientRect().top);
            if (top < 0 || top > 400) errors.push(`${tag}: go-to link left the question at top ${top}`); }
        }
        await ev.scrollIntoViewIfNeeded(); await ev.click();
        if (blank) { await ev.click(); }
        await page.waitForTimeout(150);
        evaluated++;
        const score = await tu.locator('.evscore').textContent();
        if (!score.startsWith(`${nq - wrong - blank} / ${nq}`)) errors.push(`${tag} ${sid} t${t}: score "${score}", expected ${nq - wrong - blank} / ${nq}`);
        const wl = await tu.locator('.wronglist .wrong').count();
        if (wl !== wrong + blank) errors.push(`${tag} ${sid} t${t}: wrong list has ${wl}, expected ${wrong + blank}`);
        if (wl) {
          const card = await tu.evaluate(e => { const w = e.querySelector('.wronglist .wrong');
            return {sol: !!w.querySelector('.wsol'), opts: w.querySelectorAll('.wo').length, stem: (w.querySelector('.wq') || {}).textContent.length}; });
          if (!card.sol || card.stem < 10 || card.opts < 2) errors.push(`${tag} ${sid} t${t}: wrong card ${JSON.stringify(card)}`);
          if (scheme === 'light') await tu.locator('.evalbar').screenshot({path: path.join(OUT, `${tag}-04-wrong-${sid}-t${t}.png`)});
        }
        if (isPrac) {
          const m = await tu.evaluate(e => [...e.querySelectorAll('.model')].filter(x => x.offsetParent).length);
          const n = await tu.locator('.frp').count();
          if (m !== n) errors.push(`${tag} ${sid}: ${m} of ${n} model answers visible after stage 2`);
          if (sid === 'thermo-9' && scheme === 'light') await tu.locator('.frp').first().screenshot({path: path.join(OUT, `${tag}-11-practice-after.png`)});
        }
        const ma = await page.evaluate(MATH_AUDIT, `#${sid}`);
        if (ma.texerr || ma.raw.length || ma.zero || ma.lowContrast.length) errors.push(`${tag} ${sid} t${t}: maths ${JSON.stringify(ma)}`);
      }
      const wide = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      if (wide > 2) errors.push(`${tag} ${sid}: page scrolls sideways by ${wide}px`);
    }
    report[tag + ' pyq dates'] = pyqs;
    if (pyqs !== 127) errors.push(`${tag}: ${pyqs} past-paper dates, expected 127`);
    const pct = (await page.locator('#ringpct').textContent()).trim();
    report[tag + ' progress'] = pct + ` (${evaluated} of ${topicsTotal} topics evaluated)`;
    if (pct !== Math.round(100 * evaluated / topicsTotal) + '%') errors.push(`${tag}: progress ${pct}, expected ${Math.round(100 * evaluated / topicsTotal)}%`);
    // the answer box survives a reload, and the Practice stays evaluated
    await page.waitForTimeout(400);
    await page.reload({waitUntil: 'load'}); await page.waitForSelector('.mod');
    { if (!(await page.locator('#thermo-1 .uh').isVisible())) await page.click('#part-0 .mh'); await openSec('thermo-1'); const tu = await openT('thermo-1', (await page.locator('#thermo-1 .tunit').count()) - 1);
      const v = await tu.locator('.frp textarea').first().inputValue();
      if (v !== 'My answer to thermo-1 practice 1') errors.push(`${tag}: answer box after reload holds "${v}"`);
      const m = await tu.evaluate(e => [...e.querySelectorAll('.model')].filter(x => x.offsetParent).length);
      if (!m) errors.push(`${tag}: model answers hidden after reload`); }
    // retry clears the self-checks but keeps them open
    { await openSec('thermo-2'); const last = (await page.locator('#thermo-2 .tunit').count()) - 1, tu = await openT('thermo-2', last);
      const rb = tu.locator('[data-reevalt]'); await rb.click(); await rb.click(); await page.waitForTimeout(150);
      const st = await tu.evaluate(e => ({frq: [...e.querySelectorAll('.frq')].filter(x => x.offsetParent).length, model: [...e.querySelectorAll('.model')].filter(x => x.offsetParent).length,
        sel: e.querySelectorAll('.opt.sel').length}));
      if (!st.frq || st.model || st.sel) errors.push(`${tag}: retry of Practice left ${JSON.stringify(st)}`); }
    // screenshots of the boxes
    for (const [sid, sel, name] of [['thermo-1', '.pyq', '05-pyq'], ['thermo-1', '.cue', '06-cue'], ['thermo-16', '.note.look', '07-look'],
                                    ['thermo-10', '.widefig', '08-wide-figure'], ['thermo-4', '.example', '09-example'], ['thermo-16', '.note.pt', '12-point'],
                                    ['thermo-15', '.xbox', '13-stem-box']]) {
      await openSec(sid);
      const n = await page.locator(`#${sid} .tunit`).count();
      let done = false;
      for (let t = 0; t < n && !done; t++) {
        const tu = page.locator(`#${sid} .tunit[data-t="${t}"]`);
        if (!(await tu.locator(sel).count())) continue;
        await openT(sid, t);
        const el = tu.locator(sel).first(); await el.scrollIntoViewIfNeeded(); await page.waitForTimeout(200);
        await el.screenshot({path: path.join(OUT, `${tag}-${name}.png`)}); done = true;
      }
      if (!done) errors.push(`${tag}: no ${sel} in ${sid}`);
    }
    // the image viewer opens the sharp copy
    { await openSec('thermo-1'); const tu = await openT('thermo-1', 1);
      const im = tu.locator('.cue .cimg img').first(); await im.scrollIntoViewIfNeeded(); await im.click();
      await page.waitForFunction(() => { const i = document.querySelector('#lb img'); return i && i.complete && i.naturalWidth > 0; }, null, {timeout: 15000}).catch(() => {});
      const lb = await page.evaluate(() => { const i = document.querySelector('#lb img'); return {show: document.querySelector('#lb').classList.contains('show'), w: i.naturalWidth, src: i.getAttribute('src').slice(0, 30)}; });
      if (!lb.show || lb.w < 700 || !/^z\//.test(lb.src)) errors.push(`${tag}: image viewer ${JSON.stringify(lb)}`);
      await shot('17-viewer');
      await page.mouse.click(5, dev.viewport.height / 2); await page.waitForTimeout(150); }
    // long-press pin on a figure: drags and resizes
    { await openSec('thermo-10'); const n = await page.locator('#thermo-10 .tunit').count();
      for (let t = 0; t < n; t++) { if (await page.locator(`#thermo-10 .tunit[data-t="${t}"] .widefig .fig`).count()) { await openT('thermo-10', t); break; } } }
    if (size === 'desktop') {
      const sz = await page.evaluate(() => ({
        fig: Math.max(...[...document.querySelectorAll('.unit.open .fig')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect().width), 0),
        cue: Math.max(...[...document.querySelectorAll('.unit.open .cue .cimg')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect().width), 0),
        col: document.querySelector('main#app').getBoundingClientRect().width}));
      report[tag + ' sizes'] = sz;
      if (sz.fig > 540 || sz.cue > 190 || sz.col > 820) errors.push(`${tag}: sizes too big ${JSON.stringify(sz)}`);
    }
    const fig = page.locator('#thermo-10 .tunit.open .widefig .fig').first();
    await fig.scrollIntoViewIfNeeded(); await page.waitForTimeout(200);
    const box = await fig.boundingBox();
    await page.mouse.move(box.x + 20, box.y + box.height / 2);
    await page.mouse.down(); await page.waitForTimeout(800); await page.mouse.up(); await page.waitForTimeout(250);
    if ((await page.locator('.pin').count()) !== 1) errors.push(`${tag}: long press made ${await page.locator('.pin').count()} pins`);
    else {
      await shot('14-pin');
      const h = await page.locator('.pin .pinh').boundingBox();
      await page.mouse.move(h.x + 20, h.y + h.height / 2); await page.mouse.down();
      await page.mouse.move(h.x - 40, h.y + h.height / 2 + 120, {steps: 6}); await page.mouse.up();
      const h2 = await page.locator('.pin .pinh').boundingBox();
      if (Math.abs(h2.y - h.y - 120) > 4) errors.push(`${tag}: pin did not drag (${h.y} -> ${h2.y})`);
      const pb = await page.locator('.pin').boundingBox(), gr = await page.locator('.pin .pingrip').boundingBox();
      await page.mouse.move(gr.x + gr.width / 2, gr.y + gr.height / 2); await page.mouse.down();
      await page.mouse.move(gr.x + gr.width / 2 - 20, gr.y + gr.height / 2 + 60, {steps: 6}); await page.mouse.up();
      const pb2 = await page.locator('.pin').boundingBox();
      if (Math.abs(pb2.height - pb.height - 60) > 6) errors.push(`${tag}: pin did not resize (${pb.height} -> ${pb2.height})`);
      await page.click('.pin [data-pinx]');
    }
    // calculator
    await page.click('#calcbtn');
    const run = async (keys) => { await page.click('#gcalc [data-gk="C"]'); for (const k of keys) await page.click(`#gcalc [data-gk="${k}"]`); return (await page.locator('#gc-val').textContent()).trim(); };
    for (const [keys, want] of [[['d2', 'pow', 'd1', 'dot', 'd4', 'eq'], '2.6390158215458'], [['d3', 'd0', 'sin'], '0.5'], [['d8', 'logy', 'd2', 'eq'], '3']]) {
      const got = await run(keys); if (got !== want) errors.push(`${tag}: calculator ${keys.join(' ')} gave ${got}, expected ${want}`); }
    if (await page.locator('#gcalc input, #gcalc textarea').count()) errors.push(`${tag}: the calculator has a text field`);
    await shot('15-calc');
    await page.click('#gc-x');
    // cue cards
    await page.click('#nav button[data-view="cards"]'); await page.waitForTimeout(300);
    await page.click('#card').catch(() => {}); await page.waitForTimeout(700);
    await shot('16-card');
    const cm = await page.evaluate(MATH_AUDIT, '#deck');
    if (cm.texerr || cm.raw.length || cm.zero) errors.push(`${tag}: maths in cue card ${JSON.stringify(cm)}`);
    await ctx.close();
  }
  await browser.close();
  finish();
})().catch(e => { errors.push(String(e).slice(0, 600)); finish(); });
function finish() {
  console.log(JSON.stringify(report, null, 1));
  if (errors.length) { console.log('ERRORS (' + errors.length + '):\n' + errors.slice(0, 60).join('\n')); process.exit(1); }
  console.log('OK, screenshots in', OUT);
}
