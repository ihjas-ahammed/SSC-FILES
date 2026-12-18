// Phone test of reader/index.html (or the live /gate/today/ page) in headless Chrome.
// Opens every reading, answers each GATE question with its key, answers every check with its key,
// opens the cue cards, fails on any console error and writes screenshots.
// Run: NODE_PATH=~/.cache/review-html/node_modules node test_reader.js [url] [outdir]
const {chromium} = require('playwright-core');
const path = require('path');
const fs = require('fs');
const URL = process.argv[2] || 'file://' + path.join(__dirname, 'reader', 'index.html');
const OUT = process.argv[3] || path.join(__dirname, 'build', 'reader-shots');
fs.mkdirSync(OUT, {recursive: true});
const KEYS = {'day2-1': 'B', 'day2-2': 'C', 'day2-3': 'A', 'day2-4': 'A'};

(async () => {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome-stable', args: ['--no-sandbox']});
  const errors = [];
  const report = {};
  for (const scheme of ['light', 'dark']) {
    const ctx = await browser.newContext({viewport: {width: 390, height: 844}, deviceScaleFactor: 2, isMobile: true, hasTouch: true,
      colorScheme: scheme});
    // keep the test from writing into the shared cloud progress
    await ctx.route(/firebaseio\.com/, r => /event-stream/.test(r.request().headers().accept || '')
      ? r.fulfill({status: 200, contentType: 'text/event-stream', body: ''})
      : r.fulfill({status: 200, contentType: 'application/json', body: 'null'}));
    const page = await ctx.newPage();
    page.on('console', m => { if (m.type() === 'error') errors.push(scheme + ': ' + m.text()); });
    page.on('pageerror', e => errors.push(scheme + ' pageerror: ' + e.message));
    const t0 = Date.now();
    await page.goto(URL, {waitUntil: 'load'});
    await page.waitForSelector('.mod');
    report[scheme + ' load ms'] = Date.now() - t0;
    const shot = name => page.screenshot({path: path.join(OUT, `${scheme}-${name}.png`)});
    await shot('01-home');
    const init = await page.evaluate(() => ({
      title: document.title,
      mods: document.querySelectorAll('.mod').length,
      secs: document.querySelectorAll('.unit').length,
      practiceTabVisible: !!document.querySelector('#nav button[data-view="practice"]').offsetParent,
      h1: document.querySelector('#view-read h1').textContent,
    }));
    report[scheme + ' init'] = init;
    if (init.mods !== 2) errors.push(scheme + ': expected 2 parts, got ' + init.mods);
    if (init.practiceTabVisible) errors.push(scheme + ': OMR practice tab should be hidden');
    await page.click('#part-0 .mh');
    let checks = 0, right = 0, cues = 0, probs = 0;
    for (const sid of Object.keys(KEYS)) {
      await page.click(`#${sid} .uh`);
      await page.waitForTimeout(300);
      // open every topic so every check is in the page
      const heads = page.locator(`#${sid} .tunit:not(.open) .th`);
      while (await heads.count()) { await heads.first().click(); await page.waitForTimeout(80); }
      const exam = page.locator(`#${sid}-0`);
      await exam.scrollIntoViewIfNeeded();
      await exam.locator(`.opt[data-o="${KEYS[sid]}"]`).click();
      const msg = await exam.locator('.qmsg').textContent();
      if (!/Answer saved/.test(msg)) errors.push(`${scheme} ${sid}: exam tap said ${msg}`);
      const cs = page.locator(`#${sid} .wg.check`);
      const n = await cs.count();
      // the last reading leaves one check unanswered, to test the warning and the score
      const skip = sid === 'day2-4' ? n - 1 : -1;
      for (let k = 0; k < n; k++) {
        const c = cs.nth(k);
        const key = await c.getAttribute('data-key');
        if (!key) { errors.push(`${scheme} ${sid}: check ${k + 1} has no key`); continue; }
        if (k === skip) continue;
        await c.locator(`.opt[data-o="${key[0]}"]`).click();
        if (/Correct|Not quite/.test(await c.locator('.qmsg').textContent())) errors.push(`${scheme} ${sid}: check ${k + 1} graded at once`);
        checks++;
      }
      const early = await page.evaluate(s => [...document.querySelectorAll('#' + s + ' .wg.q details.reveal, #' + s + ' details[data-sol]')]
        .filter(d => d.offsetParent).length, sid);
      if (early) errors.push(`${scheme} ${sid}: ${early} answers visible before evaluation`);
      if (sid === 'day2-1') await exam.screenshot({path: path.join(OUT, `${scheme}-02-exam.png`)});
      const ev = page.locator(`#${sid} [data-eval]`);
      await ev.scrollIntoViewIfNeeded();
      if (sid === 'day2-1') await page.locator(`#${sid} .evalbar`).screenshot({path: path.join(OUT, `${scheme}-12-evalbar.png`)});
      await ev.click();
      if (skip >= 0) {
        const warn = await page.locator(`#${sid} .evwarn`).textContent();
        if (!/1 question is not answered/.test(warn)) errors.push(`${scheme} ${sid}: warning said ${warn}`);
        await ev.click();
      }
      await page.waitForTimeout(200);
      const score = await page.locator(`#${sid} .evscore`).textContent();
      const want = skip >= 0 ? `${n} / ${n + 1}` : `${n + 1} / ${n + 1}`;
      if (!score.startsWith(want)) errors.push(`${scheme} ${sid}: score "${score}", expected ${want}`);
      report[`${scheme} ${sid} score`] = score;
      if (sid === 'day2-4') await page.locator(`#${sid} .evalbar`).screenshot({path: path.join(OUT, `${scheme}-13-score.png`)});
      if (!/Correct/.test(await exam.locator('.qmsg').textContent())) errors.push(`${scheme} ${sid}: exam not graded after evaluation`);
      for (let k = 0; k < n; k++) if (/Correct/.test(await cs.nth(k).locator('.qmsg').textContent())) right++;
      const shown = await page.evaluate(s => [...document.querySelectorAll('#' + s + ' .wg.check details.reveal')].filter(d => d.open && d.offsetParent).length, sid);
      if (shown !== n) errors.push(`${scheme} ${sid}: ${shown}/${n} answers open after evaluation`);
      cues += await page.locator(`#${sid} .cue`).count();
      probs += await page.locator(`#${sid} .prob`).count();
      const unmarked = await page.evaluate(s => document.querySelector('#' + s).innerHTML.match(/!!|<->|<==>|\\x00M/g), sid);
      if (unmarked) errors.push(`${scheme} ${sid}: raw markup left: ${unmarked.slice(0, 5)}`);
      const wide = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      if (wide > 2) errors.push(`${scheme} ${sid}: page scrolls sideways by ${wide}px`);
    }
    report[scheme + ' checks'] = `${right}/${checks} answered checks graded correct after evaluation`;
    // try again clears the last reading
    await page.locator('#day2-4 [data-reeval]').click();
    await page.locator('#day2-4 [data-reeval]').click();
    await page.waitForTimeout(150);
    if (!(await page.locator('#day2-4 [data-eval]').count())) errors.push(scheme + ': try again did not reopen the section');
    if (await page.locator('#day2-4 .opt.sel, #day2-4 .opt.right').count()) errors.push(scheme + ': try again left answers marked');
    report[scheme + ' cue boxes / practice'] = `${cues} / ${probs}`;
    if (checks !== 90 || right !== 90) errors.push(`${scheme}: checks ${right}/${checks}, expected 90/90 (one left blank)`);
    // screenshots of the new boxes
    for (const [sel, name] of [['#day2-1 .note.see', '03-see'], ['#day2-1 .note.card', '04-card'], ['#day2-1 .cue', '05-cue'],
                               ['#day2-4 .cue:has(.cimgs)', '06-cue-pair'], ['#day2-4 .ex', '07-code'], ['#day2-3 .note.see', '08-see-graph'],
                               ['#day2-2 .note.see >> nth=2', '09-see-tables'], ['#day2-1 .prob', '10-practice']]) {
      const el = page.locator(sel).first();
      if (await el.count()) { await el.scrollIntoViewIfNeeded(); await el.screenshot({path: path.join(OUT, `${scheme}-${name}.png`)}); }
      else errors.push(`${scheme}: missing ${sel}`);
    }
    await page.click('#nav button[data-view="cards"]');
    await page.waitForTimeout(400);
    await shot('11-cards');
    report[scheme + ' cards text'] = (await page.locator('#deck').innerText()).slice(0, 80).replace(/\n/g, ' | ');
    await ctx.close();
  }
  await browser.close();
  console.log(JSON.stringify(report, null, 1));
  if (errors.length) { console.log('ERRORS:\n' + errors.join('\n')); process.exit(1); }
  console.log('OK, screenshots in', OUT);
})();
