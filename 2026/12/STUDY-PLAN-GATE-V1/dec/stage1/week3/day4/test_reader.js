// Test of the Week 3 Day 4 reader (reader/index.html, or the live /gate/today/ page) in headless Chrome, at phone
// and desktop size, in light and dark. Answers every check and practice question with its key (MSQ: every right
// option; NAT: the number), with one check wrong, one check blank and one practice MSQ half-right on purpose.
// Checks: the unanswered list and its go-to links before evaluation, scores, full wrong cards with solutions (and
// no go-to link) after it, the GATE evaluation, topic-level progress, square corners, smooth "done -> next", maths
// in every widget, sideways scrolling, a long-press pin that fits its content and can be dragged and resized, the
// GATE virtual calculator (30 sin = 0.5, 2 x^y 10 = 1024, 8 log_y x 2 = 3, memory, no text field), the graphs.
// Fails on any console error; writes screenshots.
// Run: NODE_PATH=~/.cache/review-html/node_modules node test_reader.js [url] [outdir]
const {chromium} = require('playwright-core');
const path = require('path');
const fs = require('fs');
const URL = process.argv[2] || 'file://' + path.join(__dirname, 'reader', 'index.html');
const OUT = process.argv[3] || path.join(__dirname, 'build', 'reader-shots');
fs.mkdirSync(OUT, {recursive: true});
const SECS = ['day4-1', 'day4-2', 'day4-3', 'day4-4'];
const EXAM = {'day4-1': ['D'], 'day4-2': ['A'], 'day4-3': ['B', 'C', 'D'], 'day4-4': ['C']};
const SIZES = {phone: {viewport: {width: 390, height: 844}, deviceScaleFactor: 2, isMobile: true, hasTouch: true},
               desktop: {viewport: {width: 1366, height: 900}, deviceScaleFactor: 1}};

// maths: every formula visible, not raw, not the colour of its background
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
    if (r.width < 1 || r.height < 1) { out.zero++; (out.zeroAt = out.zeroAt || []).push((s.parentElement.closest('[class]') || {}).className + ' ' + r.width + 'x' + r.height); }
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
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome-stable', args: ['--no-sandbox']});
  const answerQ = async (q, wrongOnPurpose) => {   // answer one keyed question with its key
    const nat = await q.getAttribute('data-nat');
    if (nat !== null) { await q.locator('.nat input').fill(wrongOnPurpose ? String(+nat + 7) : nat); return; }
    const key = (await q.getAttribute('data-key')) || '';
    const letters = key.split('');
    if (wrongOnPurpose) {
      if (letters.length > 1) { await q.locator(`.opt[data-o="${letters[0]}"]`).click(); return; }   // MSQ half right
      const other = ['a', 'b', 'c', 'd'].map(x => key === key.toUpperCase() ? x.toUpperCase() : x).find(x => x !== key);
      await q.locator(`.opt[data-o="${other}"]`).click(); return;
    }
    for (const L of letters) await q.locator(`.opt[data-o="${L}"]`).click();
  };
  for (const [size, dev] of Object.entries(SIZES)) for (const scheme of ['light', 'dark']) {
    const tag = `${size}-${scheme}`;
    const ctx = await browser.newContext({...dev, colorScheme: scheme});
    await ctx.route(/firebaseio\.com/, r => /event-stream/.test(r.request().headers().accept || '')
      ? r.fulfill({status: 200, contentType: 'text/event-stream', body: ''})
      : r.fulfill({status: 200, contentType: 'application/json', body: 'null'}));
    await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    const page = await ctx.newPage();
    page.on('console', m => { if (m.type() === 'error' && !/net::ERR_FAILED|ERR_BLOCKED|fonts\./.test(m.text())) errors.push(tag + ': ' + m.text()); });
    page.on('pageerror', e => errors.push(tag + ' pageerror: ' + e.message));
    await page.goto(URL, {waitUntil: 'load'});
    await page.waitForSelector('.mod');
    const shot = name => page.screenshot({path: path.join(OUT, `${tag}-${name}.png`)});
    const openT = async (sid, t) => {
      if (!(await page.locator(`#${sid}`).evaluate(e => e.classList.contains('open')))) { await page.click(`#${sid} .uh`); await page.waitForTimeout(200); }
      const tu = page.locator(`#${sid} .tunit[data-t="${t}"]`);
      if (!(await tu.evaluate(e => e.classList.contains('open')))) { await tu.locator('.th').click(); await page.waitForTimeout(150); }
      return tu; };
    await shot('01-home');
    const init = await page.evaluate(() => ({
      mods: document.querySelectorAll('.mod').length, secs: document.querySelectorAll('.unit').length,
      practiceTab: !!document.querySelector('#nav button[data-view="practice"]').offsetParent,
      intro: (document.querySelector('.mintro') || {}).textContent || '',
      segs: document.querySelectorAll('#tsegs i').length, pct: document.querySelector('#ringpct').textContent,
      rounded: [...document.querySelectorAll('.unit .uh, .btn, #top, .mh')].filter(e => parseFloat(getComputedStyle(e).borderTopLeftRadius) > 0).length,
      body: parseFloat(getComputedStyle(document.body).fontSize),
    }));
    report[tag + ' init'] = init;
    if (init.mods !== 1 || init.secs !== 4) errors.push(`${tag}: expected 1 part with 4 sections, got ${init.mods} / ${init.secs}`);
    if (init.practiceTab) errors.push(tag + ': OMR practice tab should be hidden');
    if (init.intro.trim()) errors.push(tag + ': an introduction block is shown');
    if (init.segs !== 20) errors.push(`${tag}: ${init.segs} topic segments in the top bar, expected 20`);
    if (init.rounded) errors.push(`${tag}: ${init.rounded} elements with rounded corners`);
    if (size === 'phone' && (init.body < 14 || init.body > 16)) errors.push(`${tag}: phone body text ${init.body}px`);
    await page.click('#part-0 .mh');
    let answered = 0;
    for (const sid of SECS) {
      if (!(await page.locator(`#${sid}`).evaluate(e => e.classList.contains('open')))) await page.click(`#${sid} .uh`);
      await page.waitForTimeout(250);
      const openUnits = await page.locator('.unit.open').count();
      if (openUnits !== 1) errors.push(`${tag} ${sid}: ${openUnits} sections open, expected 1`);
      const exam = page.locator(`#${sid}-0`);
      if (sid === 'day4-3' && (await exam.locator('.opts.multi').count()) !== 1) errors.push(`${tag}: the 2025 Q.51 MSQ has no multi options`);
      for (const L of EXAM[sid]) await exam.locator(`.opt[data-o="${L}"]`).click();
      if (sid === 'day4-3' && scheme === 'light') await exam.screenshot({path: path.join(OUT, `${tag}-02-exam-msq.png`)});
      const topics = await page.locator(`#${sid} .tunit`).count();
      if (topics !== 5) errors.push(`${tag} ${sid}: ${topics} topics, expected 5`);
      for (let t = 0; t < topics; t++) {
        const tu = page.locator(`#${sid} .tunit[data-t="${t}"]`);
        if (!(await tu.evaluate(e => e.classList.contains('open')))) { await tu.locator('.th').click(); await page.waitForTimeout(150); }
        const open = await page.locator(`#${sid} .tunit.open`).count();
        if (open !== 1) errors.push(`${tag} ${sid} topic ${t}: ${open} topics open, expected 1`);
        const isPrac = await tu.evaluate(e => !!e.querySelector('.wg.prac'));
        const qs = tu.locator(isPrac ? '.wg.prac' : '.wg.check');
        const n = await qs.count();
        if (isPrac && n !== 4) errors.push(`${tag} ${sid}: ${n} practice questions, expected 4`);
        let wrong = 0, blank = 0;
        for (let k = 0; k < n; k++) {
          const q = qs.nth(k);
          if (!(await q.getAttribute('data-key')) && (await q.getAttribute('data-nat')) === null) { errors.push(`${tag} ${sid} t${t}: question ${k + 1} has no key`); continue; }
          if (sid === 'day4-1' && t === 0 && k === 0) { await answerQ(q, true); wrong++; continue; }
          if (sid === 'day4-3' && isPrac && k === 0) { await answerQ(q, true); wrong++; continue; }   // MSQ, one of two
          if (sid === 'day4-4' && t === 0 && k === n - 1) { blank++; continue; }
          await answerQ(q, false); answered++;
        }
        const early = await tu.evaluate(e => [...e.querySelectorAll('.wg.q details.reveal, details[data-sol]')].filter(d => d.offsetParent).length);
        if (early) errors.push(`${tag} ${sid} t${t}: ${early} answers visible before evaluation`);
        const ev = tu.locator('[data-evalt]');
        if (!(await ev.count())) { if (n) errors.push(`${tag} ${sid} t${t}: no evaluate button`); continue; }
        if (blank) {      // the unanswered list, and its go-to link
          const ua = tu.locator('.unans [data-gotoq]');
          if ((await ua.count()) !== 1) errors.push(`${tag}: unanswered list has ${await ua.count()} links, expected 1`);
          else {
            if (scheme === 'light') await tu.locator('.evalbar').screenshot({path: path.join(OUT, `${tag}-03-unanswered.png`)});
            await ua.click(); await page.waitForTimeout(700);
            const tgt = await ua.getAttribute('data-gotoq');
            const top = await page.locator('#' + tgt).evaluate(e => e.getBoundingClientRect().top);
            if (top < 0 || top > 400) errors.push(`${tag}: go-to link left the question at top ${top}`);
          }
        }
        await ev.scrollIntoViewIfNeeded();
        await ev.click();
        if (blank) { const w = await tu.locator('.evwarn').textContent(); if (!/1 question is not answered/.test(w)) errors.push(`${tag}: warning said ${w}`); await ev.click(); }
        await page.waitForTimeout(200);
        const score = await tu.locator('.evscore').textContent();
        const isGate = await tu.evaluate(e => !!e.querySelector('details[data-sol]'));
        const total = isGate ? 1 : n;
        const want = `${total - wrong - blank} / ${total}`;
        if (!score.startsWith(want)) errors.push(`${tag} ${sid} t${t}: score "${score}", expected ${want}`);
        const wl = await tu.locator('.wronglist .wrong').count();
        if (wl !== wrong + blank) errors.push(`${tag} ${sid} t${t}: wrong list has ${wl}, expected ${wrong + blank}`);
        if (wl) {
          const card = await tu.evaluate(e => { const w = e.querySelector('.wronglist .wrong');
            return {sol: !!w.querySelector('.wsol'), goto: !!w.querySelector('[data-gotoq],[data-goto]'), opts: w.querySelectorAll('.wo').length, nat: !!w.querySelector('.wnat'),
                    stem: (w.querySelector('.wq') || {}).textContent.length}; });
          if (!card.sol || card.goto || card.stem < 15 || !(card.opts === 4 || card.nat)) errors.push(`${tag} ${sid} t${t}: wrong card ${JSON.stringify(card)}`);
          if (scheme === 'light') await tu.locator('.evalbar').screenshot({path: path.join(OUT, `${tag}-04-wrong-${sid}-t${t}.png`)});
        }
        if (isPrac) {
          const sols = await tu.evaluate(e => [...e.querySelectorAll('.wg.prac details.reveal')].filter(d => d.offsetParent).length);
          if (sols !== 4) errors.push(`${tag} ${sid}: ${sols} worked solutions visible after evaluating practice`);
        }
        if (isGate) {
          if (!/Correct/.test(await exam.locator('.qmsg').textContent())) errors.push(`${tag} ${sid}: GATE answer not graded correct`);
          const sol = await tu.evaluate(e => !!(e.querySelector('details[data-sol]') || {}).offsetParent);
          if (!sol) errors.push(`${tag} ${sid}: worked solution hidden after evaluation`);
        }
        const m = await page.evaluate(MATH_AUDIT, `#${sid}`);
        if (m.texerr || m.raw.length || m.zero || m.lowContrast.length) errors.push(`${tag} ${sid} t${t}: maths ${JSON.stringify(m)}`);
      }
      const wide = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      if (wide > 2) errors.push(`${tag} ${sid}: page scrolls sideways by ${wide}px`);
      const segOn = await page.locator(`#${sid} .uh .segs i.on`).count();
      if (segOn !== 5) errors.push(`${tag} ${sid}: ${segOn} of 5 topic segments lit after evaluating every topic`);
    }
    report[tag + ' answered'] = answered;
    report[tag + ' progress'] = await page.locator('#ringpct').textContent();
    if ((await page.locator('#ringpct').textContent()).trim() !== '100%') errors.push(`${tag}: progress ${await page.locator('#ringpct').textContent()} after every topic`);
    // retry clears a topic, and progress drops by one topic of 20
    { const tu = page.locator('#day4-4 .tunit[data-t="1"]');
      if (!(await tu.evaluate(e => e.classList.contains('open')))) await tu.locator('.th').click();
      const rb = tu.locator('[data-reevalt]'); await rb.click(); await rb.click(); await page.waitForTimeout(150);
      const pct = (await page.locator('#ringpct').textContent()).trim();
      if (pct !== '95%') errors.push(`${tag}: after clearing one topic progress is ${pct}, expected 95%`); }
    // screenshots of the boxes
    for (const [sid, t, sel, name] of [['day4-1', 0, '.cue', '05-cue'], ['day4-1', 0, '.note.see', '06-see'], ['day4-1', 2, '.note.card', '07-card'],
                                       ['day4-2', 1, '.note.look', '08-look'], ['day4-2', 2, '.igraph', '09-graph-cubic'], ['day4-3', 2, '.igraph', '10-graph-convex'],
                                       ['day4-4', 2, '.igraph', '11-graph-dice'], ['day4-4', 3, '.wg.prac', '12-practice'], ['day4-1', 3, '.wg.prac', '13-practice-tables'],
                                       ['day4-2', 0, '.fig', '14-figure']]) {
      if (!(await page.locator(`#${sid}`).evaluate(e => e.classList.contains('open')))) await page.click(`#${sid} .uh`);
      const tu = page.locator(`#${sid} .tunit[data-t="${t}"]`);
      if (!(await tu.evaluate(e => e.classList.contains('open')))) await tu.locator('.th').click();
      await page.waitForTimeout(150);
      const el = tu.locator(sel).first();
      if (await el.count()) { await el.scrollIntoViewIfNeeded(); await page.waitForTimeout(200); await el.screenshot({path: path.join(OUT, `${tag}-${name}.png`)}); }
      else errors.push(`${tag}: missing ${sid} t${t} ${sel}`);
    }
    // graphs drew something and react to the slider
    const g = await page.evaluate(() => [...document.querySelectorAll('.unit.open .igraph, .igraph[data-ok]')].map(e => ({id: e.dataset.g, read: e.querySelector('.ig-read').textContent.length})));
    if (!g.length || g.some(x => x.read < 20)) errors.push(`${tag}: graph readouts ${JSON.stringify(g)}`);
    { await openT('day4-4', 2); const gr = page.locator('#day4-4 .igraph'); const r0 = await gr.locator('.ig-read').textContent();
      await gr.locator('input[type=range]').fill('100'); await page.waitForTimeout(50);
      const r1 = await gr.locator('.ig-read').textContent();
      if (r0 === r1 || !/n = 100/.test(r1)) errors.push(`${tag}: dice graph did not follow the slider: ${r1}`); }
    // sizes on desktop
    if (size === 'desktop') {
      const sz = await page.evaluate(() => ({
        fig: Math.max(...[...document.querySelectorAll('.unit.open .fig')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect().width), 0),
        cue: Math.max(...[...document.querySelectorAll('.unit.open .cue .cimg')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect().width), 0),
        col: document.querySelector('main#app').getBoundingClientRect().width}));
      report[tag + ' sizes'] = sz;
      if (sz.fig > 540 || sz.cue > 190 || sz.col > 820) errors.push(`${tag}: sizes too big ${JSON.stringify(sz)}`);
    }
    // marking a section done closes it, opens the next and scrolls there
    { if (!(await page.locator('#day4-1').evaluate(e => e.classList.contains('open')))) await page.click('#day4-1 .uh');
      const md = page.locator('#day4-1 .donebar .markdone'); await md.scrollIntoViewIfNeeded(); await md.click(); await page.waitForTimeout(1100);
      const st = await page.evaluate(() => ({one: document.querySelector('#day4-1').classList.contains('open'), two: document.querySelector('#day4-2').classList.contains('open'),
        top: document.querySelector('#day4-2').getBoundingClientRect().top}));
      if (st.one || !st.two || st.top < 0 || st.top > 200) errors.push(`${tag}: mark done did not move on to the next section ${JSON.stringify(st)}`); }
    // long-press pin on a table: fits its content, drags, resizes
    { const tu = page.locator('#day4-1 .tunit[data-t="1"]');
      if (!(await page.locator('#day4-1').evaluate(e => e.classList.contains('open')))) await page.click('#day4-1 .uh');
      if (!(await tu.evaluate(e => e.classList.contains('open')))) await tu.locator('.th').click(); }
    const tbl = page.locator('#day4-1 .tunit[data-t="1"] .tblwrap').first();
    await tbl.scrollIntoViewIfNeeded(); await page.waitForTimeout(200);
    const box = await tbl.boundingBox();
    await page.mouse.move(box.x + 10, box.y + box.height / 2);
    await page.mouse.down(); await page.waitForTimeout(800); await page.mouse.up();
    await page.waitForTimeout(250);
    const pins = await page.locator('.pin').count();
    if (pins !== 1) errors.push(`${tag}: long press made ${pins} pins`);
    else {
      const fit = await page.evaluate(() => { const b = document.querySelector('.pin .pinb'); return {h: b.scrollWidth - b.clientWidth, v: b.scrollHeight - b.clientHeight}; });
      if (fit.h > 1 || (size === 'desktop' && fit.v > 1)) errors.push(`${tag}: pin has scroll bars ${JSON.stringify(fit)}`);
      await shot('15-pin');
      const h = await page.locator('.pin .pinh').boundingBox();
      await page.mouse.move(h.x + 20, h.y + h.height / 2); await page.mouse.down();
      await page.mouse.move(h.x - 60, h.y + h.height / 2 + 140, {steps: 6}); await page.mouse.up();
      const h2 = await page.locator('.pin .pinh').boundingBox();
      if (Math.abs(h2.y - h.y - 140) > 4) errors.push(`${tag}: pin did not drag (${h.y} -> ${h2.y})`);
      const pb = await page.locator('.pin').boundingBox(), gr = await page.locator('.pin .pingrip').boundingBox();
      await page.mouse.move(gr.x + gr.width / 2, gr.y + gr.height / 2); await page.mouse.down();
      await page.mouse.move(gr.x + gr.width / 2 - 30, gr.y + gr.height / 2 + 80, {steps: 6}); await page.mouse.up();
      const pb2 = await page.locator('.pin').boundingBox();
      if (Math.abs(pb2.height - pb.height - 80) > 6) errors.push(`${tag}: pin did not resize (${pb.height} -> ${pb2.height})`);
      await shot('16-pin-moved');
      const pm = await page.evaluate(MATH_AUDIT, '.pin');
      if (pm.texerr || pm.raw.length || pm.zero) errors.push(`${tag}: maths in pin ${JSON.stringify(pm)}`);
      await page.click('.pin [data-pinx]');
    }
    // the GATE calculator
    await page.click('#calcbtn');
    const run = async (keys) => { await page.click('#gcalc [data-gk="C"]'); for (const k of keys) await page.click(`#gcalc [data-gk="${k}"]`); return (await page.locator('#gc-val').textContent()).trim(); };
    const cases = [[['d3', 'd0', 'sin'], '0.5'], [['d2', 'pow', 'd1', 'd0', 'eq'], '1024'], [['d8', 'logy', 'd2', 'eq'], '3'],
                   [['d8', 'yroot', 'd3', 'eq'], '2'], [['d2', 'add', 'd3', 'mul', 'd4', 'eq'], '14'], [['lp', 'd2', 'add', 'd3', 'rp', 'mul', 'd4', 'eq'], '20'],
                   [['d5', 'd6', 'inv'], '0.017857142857143'], [['d5', 'fact'], '120'], [['d7', 'mod', 'd3', 'eq'], '1'], [['d1', 'dot', 'd5', 'ee', 'd3', 'eq'], '1500'],
                   [['d5', 'div', 'd6', 'eq', 'pow', 'd1', 'd0', 'd0', 'eq'], '1.2074673472414e-8']];
    for (const [keys, want] of cases) { const got = await run(keys); if (got !== want) errors.push(`${tag}: calculator ${keys.join(' ')} gave ${got}, expected ${want}`); }
    await run(['d6', 'MS']); const mr = await run(['MR', 'mul', 'd2', 'eq']);
    if (mr !== '12') errors.push(`${tag}: memory 6 MS, MR × 2 gave ${mr}`);
    await page.click('#gcalc [data-gk="rad"]'); const rad = await run(['pi', 'cos']); if (rad !== '-1') errors.push(`${tag}: π cos in Rad gave ${rad}`);
    await page.click('#gcalc [data-gk="deg"]');
    const focused = await page.evaluate(() => { const a = document.activeElement; return a && /INPUT|TEXTAREA/.test(a.tagName) ? a.outerHTML.slice(0, 80) : ''; });
    if (focused) errors.push(`${tag}: a text field has focus with the calculator open: ${focused}`);
    if (await page.locator('#gcalc input, #gcalc textarea').count()) errors.push(`${tag}: the calculator has a text field`);
    const gcBox = await page.locator('#gcalc').boundingBox();
    if (gcBox.x < -1 || gcBox.x + gcBox.width > dev.viewport.width + 1 || gcBox.y < 0) errors.push(`${tag}: calculator off screen ${JSON.stringify(gcBox)}`);
    await run(['d3', 'd0', 'sin']);
    await shot('17-calc');
    await page.click('#gc-x');
    // cue cards view: maths on the back of a card
    await page.evaluate(() => { document.querySelectorAll('[data-tick]').forEach(b => { if (b.classList.contains('tick') && !b.classList.contains('on')) b.click(); }); });
    await page.waitForTimeout(400);
    await page.click('#nav button[data-view="cards"]');
    await page.waitForTimeout(300);
    await page.click('#card').catch(() => {});
    await page.waitForTimeout(700);
    await shot('18-card');
    const cm = await page.evaluate(MATH_AUDIT, '#deck');
    if (cm.texerr || cm.raw.length || cm.zero) errors.push(`${tag}: maths in cue card ${JSON.stringify(cm)}`);
    await ctx.close();
  }
  await browser.close();
  finish();
})().catch(e => { console.log(String(e).slice(0, 400)); finish(); process.exit(1); });
function finish() {
  if (errors.length) { console.log('ERRORS (' + errors.length + '):\n' + errors.join('\n')); process.exit(1); }
  console.log('OK, screenshots in', OUT);
}
