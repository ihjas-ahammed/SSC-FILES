// Test of reader/index.html (or the live /gate/today/ page) in headless Chrome, at phone and desktop size,
// in light and dark. Answers every question with its key (one check wrong and one blank on purpose),
// evaluates each topic, checks scores and the wrong-answer list, the GATE evaluation, maths in every
// widget, one-topic-open accordions, a long-press pin, the calculator (no focused text field) and
// sideways scrolling. Fails on any console error; writes screenshots.
// Run: NODE_PATH=~/.cache/review-html/node_modules node test_reader.js [url] [outdir]
const {chromium} = require('playwright-core');
const path = require('path');
const fs = require('fs');
const URL = process.argv[2] || 'file://' + path.join(__dirname, 'reader', 'index.html');
const OUT = process.argv[3] || path.join(__dirname, 'build', 'reader-shots');
fs.mkdirSync(OUT, {recursive: true});
const SECS = ['day3-1', 'day3-2', 'day3-3', 'day3-4'];
const EXAM = {'day3-1': ['A', 'B'], 'day3-2': '1', 'day3-3': ['A', 'B', 'C'], 'day3-4': ['A']};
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

(async () => {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome-stable', args: ['--no-sandbox']});
  const errors = [];
  const report = {};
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
    await shot('01-home');
    const init = await page.evaluate(() => ({
      mods: document.querySelectorAll('.mod').length, secs: document.querySelectorAll('.unit').length,
      practiceTab: !!document.querySelector('#nav button[data-view="practice"]').offsetParent,
      intro: (document.querySelector('.mintro') || {}).textContent || '',
      logo: !!document.querySelector('#brand img.logo'),
    }));
    report[tag + ' init'] = init;
    if (init.mods !== 1 || init.secs !== 4) errors.push(`${tag}: expected 1 part with 4 sections, got ${init.mods} / ${init.secs}`);
    if (init.practiceTab) errors.push(tag + ': OMR practice tab should be hidden');
    if (init.intro.trim()) errors.push(tag + ': an introduction block is shown');
    await page.click('#part-0 .mh');
    let answered = 0;
    for (const sid of SECS) {
      await page.click(`#${sid} .uh`);
      await page.waitForTimeout(250);
      const openUnits = await page.locator('.unit.open').count();
      if (openUnits !== 1) errors.push(`${tag} ${sid}: ${openUnits} sections open, expected 1`);
      // the GATE question first
      const exam = page.locator(`#${sid}-0`);
      if (sid === 'day3-2') { await exam.locator('.nat input').fill(EXAM[sid]); }
      else for (const L of EXAM[sid]) await exam.locator(`.opt[data-o="${L}"]`).click();
      if (sid === 'day3-1' && scheme === 'light') await exam.screenshot({path: path.join(OUT, `${tag}-02-exam.png`)});
      const topics = await page.locator(`#${sid} .tunit`).count();
      for (let t = 0; t < topics; t++) {
        const tu = page.locator(`#${sid} .tunit[data-t="${t}"]`);
        if (!(await tu.evaluate(e => e.classList.contains('open')))) { await tu.locator('.th').click(); await page.waitForTimeout(120); }
        const open = await page.locator(`#${sid} .tunit.open`).count();
        if (open !== 1) errors.push(`${tag} ${sid} topic ${t}: ${open} topics open, expected 1`);
        const cs = tu.locator('.wg.check');
        const n = await cs.count();
        let wrong = 0, blank = 0;
        for (let k = 0; k < n; k++) {
          const c = cs.nth(k);
          const key = await c.getAttribute('data-key');
          if (!key) { errors.push(`${tag} ${sid} t${t}: check ${k + 1} has no key`); continue; }
          if (sid === 'day3-1' && t === 0 && k === 0) {           // one wrong answer on purpose
            const other = ['a', 'b', 'c', 'd'].find(x => x !== key[0]);
            await c.locator(`.opt[data-o="${other}"]`).click(); wrong++; continue;
          }
          if (sid === 'day3-4' && t === 0 && k === n - 1) { blank++; continue; }   // one blank on purpose
          await c.locator(`.opt[data-o="${key[0]}"]`).click(); answered++;
        }
        const early = await tu.evaluate(e => [...e.querySelectorAll('.wg.q details.reveal, details[data-sol]')].filter(d => d.offsetParent).length);
        if (early) errors.push(`${tag} ${sid} t${t}: ${early} answers visible before evaluation`);
        const ev = tu.locator('[data-evalt]');
        if (!(await ev.count())) { if (n) errors.push(`${tag} ${sid} t${t}: no evaluate button`); continue; }
        await ev.scrollIntoViewIfNeeded();
        await ev.click();
        if (blank) { const w = await tu.locator('.evwarn').textContent(); if (!/1 question is not answered/.test(w)) errors.push(`${tag}: warning said ${w}`); await ev.click(); }
        await page.waitForTimeout(150);
        const score = await tu.locator('.evscore').textContent();
        const isGate = await tu.evaluate(e => !!e.querySelector('details[data-sol]'));
        const total = isGate ? 1 : n;
        const want = `${total - wrong - blank} / ${total}`;
        if (!score.startsWith(want)) errors.push(`${tag} ${sid} t${t}: score "${score}", expected ${want}`);
        const wl = await tu.locator('.wronglist .wrong').count();
        if (wl !== wrong + blank) errors.push(`${tag} ${sid} t${t}: wrong list has ${wl}, expected ${wrong + blank}`);
        if (isGate) {
          if (!/Correct/.test(await exam.locator('.qmsg').textContent())) errors.push(`${tag} ${sid}: GATE answer not graded correct`);
          const sol = await tu.evaluate(e => !!(e.querySelector('details[data-sol]') || {}).offsetParent);
          if (!sol) errors.push(`${tag} ${sid}: worked solution hidden after evaluation`);
        }
        if (wl && scheme === 'light' && sid === 'day3-1') await tu.locator('.evalbar').screenshot({path: path.join(OUT, `${tag}-03-wronglist.png`)});
        const m = await page.evaluate(MATH_AUDIT, `#${sid}`);
        if (m.texerr || m.raw.length || m.zero || m.lowContrast.length) errors.push(`${tag} ${sid} t${t}: maths ${JSON.stringify(m)}`);
      }
      const wide = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      if (wide > 2) errors.push(`${tag} ${sid}: page scrolls sideways by ${wide}px`);
    }
    report[tag + ' answered checks'] = answered;
    // screenshots of the boxes, with all topics of reading 1 visible one by one
    for (const [sid, t, sel, name] of [['day3-1', 0, '.cue', '04-cue'], ['day3-1', 0, '.note.see', '05-see'], ['day3-1', 2, '.note.card', '06-card'],
                                       ['day3-1', 1, '.note.look', '07-look'], ['day3-2', 1, '.note.see', '08-grid'], ['day3-4', 2, '.fig', '09-figure'],
                                       ['day3-3', 0, '.tblwrap', '10-table'], ['day3-4', 3, '.prob', '11-practice']]) {
      if (!(await page.locator(`#${sid}`).evaluate(e => e.classList.contains('open')))) await page.click(`#${sid} .uh`);
      const tu = page.locator(`#${sid} .tunit[data-t="${t}"]`);
      if (!(await tu.evaluate(e => e.classList.contains('open')))) await tu.locator('.th').click();
      const el = tu.locator(sel).first();
      if (await el.count()) { await el.scrollIntoViewIfNeeded(); await page.waitForTimeout(150); await el.screenshot({path: path.join(OUT, `${tag}-${name}.png`)}); }
      else errors.push(`${tag}: missing ${sid} t${t} ${sel}`);
    }
    // sizes on desktop
    if (size === 'desktop') {
      const sz = await page.evaluate(() => ({
        fig: Math.max(...[...document.querySelectorAll('.unit.open .fig')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect().width), 0),
        cue: Math.max(...[...document.querySelectorAll('.unit.open .cue .cimg')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect().width), 0),
        table: Math.max(...[...document.querySelectorAll('.unit.open .tblwrap')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect().width), 0),
        col: document.querySelector('main#app').getBoundingClientRect().width}));
      report[tag + ' sizes'] = sz;
      if (sz.fig > 540 || sz.cue > 190 || sz.col > 820) errors.push(`${tag}: sizes too big ${JSON.stringify(sz)}`);
    }
    // long-press pin on a figure
    { const tu = page.locator('#day3-4 .tunit[data-t="2"]'); if (!(await tu.evaluate(e => e.classList.contains('open')))) await tu.locator('.th').click(); }
    const fig = page.locator('#day3-4 .tunit[data-t="2"] .fig').first();
    await fig.scrollIntoViewIfNeeded();
    const box = await fig.boundingBox();
    await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
    await page.mouse.down(); await page.waitForTimeout(800); await page.mouse.up();
    await page.waitForTimeout(150);
    const pins = await page.locator('#pins .pin').count();
    if (pins !== 1) errors.push(`${tag}: long press made ${pins} pins`);
    await shot('12-pin');
    const pm = await page.evaluate(MATH_AUDIT, '#pins');
    if (pm.texerr || pm.raw.length || pm.zero) errors.push(`${tag}: maths in pin ${JSON.stringify(pm)}`);
    await page.click('#pins [data-pinx]');
    // calculator
    await page.click('#calcbtn');
    for (const k of ['2', 'mul', '3', 'add', 'sin', '3', '0', 'rp', 'eq']) await page.click(`#fx [data-fx="${k}"]`);
    const res = await page.locator('#fx-res').textContent();
    if (res.trim() !== '6.5') errors.push(`${tag}: calculator 2×3+sin(30) gave ${res}`);
    for (const k of ['ac', '5', 'ncr', '2', 'eq']) await page.click(`#fx [data-fx="${k}"]`);
    const res2 = await page.locator('#fx-res').textContent();
    if (res2.trim() !== '10') errors.push(`${tag}: calculator 5C2 gave ${res2}`);
    const focused = await page.evaluate(() => { const a = document.activeElement; return a && /INPUT|TEXTAREA/.test(a.tagName) ? a.outerHTML.slice(0, 80) : ''; });
    if (focused) errors.push(`${tag}: a text field has focus with the calculator open: ${focused}`);
    if (await page.locator('#fx input, #fx textarea').count()) errors.push(`${tag}: the calculator has a text field`);
    await shot('13-calc');
    await page.click('#fx-x');
    // cue cards view: maths on the back of a card
    await page.evaluate(() => { document.querySelectorAll('[data-tick]').forEach(b => { if (b.classList.contains('tick')) b.click(); }); });
    await page.click('#nav button[data-view="cards"]');
    await page.waitForTimeout(300);
    await page.click('#card').catch(() => {});
    await page.waitForTimeout(700);
    await shot('14-card');
    const cm = await page.evaluate(MATH_AUDIT, '#deck');
    if (cm.texerr || cm.raw.length || cm.zero) errors.push(`${tag}: maths in cue card ${JSON.stringify(cm)}`);
    await ctx.close();
  }
  await browser.close();
  console.log(JSON.stringify(report, null, 1));
  if (errors.length) { console.log('ERRORS (' + errors.length + '):\n' + errors.join('\n')); process.exit(1); }
  console.log('OK, screenshots in', OUT);
})();
