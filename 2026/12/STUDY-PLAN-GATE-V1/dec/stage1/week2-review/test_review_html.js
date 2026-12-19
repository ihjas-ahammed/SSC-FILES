// Test of review_material.html (or the live /review/gate/ page) in headless Chrome,
// at phone (390x844) and desktop (1366x900) sizes, in light and dark themes.
// Covers: per-topic evaluation + wrong-answer list, GATE eval in Worked solution,
// table-option Python Qs (w2d1-4-0 & w2d1-4-1), all replaced Similar GATE Qs,
// single-open section/topic accordions, long-press pin, Casio fx-100 calculator
// (no focused text field on phone), desktop sizing, maths contrast/SVG audit across
// widgets, paper-less mode, cue cards, saved view, OMR practice tab, reload persistence
// and mocked Firebase RTDB sync across two devices.
// Run: NODE_PATH=~/.cache/review-html/node_modules node test_review_html.js [url] [outdir]
const {chromium} = require('playwright-core');
const path = require('path');
const fs = require('fs');
const ARG1 = process.argv[2];
const URL = ARG1 && /^https?:|^file:/.test(ARG1) ? ARG1 : 'file://' + path.join(__dirname, 'review_material.html');
const OUT = (ARG1 && /^https?:|^file:/.test(ARG1) ? process.argv[3] : ARG1) || path.join(__dirname, 'build', 'html-shots');
fs.mkdirSync(OUT, {recursive: true});

const SIZES = {
  phone: {viewport: {width: 390, height: 844}, deviceScaleFactor: 2, isMobile: true, hasTouch: true},
  desktop: {viewport: {width: 1366, height: 900}, deviceScaleFactor: 1},
};

const MATH_AUDIT = (sel) => {
  const root = document.querySelector(sel);
  if (!root) return {raw: [], texerr: 0, zero: 0, lowContrast: [], n: 0};
  const out = {raw: [], texerr: 0, zero: 0, lowContrast: [], n: 0};
  out.texerr = root.querySelectorAll('code.texerr').length;
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let t;
  while ((t = walker.nextNode())) {
    if (t.parentElement.closest('pre,code,script,.fx-expr,.fx-res')) continue;
    if (/\$[^$\s][^$]*\$|\\(frac|text|mathbb|Pi|pi|le|sqrt|equiv|neg|wedge|vee|rightarrow)\b|\x00M/.test(t.nodeValue)) {
      out.raw.push(t.nodeValue.slice(0, 60));
    }
  }
  const lum = (c) => {
    const m = c.match(/[\d.]+/g).map(Number);
    const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); };
    return .2126 * f(m[0]) + .7152 * f(m[1]) + .0722 * f(m[2]);
  };
  const bgOf = (el) => {
    for (let e = el; e; e = e.parentElement) {
      const b = getComputedStyle(e).backgroundColor;
      const a = b.match(/rgba\([^)]*,\s*([\d.]+)\)/);
      if (a && +a[1] < 0.5) continue;
      if (b && b !== 'transparent') return b;
    }
    return getComputedStyle(document.documentElement).backgroundColor;
  };
  root.querySelectorAll('svg').forEach(s => {
    if (!s.querySelector('use') || s.parentElement.closest('svg')) return;
    if (!s.getClientRects().length || s.closest('details:not([open])')) return;
    out.n++;
    const r = s.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) {
      out.zero++;
      (out.zeroAt = out.zeroAt || []).push((s.parentElement.closest('[class]') || {}).className + ' ' + r.width + 'x' + r.height);
    }
    const c = getComputedStyle(s).color, b = bgOf(s);
    const L1 = lum(c), L2 = lum(b), ratio = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
    if (ratio < 3) out.lowContrast.push(c + ' on ' + b + ' in ' + (s.closest('[class]') || s).className);
  });
  out.lowContrast = [...new Set(out.lowContrast)].slice(0, 6);
  out.raw = out.raw.slice(0, 6);
  return out;
};

async function evalCurrentTopic(page, tu, errors, label, {expectBlank = 0, expectWrong = 0, expectTotal = 1} = {}) {
  const early = await tu.evaluate(e => [...e.querySelectorAll('.wg.q details.reveal, details[data-sol]')].filter(d => d.offsetParent).length);
  if (early) errors.push(`${label}: ${early} answers visible before evaluation`);
  const ev = tu.locator('[data-evalt]');
  await ev.scrollIntoViewIfNeeded();
  await ev.click();
  if (expectBlank) {
    const w = await tu.locator('.evwarn').textContent();
    if (!new RegExp(`${expectBlank} question`).test(w)) errors.push(`${label}: blank warning said ${w}`);
    await ev.click();
  }
  await page.waitForTimeout(120);
  const score = await tu.locator('.evscore').textContent();
  const want = `${expectTotal - expectWrong - expectBlank} / ${expectTotal}`;
  if (!score.startsWith(want)) errors.push(`${label}: score "${score}", expected ${want}`);
  const wl = await tu.locator('.wronglist .wrong').count();
  if (wl !== expectWrong + expectBlank) errors.push(`${label}: wrong list has ${wl}, expected ${expectWrong + expectBlank}`);
}

async function openUnitAndTopic(page, unitId, topicIdx) {
  const u = page.locator('#' + unitId);
  const part = await u.evaluate(e => e.closest('.mod').id);
  if (!(await page.locator('#' + part).evaluate(e => e.classList.contains('open')))) {
    await page.click('#' + part + ' .mh');
    await page.waitForTimeout(80);
  }
  if (!(await u.evaluate(e => e.classList.contains('open')))) {
    await u.locator('.uh').click();
    await page.waitForTimeout(150);
  }
  if (topicIdx != null) {
    const tu = u.locator(`.tunit[data-t="${topicIdx}"]`);
    if (!(await tu.evaluate(e => e.classList.contains('open')))) {
      await tu.locator('.th').click();
      await page.waitForTimeout(100);
    }
    return tu;
  }
  return u;
}

(async () => {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome-stable', args: ['--no-sandbox']});
  const errors = [];
  for (const [size, dev] of Object.entries(SIZES)) for (const scheme of ['light', 'dark']) {
    const tag = `${size}-${scheme}`;
    const isPhone = size === 'phone';
    const ctx = await browser.newContext({...dev, colorScheme: scheme, offline: URL.startsWith('file://')});
    if (!URL.startsWith('file://')) {
      await ctx.route(/firebaseio\.com/, r => /event-stream/.test(r.request().headers().accept || '')
        ? r.fulfill({status: 200, contentType: 'text/event-stream', body: ''})
        : r.fulfill({status: 200, contentType: 'application/json', body: 'null'}));
      await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    }
    const page = await ctx.newPage();
    page.on('console', m => {
      if (m.type() === 'error' && !/ERR_INTERNET_DISCONNECTED|ERR_FAILED|ERR_BLOCKED|fonts\./.test(m.text())) {
        errors.push(tag + ': ' + m.text());
      }
    });
    page.on('pageerror', e => errors.push(tag + ' pageerror: ' + e.message));
    const t0 = Date.now();
    await page.goto(URL, {waitUntil: 'load'});
    const tLoad = Date.now() - t0;
    await page.waitForSelector('.mod');
    const shot = async name => page.screenshot({path: path.join(OUT, `${tag}-${name}.png`)});
    await shot('01-home');

    const initCheck = await page.evaluate(() => ({
      mods: document.querySelectorAll('.mod').length,
      openMods: document.querySelectorAll('.mod.open').length,
      carets: document.querySelectorAll('.caret').length,
      navBtns: document.querySelectorAll('#nav button svg').length,
      hasHowTo: document.body.innerText.includes('How to use this book'),
      hasStage: document.body.innerText.includes('STAGE 1'),
    }));
    if (initCheck.mods !== 6) errors.push(`${tag}: expected 6 mods, got ${initCheck.mods}`);
    if (initCheck.openMods !== 0) errors.push(`${tag}: expected 0 open mods on startup, got ${initCheck.openMods}`);
    if (initCheck.carets !== 0) errors.push(`${tag}: expected 0 dropdown carets, got ${initCheck.carets}`);
    if (initCheck.navBtns !== 5) errors.push(`${tag}: expected 5 nav SVGs, got ${initCheck.navBtns}`);
    if (initCheck.hasHowTo || initCheck.hasStage) errors.push(`${tag}: stale metadata present`);

    // 1.1: GATE question evaluated in Worked solution (topic 1), opens worked solution
    await openUnitAndTopic(page, 'w2d1-1', 0);
    const wideCheck = await page.evaluate(() => ({
      hasOpen: document.querySelector('#part-0').classList.contains('has-open'),
      wideCls: document.body.classList.contains('reading-wide'),
      scrollExtra: document.documentElement.scrollWidth - window.innerWidth,
    }));
    if (!wideCheck.hasOpen || !wideCheck.wideCls || wideCheck.scrollExtra > 2) {
      errors.push(`${tag}: wideCheck failed ${JSON.stringify(wideCheck)}`);
    }
    await shot('02-section');
    const exam1 = page.locator('#w2d1-1-0');
    const hdrTxt = await exam1.locator('.wh').textContent();
    if (!/Q\.\d+,\s*\d{4}/.test(hdrTxt) || /GATE DA/i.test(hdrTxt)) errors.push(`${tag}: bad GATE header: ${hdrTxt}`);
    await exam1.locator('.opt[data-o="C"]').click();
    if (!/Answer saved/.test(await exam1.locator('.qmsg').textContent())) errors.push(`${tag}: exam should save, not instant-grade`);
    if (await exam1.locator('.opt.right, .opt.wrong').count()) errors.push(`${tag}: exam instant-graded before eval`);
    const solTu1 = await openUnitAndTopic(page, 'w2d1-1', 1);
    if (await page.locator('#w2d1-1 .tunit.open').count() !== 1) errors.push(`${tag}: opening topic 1 did not close topic 0`);
    await evalCurrentTopic(page, solTu1, errors, `${tag} w2d1-1 gate`, {expectTotal: 1});
    if (!/Correct/.test(await exam1.locator('.qmsg').textContent())) errors.push(`${tag}: w2d1-1 exam not marked correct`);
    const solOpen = await page.locator('#w2d1-1 details[data-sol]').evaluate(d => d.open);
    if (!solOpen) errors.push(`${tag}: worked solution did not open after GATE evaluation`);
    await shot('03-gate-eval');

    // 1.1 Similar GATE (topic 2): generated A* graph, check figure loaded & wrong-answer list works
    const simTu1 = await openUnitAndTopic(page, 'w2d1-1', 2);
    const sim1 = page.locator('#w2d1-1-1');
    if (!/Generated similar/.test(await sim1.locator('.wh').textContent())) errors.push(`${tag}: w2d1-1-1 not replaced`);
    await sim1.locator('.opt[data-o="A"]').click(); // wrong on purpose (key is D)
    await evalCurrentTopic(page, simTu1, errors, `${tag} w2d1-1 sim`, {expectWrong: 1, expectTotal: 1});
    await simTu1.locator('.evalbar').screenshot({path: path.join(OUT, `${tag}-04-wronglist.png`)});
    const wlMath = await page.evaluate(MATH_AUDIT, '#w2d1-1 .evalbar');
    if (wlMath.texerr || wlMath.raw.length || wlMath.zero || wlMath.lowContrast.length) {
      errors.push(`${tag}: wronglist maths ${JSON.stringify(wlMath)}`);
    }

    // 1.2: opening w2d1-2 closes w2d1-1 (single-open section accordion)
    await openUnitAndTopic(page, 'w2d1-2', 0);
    if (await page.locator('.unit.open').count() !== 1) errors.push(`${tag}: opening w2d1-2 did not close w2d1-1`);
    const exam2 = page.locator('#w2d1-2-0');
    await exam2.locator('.opt[data-o="A"]').click();
    await exam2.locator('.opt[data-o="B"]').click();
    const solTu2 = await openUnitAndTopic(page, 'w2d1-2', 1);
    await evalCurrentTopic(page, solTu2, errors, `${tag} w2d1-2 gate`, {expectWrong: 1, expectTotal: 1});
    if (!/Not quite/.test(await exam2.locator('.qmsg').textContent())) errors.push(`${tag}: w2d1-2 MSQ wrong not caught`);

    // 1.4: verify table-option Python Qs (w2d1-4-0 AND w2d1-4-1) are tappable & gradable!
    await openUnitAndTopic(page, 'w2d1-4', 1);
    const exam4 = page.locator('#w2d1-4-0');
    if (await exam4.locator('.opt').count() !== 4) errors.push(`${tag}: w2d1-4-0 missing 4 tappable table options`);
    await exam4.locator('.opt[data-o="B"]').click();
    await evalCurrentTopic(page, page.locator('#w2d1-4 .tunit[data-t="1"]'), errors, `${tag} w2d1-4 gate`, {expectTotal: 1});
    const simTu4 = await openUnitAndTopic(page, 'w2d1-4', 2);
    const sim4 = page.locator('#w2d1-4-1');
    if (await sim4.locator('.opt').count() !== 4) errors.push(`${tag}: w2d1-4-1 missing 4 tappable table options`);
    await sim4.locator('.opt[data-o="B"]').click();
    await evalCurrentTopic(page, simTu4, errors, `${tag} w2d1-4 sim`, {expectTotal: 1});

    // Check replaced Similar GATE figure (2.1 gen-sep-sets, 3.3 gen-venn-labels) & maths audit
    for (const [uid, ti, qid, key] of [
      ['w2d2-1', 3, 'w2d2-1-3', 'AD'],
      ['w2d2-2', 3, 'w2d2-2-3', 'AC'],
      ['w2d2-3', 2, 'w2d2-3-1', 'A'],
      ['w2d3-3', 2, 'w2d3-3-1', 'B'],
      ['w2d3-4', 2, 'w2d3-4-1', 'AC'],
      ['w2d4-3', 2, 'w2d4-3-1', 'C'],
    ]) {
      const tu = await openUnitAndTopic(page, uid, ti);
      const w = page.locator('#' + qid);
      for (const L of key) await w.locator(`.opt[data-o="${L}"]`).click();
      await evalCurrentTopic(page, tu, errors, `${tag} ${qid}`, {expectTotal: 1});
      const ma = await page.evaluate(MATH_AUDIT, '#' + uid);
      if (ma.texerr || ma.raw.length || ma.zero || ma.lowContrast.length) errors.push(`${tag} ${uid} maths: ${JSON.stringify(ma)}`);
    }

    // 4.2 NAT replaced Similar GATE (k = -3) + 4.4 Bayes NAT via Casio fx-100 calculator!
    const sim42 = await openUnitAndTopic(page, 'w2d4-2', 2);
    await page.locator('#w2d4-2-1 .nat input').fill('-3');
    await evalCurrentTopic(page, sim42, errors, `${tag} w2d4-2-1`, {expectTotal: 1});

    await openUnitAndTopic(page, 'w2d4-4', 2);
    const sim44 = page.locator('#w2d4-4-1');
    await sim44.locator('[data-open-calc]').click();
    await page.waitForSelector('#fx.show');
    if (await page.locator('#fx input, #fx textarea').count()) errors.push(`${tag}: #fx contains a text field`);
    const foc = await page.evaluate(() => { const a = document.activeElement; return a && /INPUT|TEXTAREA/.test(a.tagName) ? a.tagName : ''; });
    if (foc) errors.push(`${tag}: text field focused with calculator open: ${foc}`);
    // 2×3 + sin(30) = 6.5
    for (const k of ['2', 'mul', '3', 'add', 'sin', '3', '0', 'rp', 'eq']) await page.click(`#fx [data-fx="${k}"]`);
    if ((await page.locator('#fx-res').textContent()).trim() !== '6.5') errors.push(`${tag}: fx 2*3+sin(30) failed`);
    // 5C2 = 10
    for (const k of ['ac', '5', 'ncr', '2', 'eq']) await page.click(`#fx [data-fx="${k}"]`);
    if ((await page.locator('#fx-res').textContent()).trim() !== '10') errors.push(`${tag}: fx 5C2 failed`);
    // 8!÷(3!×2!) = 3360
    for (const k of ['ac', '8', 'fact', 'div', 'lp', '3', 'fact', 'mul', '2', 'fact', 'rp', 'eq']) await page.click(`#fx [data-fx="${k}"]`);
    if ((await page.locator('#fx-res').textContent()).trim() !== '3360') errors.push(`${tag}: fx 8!/(3!*2!) failed`);
    // 1÷2 S⇔D -> 1⁄2
    for (const k of ['ac', '1', 'div', '2', 'eq', 'sd']) await page.click(`#fx [data-fx="${k}"]`);
    if ((await page.locator('#fx-res').textContent()).trim() !== '1⁄2') errors.push(`${tag}: fx S⇔D failed`);
    // Bayes P(H_G|H_D) = 0.08 / (0.08 + 0.05 + 0.003) ≈ 0.6015 via #fx-use
    for (const k of ['ac', '0', 'dot', '2', 'mul', '0', 'dot', '4', 'div', 'lp', '0', 'dot', '2', 'mul', '0', 'dot', '4', 'add', '0', 'dot', '5', 'mul', '0', 'dot', '1', 'add', '0', 'dot', '3', 'mul', '0', 'dot', '0', '1', 'rp', 'eq']) {
      await page.click(`#fx [data-fx="${k}"]`);
    }
    await shot('05-calc');
    await page.click('#fx-use');
    await page.click('#fx-x');
    await evalCurrentTopic(page, page.locator('#w2d4-4 .tunit[data-t="2"]'), errors, `${tag} w2d4-4 sim`, {expectTotal: 1});
    if (!/Correct/.test(await sim44.locator('.qmsg').textContent())) errors.push(`${tag}: w2d4-4 calc answer not correct`);

    // Stacked derivation (.wdm/.ndm) check on w2d2-3 look box
    await openUnitAndTopic(page, 'w2d2-3', 0);
    const dmCheck = await page.evaluate(() => {
      const w = document.querySelector('#w2d2-3 .wdm');
      const n = document.querySelector('#w2d2-3 .ndm');
      return {
        hasBoth: !!(w && n),
        wVis: w ? getComputedStyle(w).display !== 'none' : false,
        nVis: n ? getComputedStyle(n).display !== 'none' : false,
      };
    });
    if (!dmCheck.hasBoth) errors.push(`${tag}: missing .wdm/.ndm stacked derivation`);
    if (isPhone && (dmCheck.wVis || !dmCheck.nVis)) errors.push(`${tag}: phone should show .ndm not .wdm ${JSON.stringify(dmCheck)}`);
    if (!isPhone && (!dmCheck.wVis || dmCheck.nVis)) errors.push(`${tag}: desktop should show .wdm not .ndm ${JSON.stringify(dmCheck)}`);
    if (scheme === 'light') await shot('06-derivation');

    // Long-press pin on a figure (w2d2-1 q53-sets)
    await openUnitAndTopic(page, 'w2d2-1', 0);
    const fig = page.locator('#w2d2-1 .fig').first();
    await fig.scrollIntoViewIfNeeded();
    const box = await fig.boundingBox();
    await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
    await page.mouse.down(); await page.waitForTimeout(750); await page.mouse.up();
    await page.waitForTimeout(150);
    if (await page.locator('#pins .pin').count() !== 1) errors.push(`${tag}: long press did not create 1 pin`);
    await shot('07-pin');
    const pm = await page.evaluate(MATH_AUDIT, '#pins');
    if (pm.texerr || pm.raw.length || pm.zero) errors.push(`${tag}: pin maths ${JSON.stringify(pm)}`);
    await page.click('#pins [data-pinx]');

    // Desktop sizing cap
    if (!isPhone) {
      await openUnitAndTopic(page, 'w2d2-1', 0);
      const sz = await page.evaluate(() => ({
        fig: Math.max(...[...document.querySelectorAll('.unit.open .fig')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect().width), 0),
        cue: Math.max(...[...document.querySelectorAll('.unit.open .cue .cimg')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect().width), 0),
        col: document.querySelector('main#app').getBoundingClientRect().width,
      }));
      if (sz.fig > 540 || sz.cue > 190 || sz.col > 820) errors.push(`${tag}: desktop sizes too big ${JSON.stringify(sz)}`);
      console.log(tag, 'desktop sizes', JSON.stringify(sz));
    }

    // Blank-warning evaluation check on w1-repair-1 checks (topic 0 has 7 checks)
    const w1t0 = await openUnitAndTopic(page, 'w1-repair-1', 0);
    const c1s = w1t0.locator('.wg.check');
    const cn = await c1s.count();
    for (let k = 0; k < cn - 1; k++) {
      const ck = await c1s.nth(k).getAttribute('data-key');
      await c1s.nth(k).locator(`.opt[data-o="${ck[0]}"]`).click();
    }
    await evalCurrentTopic(page, w1t0, errors, `${tag} w1-repair-1 t0`, {expectBlank: 1, expectTotal: cn});
    const w1ma = await page.evaluate(MATH_AUDIT, '#w1-repair-1');
    if (w1ma.texerr || w1ma.raw.length || w1ma.zero || w1ma.lowContrast.length) {
      errors.push(`${tag}: w1-repair-1 maths ${JSON.stringify(w1ma)}`);
    }
    await shot('08-cue-eval');

    // Paper-less mode check (on w2d1-1)
    await openUnitAndTopic(page, 'w2d1-1', 0);
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.click('#view-read [data-toggle-pl]');
    await page.waitForTimeout(150);
    const plRead = await page.evaluate(() => ({
      on: document.body.classList.contains('paperless'),
      visPaper: [...document.querySelectorAll('[data-paper="1"]')].filter(el => el.offsetParent !== null).length,
    }));
    if (!plRead.on || plRead.visPaper > 0) errors.push(`${tag}: paper-less failed ${JSON.stringify(plRead)}`);
    await page.click('#view-read [data-toggle-pl]');

    // Cue cards unlock + flip + maths audit
    await page.click('#nav [data-view="cards"]');
    if (await page.locator('#card').count() !== 0) errors.push(`${tag}: cue cards unlocked before marking done`);
    await page.click('#deck-go-read');
    await openUnitAndTopic(page, 'w1-repair-1', 0);
    await page.click('#w1-repair-1 .tick');
    await page.click('#nav [data-view="cards"]');
    await page.waitForSelector('#card');
    if (!/9\/33/.test(await page.locator('#deck .boxes').textContent())) errors.push(`${tag}: expected 9/33 unlocked cue cards`);
    await page.click('#card');
    await page.waitForTimeout(600);
    const cm = await page.evaluate(MATH_AUDIT, '#deck');
    if (cm.texerr || cm.raw.length || cm.zero) errors.push(`${tag}: cue card maths ${JSON.stringify(cm)}`);
    await shot('09-card');

    // Practice OMR view check (6 sections, evaluate s1, paper-less 84 Qs, maths audit)
    await page.click('#nav [data-view="practice"]');
    await page.waitForSelector('.prac-sec-card');
    if (await page.locator('.prac-sec-card').count() !== 6) errors.push(`${tag}: expected 6 practice sections`);
    await page.click('[data-p-open="s1"]');
    await page.click('.prac-opt[data-p-opt="B"]');
    await page.click('.prac-npill[data-p-go="17"]');
    await page.click('.prac-opt[data-p-opt="A"]');
    await page.click('[data-p-eval="1"]');
    await page.click('[data-p-eval="force"]');
    await page.waitForSelector('.prac-scorecard');
    if (!/1\s*\/\s*18/.test(await page.locator('.prac-scorebig b').textContent())) errors.push(`${tag}: s1 score wrong`);
    const pm2 = await page.evaluate(MATH_AUDIT, '#prac-root');
    if (pm2.texerr || pm2.raw.length || pm2.zero || pm2.lowContrast.length) errors.push(`${tag}: practice maths ${JSON.stringify(pm2)}`);
    await shot('10-practice');
    await page.click('[data-p-back="1"]');
    await page.click('#prac-root [data-toggle-pl]');
    if (!/0\s*\/\s*84/.test(await page.locator('.prac-sumgrid .prac-stat').nth(2).locator('b').textContent())) {
      errors.push(`${tag}: paper-less practice Q count wrong`);
    }
    await page.click('#prac-root [data-toggle-pl]');

    // Saved view & reload persistence
    await page.click('#nav [data-view="saved"]');
    const savedHtml = await page.locator('#savedlist').textContent();
    if (!/A\*|Q\.47|Similar GATE/.test(savedHtml)) errors.push(`${tag}: wrong answers missing from Saved view`);
    await page.click('#nav [data-view="read"]');
    await page.reload({waitUntil: 'load'});
    await page.waitForSelector('.resume');
    const kept = await page.evaluate(() => JSON.parse(localStorage.getItem('w2rev_v1')).q['w2d1-1-0']);
    if (!kept || kept.ok !== 1) errors.push(`${tag}: evaluated GATE answer not persisted after reload`);

    // Ensure no broken images anywhere across all sections + no sideways scroll
    await page.evaluate(() => {
      document.querySelectorAll('.unit').forEach(u => {
        if (!u.classList.contains('open')) u.querySelector('.uh').click();
      });
    });
    const finalAudit = await page.evaluate(() => ({
      unfilled: [...document.querySelectorAll('.unit .ubody>.in')].filter(i => !i.dataset.ok).length,
      nested: document.querySelectorAll('.unit .unit, .prob .prob, .wg .wg').length,
      texerr: document.querySelectorAll('.texerr').length,
      broken: [...document.querySelectorAll('img')].filter(i => i.getAttribute('src') && i.complete && i.naturalWidth === 0).length,
      wide: document.documentElement.scrollWidth - window.innerWidth,
    }));
    if (finalAudit.unfilled || finalAudit.nested || finalAudit.texerr || finalAudit.broken || finalAudit.wide > 2) {
      errors.push(`${tag}: finalAudit failed ${JSON.stringify(finalAudit)}`);
    }
    console.log(tag, 'load', tLoad, 'ms OK');
    await ctx.close();
  }

  // Mocked Firebase RTDB sync check across two devices
  {
    let cloudDoc = null;
    const syncUrl = 'https://data-science-ef878-default-rtdb.firebaseio.com/gate_week2_review/universal.json';
    const attachMock = async (page) => {
      await page.route('https://data-science-ef878-default-rtdb.firebaseio.com/**', async route => {
        const req = route.request();
        if (req.url() !== syncUrl) { await route.abort(); return; }
        if (req.method() === 'PUT') {
          cloudDoc = JSON.parse(req.postData() || 'null');
          await route.fulfill({status: 200, contentType: 'application/json', body: JSON.stringify(cloudDoc)});
        } else if (req.method() === 'GET') {
          await route.fulfill({status: 200, contentType: 'application/json', body: JSON.stringify(cloudDoc)});
        } else {
          await route.abort();
        }
      });
    };
    const ctx1 = await browser.newContext({viewport: {width: 390, height: 844}, offline: false});
    const p1 = await ctx1.newPage();
    p1.on('pageerror', e => errors.push('sync1 pageerror: ' + e.message));
    await attachMock(p1);
    await p1.goto(URL + '#practice', {waitUntil: 'load'});
    await p1.click('[data-p-open="s6"]');
    const keys6 = ['A','C','B','C','C','B','C','C','A','D'];
    for (let i = 0; i < 10; i++) {
      await p1.click('.prac-opt[data-p-opt="' + keys6[i] + '"]');
      if (i < 9) await p1.click('[data-p-go="' + (i + 1) + '"]');
    }
    await p1.click('[data-p-eval="1"]');
    await p1.waitForTimeout(300);
    if (!cloudDoc || !cloudDoc.prac?.full?.s6 || cloudDoc.prac.full.s6.score !== 10) {
      errors.push('sync1: Firebase PUT did not store s6 score 10/10');
    }
    await ctx1.close();

    const ctx2 = await browser.newContext({viewport: {width: 390, height: 844}, offline: false});
    const p2 = await ctx2.newPage();
    p2.on('pageerror', e => errors.push('sync2 pageerror: ' + e.message));
    await attachMock(p2);
    await p2.goto(URL + '#practice', {waitUntil: 'load'});
    await p2.waitForSelector('[data-psec="s6"] .prac-pill');
    const badge2 = await p2.locator('[data-psec="s6"] .prac-pill').textContent();
    if (!/10\s*\/\s*10\s*\(100%\)/.test(badge2)) errors.push('sync2: fresh device did not pull cloud s6 (' + badge2 + ')');
    await ctx2.close();
  }

  await browser.close();
  if (errors.length) { console.log('PROBLEMS:\n' + errors.join('\n')); process.exit(1); }
  console.log('all checks passed; screenshots in', OUT);
})().catch(e => { console.error(e); process.exit(2); });
