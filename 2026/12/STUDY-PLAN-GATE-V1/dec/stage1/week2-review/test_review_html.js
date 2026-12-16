// Phone test of review_material.html in headless Chrome: loads it, clicks through the main mechanics,
// fails on any console error, and writes screenshots.
// Run: NODE_PATH=~/.cache/review-html/node_modules node test_review_html.js [outdir]
const {chromium} = require('playwright-core');
const path = require('path');
const fs = require('fs');
const OUT = process.argv[2] || path.join(__dirname, 'build', 'html-shots');
fs.mkdirSync(OUT, {recursive: true});
const URL = 'file://' + path.join(__dirname, 'review_material.html');

(async () => {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome-stable', args: ['--no-sandbox']});
  const errors = [];
  for (const scheme of ['light', 'dark']) {
    const ctx = await browser.newContext({viewport: {width: 390, height: 844}, deviceScaleFactor: 2, isMobile: true, hasTouch: true,
      colorScheme: scheme, offline: true});
    const page = await ctx.newPage();
    page.on('console', m => { if (m.type() === 'error' && !/ERR_INTERNET_DISCONNECTED/.test(m.text())) errors.push(scheme + ': ' + m.text()); });
    page.on('pageerror', e => errors.push(scheme + ' pageerror: ' + e.message));
    const t0 = Date.now();
    await page.goto(URL, {waitUntil: 'load'});
    const tLoad = Date.now() - t0;
    await page.waitForSelector('.mod');
    const shot = async name => page.screenshot({path: path.join(OUT, `${scheme}-${name}.png`)});
    await shot('01-home');
    // verify equal Day headers, no "How to use"/instructions, zero dropdown carets, 5 Material tabs
    const initCheck = await page.evaluate(() => ({
      mods: document.querySelectorAll('.mod').length,
      openMods: document.querySelectorAll('.mod.open').length,
      carets: document.querySelectorAll('.caret').length,
      navBtns: document.querySelectorAll('#nav button svg').length,
      hasHowTo: document.body.innerText.includes('How to use this book'),
      hasStage: document.body.innerText.includes('STAGE 1'),
      hasInstr: /tap to flip|Questions are asked one by one|Look at the picture/i.test(document.body.innerText)
    }));
    if (initCheck.mods !== 6) errors.push(scheme + ': expected 6 mods (without front), got ' + initCheck.mods);
    if (initCheck.openMods !== 0) errors.push(scheme + ': expected 0 open mods on startup, got ' + initCheck.openMods);
    if (initCheck.carets !== 0) errors.push(scheme + ': expected 0 dropdown caret icons, got ' + initCheck.carets);
    if (initCheck.navBtns !== 5) errors.push(scheme + ': expected 5 Material SVG tabs, got ' + initCheck.navBtns);
    if (initCheck.hasHowTo || initCheck.hasStage || initCheck.hasInstr) errors.push(scheme + ': stale metadata/instructions still present');
    // open Day 1 (#part-0) and section 1.1; verify auto-expand full width when reading lowest level (.tunit.open)
    await page.click('#part-0 .mh');
    const beforeHasOpen = await page.locator('#part-0').evaluate(m => m.classList.contains('has-open'));
    if (beforeHasOpen) errors.push(scheme + ': Day 1 became full-width before opening text level');
    await page.click('#w2d1-1 .uh');
    await page.waitForTimeout(400);
    const wideCheck = await page.evaluate(() => {
      const m = document.querySelector('#part-0');
      const tu = document.querySelector('#w2d1-1 .tunit.open');
      return {
        hasOpen: m.classList.contains('has-open'),
        wideCls: document.body.classList.contains('reading-wide'),
        tuWidth: tu ? Math.round(tu.getBoundingClientRect().width) : 0,
        scrollExtra: document.documentElement.scrollWidth - window.innerWidth
      };
    });
    if (!wideCheck.hasOpen || !wideCheck.wideCls || wideCheck.tuWidth < 388 || wideCheck.scrollExtra > 2) {
      errors.push(scheme + ': auto-expand full width failed ' + JSON.stringify(wideCheck));
    }
    await shot('02-section');
    // check GATE question header is Q.num, YEAR only (no flagged, no extra tag noise)
    const exam = page.locator('#w2d1-1-0');
    await exam.scrollIntoViewIfNeeded();
    const hdrTxt = await exam.locator('.wh').textContent();
    if (!/Q\.\d+,\s*\d{4}/.test(hdrTxt) || /GATE DA/i.test(hdrTxt) || /flagged/i.test(hdrTxt)) {
      errors.push(scheme + ': unexpected GATE header format: ' + hdrTxt);
    }
    // answer the exam question with the right option (C)
    await exam.locator('.opt[data-o="C"]').click();
    const msg = await exam.locator('.qmsg').textContent();
    if (!/Correct/.test(msg)) errors.push(scheme + ': exam grading said ' + msg);
    await exam.screenshot({path: path.join(OUT, `${scheme}-03-exam.png`)});
    // the worked solution opened
    await exam.locator('[data-tosol]').click();
    await page.waitForTimeout(500);
    const solOpen = await page.locator('#w2d1-1 details[data-sol]').evaluate(d => d.open);
    if (!solOpen) errors.push(scheme + ': solution did not open after answering');
    await page.locator('#w2d1-1 details[data-sol]').screenshot({path: path.join(OUT, `${scheme}-04-solution.png`)});
    // a multi-answer question: 1.2 needs (A) and (C)
    await page.click('#w2d1-2 .uh');
    const q2 = page.locator('#w2d1-2-0');
    await q2.scrollIntoViewIfNeeded();
    await q2.locator('.opt[data-o="A"]').click();
    await q2.locator('.opt[data-o="B"]').click();
    await q2.locator('[data-multigo]').click();
    const m2 = await q2.locator('.qmsg').textContent();
    if (!/Not quite/.test(m2)) errors.push(scheme + ': multi grading said ' + m2);
    await q2.screenshot({path: path.join(OUT, `${scheme}-05-multi.png`)});
    // a numeric exam: 4.1 is 0.5 (#part-3 is Day 4) — test Calculator + "Use in answer"
    await page.click('#part-3 .mh');
    await page.click('#w2d4-1 .uh');
    const q3 = page.locator('#w2d4-1-0');
    await q3.scrollIntoViewIfNeeded();
    await q3.locator('[data-open-calc]').click();
    await page.waitForSelector('#calc-dock.show');
    await page.fill('#calc-expr', '(0.02*0.9)/(0.02*0.9+0.98*0.05)');
    await page.click('#calc-dock [data-ca="eq"]');
    const rBayes = await page.locator('#calc-res').textContent();
    if (!/0\.26865/.test(rBayes)) errors.push(scheme + ': calc Bayes mismatch: ' + rBayes);
    await page.fill('#calc-expr', '8!/(3!*2!)');
    await page.click('#calc-dock [data-ca="eq"]');
    const rFact = await page.locator('#calc-res').textContent();
    if (!/3360/.test(rFact)) errors.push(scheme + ': calc factorial mismatch: ' + rFact);
    await page.fill('#calc-expr', '1/2');
    await page.click('#calc-dock [data-ca="eq"]');
    await page.click('#calc-use');
    await page.click('#calc-close');
    await q3.locator('[data-natgo]').click();
    const m3 = await q3.locator('.qmsg').textContent();
    if (!/Correct/.test(m3)) errors.push(scheme + ': numeric grading via calc said ' + m3);
    await q3.screenshot({path: path.join(OUT, `${scheme}-06-nat.png`)});
    // Week 1 repair (#part-4): cue + check
    await page.click('#part-4 .mh');
    await page.click('#w1-repair-1 .uh');
    const chk = page.locator('#w1-repair-1 .wg.check').first();
    await chk.scrollIntoViewIfNeeded();
    await page.waitForTimeout(300);
    await chk.locator('.opt[data-o="b"]').click();
    const m4 = await chk.locator('.qmsg').textContent();
    if (!/Correct/.test(m4)) errors.push(scheme + ': check grading said ' + m4);
    const cue = page.locator('#w1-repair-1 .cue').first();
    await cue.scrollIntoViewIfNeeded();
    await page.waitForTimeout(300);
    await shot('07-cue-check');
    // code block and readable trace/ref table
    const ex = page.locator('#w1-repair-1 .ex').first();
    await ex.evaluate(e => e.closest('.tunit').querySelector('.th').click());
    await ex.scrollIntoViewIfNeeded();
    await page.waitForTimeout(300);
    await shot('08-code');
    const tbl = page.locator('#w1-repair-1 table.ref').first();
    if (await tbl.count()) {
      await tbl.scrollIntoViewIfNeeded();
      await page.waitForTimeout(200);
      await shot('22-table');
    }
    // paper-less mode toggle in Read view permanently hides paper-heavy Qs + their Worked solution + heavy Practice boxes
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.click('#view-read [data-toggle-pl]');
    await page.waitForTimeout(200);
    const plRead = await page.evaluate(() => {
      const w = document.querySelector('#w2d1-1');
      const topics = [...w.querySelectorAll('.tunit')];
      const workedSol = topics.find(t => /Worked solution/i.test(t.querySelector('.th')?.textContent || ''));
      const similarG = topics.find(t => /Similar GATE/i.test(t.querySelector('.th')?.textContent || ''));
      return {
        on: document.body.classList.contains('paperless'),
        visiblePaper: [...document.querySelectorAll('[data-paper="1"]')].filter(el => el.offsetParent !== null).length,
        notes: document.querySelectorAll('.paper-note').length,
        solHidden: workedSol ? workedSol.offsetParent === null : false,
        simHidden: similarG ? similarG.offsetParent === null : false,
        visTopicsOpen: w.querySelectorAll('.tunit.open:not([data-paper="1"])').length,
        probHidden: [...w.querySelectorAll('.prob[data-paper="1"]')].filter(el => el.offsetParent === null).length
      };
    });
    if (!plRead.on || plRead.visiblePaper > 0 || plRead.notes !== 0 || !plRead.solHidden || !plRead.simHidden || plRead.visTopicsOpen < 1 || plRead.probHidden < 2) {
      errors.push(scheme + ': paper-less read check failed ' + JSON.stringify(plRead));
    }
    // verify separate "Mark as completed" for paper-less (donePl) vs full mode (done)
    await page.click('#w2d1-1 .markdone');
    const plDoneState = await page.evaluate(() => {
      const s = JSON.parse(localStorage.getItem('w2rev_v1'));
      return {
        plBtn: document.querySelector('#w2d1-1 .markdone')?.textContent,
        pctPl: document.getElementById('ringpct')?.textContent,
        donePl: !!s.donePl['w2d1-1'],
        doneFull: !!s.done['w2d1-1']
      };
    });
    if (!/Completed \(Paper-less\)/.test(plDoneState.plBtn) || !plDoneState.donePl || plDoneState.doneFull || plDoneState.pctPl === '0%') {
      errors.push(scheme + ': paper-less separate completion failed ' + JSON.stringify(plDoneState));
    }
    await page.click('#view-read [data-toggle-pl]');
    const fullPct = await page.locator('#ringpct').textContent();
    if (fullPct !== '0%') errors.push(scheme + ': switching to full mode mixed donePl into done (' + fullPct + ')');
    // try-it self grade
    const tn = page.locator('#w2d1-1 .trynew').first();
    await tn.evaluate(e => e.closest('.tunit').querySelector('.th').click());
    await tn.scrollIntoViewIfNeeded();
    await tn.locator('summary').click();
    await tn.locator('[data-self="n"]').click();
    await tn.screenshot({path: path.join(OUT, `${scheme}-09-tryit.png`)});
    // every image in the open sections got its data
    await page.evaluate(() => window.scrollTo(0, 0));
    const broken = await page.evaluate(() => [...document.querySelectorAll('img')].filter(i => i.getAttribute('src') && i.complete && i.naturalWidth === 0).length);
    if (broken) errors.push(scheme + ': ' + broken + ' broken images');
    // cue cards stay locked until at least one section with cues is marked done
    await page.click('#nav [data-view="cards"]');
    await page.waitForTimeout(200);
    if (await page.locator('#card').count() !== 0) errors.push(scheme + ': cue cards showed before any section completed');
    await page.click('#deck-go-read');
    // mark w1-repair-1 (B1, 9 cue cards) done and verify Cue cards unlocks only those 9
    await page.click('#w1-repair-1 .tick');
    await page.click('#nav [data-view="cards"]');
    await page.waitForSelector('#card');
    const deckStats = await page.locator('#deck .boxes').textContent();
    if (!/9\/33/.test(deckStats)) errors.push(scheme + ': expected 9/33 unlocked cue cards, got ' + deckStats);
    await shot('10-cards');
    await page.click('#card');
    await page.waitForTimeout(700);
    await shot('11-card-back');
    await page.click('#nav [data-view="saved"]');
    await shot('12-saved');
    // practice tab: 6 sections, 1-by-1, end-of-section evaluation only
    await page.click('#nav [data-view="practice"]');
    await page.waitForSelector('.prac-sec-card');
    const secCount = await page.locator('.prac-sec-card').count();
    if (secCount !== 6) errors.push(scheme + ': expected 6 practice sections, got ' + secCount);
    await shot('15-practice-hub');
    // start section 1: Q1 has exact SVG
    await page.click('[data-p-open="s1"]');
    await page.waitForSelector('.prac-qcard');
    const q1Svg = await page.locator('.prac-qcard svg.prac-svg').count();
    if (q1Svg !== 1) errors.push(scheme + ': Q1 SVG missing');
    await shot('16-practice-q1');
    // pick B on Q1 and verify NO premature evaluation feedback
    await page.click('.prac-opt[data-p-opt="B"]');
    const premMark = await page.locator('.prac-opt.right, .prac-opt.wrong, .prac-scorecard').count();
    if (premMark) errors.push(scheme + ': practice evaluated before end of section');
    await page.click('[data-p-go="1"]');
    const qnum2 = await page.locator('.prac-qhead .qnum').textContent();
    if (qnum2.trim() !== 'Q2') errors.push(scheme + ': Next did not advance to Q2 (' + qnum2 + ')');
    // inspect Q14 code block
    await page.click('.prac-npill[data-p-go="13"]');
    const q14Code = await page.locator('.prac-qcard .prac-ex').count();
    if (q14Code !== 1) errors.push(scheme + ': Q14 code block missing');
    await shot('17-practice-q14');
    // jump to Q18, answer A (wrong; key is B), click Evaluate -> warns for 16 unanswered
    await page.click('.prac-npill[data-p-go="17"]');
    await page.click('.prac-opt[data-p-opt="A"]');
    await page.click('[data-p-eval="1"]');
    const warnCount = await page.locator('.prac-warn').count();
    if (warnCount !== 1) errors.push(scheme + ': unanswered confirmation warning missing');
    await page.click('[data-p-eval="force"]');
    await page.waitForSelector('.prac-scorecard');
    const scoreTxt = await page.locator('.prac-scorebig b').textContent();
    if (!/1\s*\/\s*18/.test(scoreTxt)) errors.push(scheme + ': expected score 1 / 18, got ' + scoreTxt);
    await shot('18-practice-eval');
    await page.click('[data-p-filter="ok"]');
    if (await page.locator('.prac-revcard').count() !== 1) errors.push(scheme + ': Correct filter count wrong');
    await page.click('[data-p-filter="miss"]');
    if (await page.locator('.prac-revcard').count() !== 17) errors.push(scheme + ': Wrong & Blank filter count wrong');
    // check Q22 and Q45 SVGs in sections 2 and 3
    await page.click('[data-p-back="1"]');
    await page.click('[data-p-open="s2"]');
    await page.click('.prac-npill[data-p-go="3"]'); // Q22
    if (await page.locator('.prac-qcard svg.prac-svg').count() !== 1) errors.push(scheme + ': Q22 SVG missing');
    await shot('19-practice-q22');
    await page.click('[data-p-back="1"]');
    await page.click('[data-p-open="s3"]');
    await page.click('.prac-npill[data-p-go="8"]'); // Q45
    if (await page.locator('.prac-qcard svg.prac-svg').count() !== 1) errors.push(scheme + ': Q45 SVG missing');
    await shot('20-practice-q45');
    await page.click('[data-p-back="1"]');
    // test Paper-less practice filter + Calc button on Q71 (in s4)
    await page.click('#prac-root [data-toggle-pl]');
    await page.waitForTimeout(150);
    const plPracTotal = await page.locator('.prac-sumgrid .prac-stat').nth(2).locator('b').textContent();
    if (!/0\s*\/\s*84/.test(plPracTotal)) errors.push(scheme + ': expected 0 / 84 paper-less practice Qs, got ' + plPracTotal);
    await page.click('[data-p-open="s4"]');
    await page.click('#prac-root .prac-npill[title="Question 71"]');
    await page.click('#prac-root [data-open-calc]');
    await page.waitForSelector('#calc-dock.show');
    await shot('21-calc');
    await page.click('#calc-close');
    await page.click('[data-p-back="1"]');
    await page.click('#prac-root [data-toggle-pl]');
    const widePrac = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    if (widePrac > 2) errors.push(scheme + ': practice view is ' + widePrac + 'px wider than screen');
    // settings tab
    await page.click('#nav [data-view="settings"]');
    await page.waitForTimeout(200);
    await shot('13-settings');
    await page.click('#nav [data-view="read"]');
    await page.click('#nav [data-view="settings"]');
    await page.click('#tpseg [data-tp="1"]');
    await page.click('#rvseg [data-rv="1"]');
    const closedT = await page.evaluate(() => document.querySelectorAll('.unit .tunit:not(.open)').length);
    const closedD = await page.evaluate(() => document.querySelectorAll('.unit .ubody details.reveal:not([open])').length);
    if (closedT || closedD) errors.push(scheme + ': book mode left ' + closedT + ' topics and ' + closedD + ' answers closed');
    await page.click('#tpseg [data-tp="0"]');
    await page.click('#rvseg [data-rv="0"]');
    // reload keeps progress and offers to resume
    await page.click('#nav [data-view="read"]');
    await page.reload({waitUntil: 'load'});
    await page.waitForSelector('.resume');
    await shot('14-resume');
    const kept = await page.evaluate(() => JSON.parse(localStorage.getItem('w2rev_v1')).q['w2d1-1-0']);
    if (!kept || kept.ok !== 1) errors.push(scheme + ': answer not kept after reload');
    const keptPrac = await page.evaluate(() => JSON.parse(localStorage.getItem('w2rev_v1')).prac.full.s1);
    if (!keptPrac || !keptPrac.submitted || keptPrac.score !== 1 || keptPrac.ans.q1 !== 'B') {
      errors.push(scheme + ': practice section evaluation not persisted across reload');
    }
    // retake preserves history
    await page.click('#nav [data-view="practice"]');
    await page.click('[data-psec="s1"] [data-p-retake="s1"]');
    await page.click('[data-psec="s1"] [data-p-retake-yes="s1"]');
    const retaken = await page.evaluate(() => JSON.parse(localStorage.getItem('w2rev_v1')).prac.full.s1);
    if (!retaken || retaken.submitted || !retaken.history || retaken.history.length !== 1) {
      errors.push(scheme + ': retake did not reset section while preserving history');
    }
    await page.click('[data-p-back="1"]');
    await page.click('#nav [data-view="read"]');
    // render every section once to catch broken markup
    const n = await page.evaluate(() => {
      let bad = 0;
      document.querySelectorAll('.unit').forEach(u => { if (!u.classList.contains('open')) u.querySelector('.uh').click(); });
      document.querySelectorAll('.unit .ubody>.in').forEach(i => { if (!i.dataset.ok) bad++; });
      return bad;
    });
    if (n) errors.push(scheme + ': ' + n + ' sections did not fill');
    const unclosed = await page.evaluate(() => document.querySelectorAll('.unit .unit, .prob .prob, .wg .wg').length);
    if (unclosed) errors.push(scheme + ': nested boxes found (markup not closed): ' + unclosed);
    const texerr = await page.evaluate(() => document.querySelectorAll('.texerr').length);
    if (texerr) errors.push(scheme + ': ' + texerr + ' TeX errors');
    const wide = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    if (wide > 2) errors.push(scheme + ': page is ' + wide + 'px wider than the screen');
    console.log(scheme, 'load', tLoad, 'ms');
    await ctx.close();
  }
  // Universal Firebase RTDB sync check across two independent devices (intercepted locally, no live DB mutation)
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
    // answer all 10 questions in Spaced Practice with verified keys (A,C,B,C,C,B,C,C,A,D)
    const keys6 = ['A','C','B','C','C','B','C','C','A','D'];
    for (let i = 0; i < 10; i++) {
      await p1.click('.prac-opt[data-p-opt="' + keys6[i] + '"]');
      if (i < 9) await p1.click('[data-p-go="' + (i + 1) + '"]');
    }
    await p1.click('[data-p-eval="1"]');
    await p1.waitForTimeout(300);
    if (!cloudDoc || !cloudDoc.prac || !cloudDoc.prac.full || !cloudDoc.prac.full.s6 || cloudDoc.prac.full.s6.score !== 10) {
      errors.push('sync1: Firebase PUT did not store evaluated s6 score 10/10');
    }
    if (!cloudDoc || !cloudDoc.prac.full.s6.ans || cloudDoc.prac.full.s6.ans.q91 !== 'A' || Array.isArray(cloudDoc.prac.full.s6.ans)) {
      errors.push('sync1: Firebase ans keys must be q-prefixed object, not array');
    }
    if (cloudDoc && 'activeSec' in cloudDoc.prac) {
      errors.push('sync1: activeSec should stay device-local and not sync to Firebase');
    }
    await ctx1.close();

    // Device 2 opens fresh with empty localStorage and pulls universal cloud state automatically onto Hub
    const ctx2 = await browser.newContext({viewport: {width: 390, height: 844}, offline: false});
    const p2 = await ctx2.newPage();
    p2.on('pageerror', e => errors.push('sync2 pageerror: ' + e.message));
    await attachMock(p2);
    await p2.goto(URL + '#practice', {waitUntil: 'load'});
    await p2.waitForSelector('[data-psec="s6"] .prac-pill');
    const badge2 = await p2.locator('[data-psec="s6"] .prac-pill').textContent();
    if (!/10\s*\/\s*10\s*\(100%\)/.test(badge2)) {
      errors.push('sync2: fresh device did not pull universal cloud score for s6 (' + badge2 + ')');
    }
    await ctx2.close();
  }
  await browser.close();
  if (errors.length) { console.log('PROBLEMS:\n' + errors.join('\n')); process.exit(1); }
  console.log('all checks passed; screenshots in', OUT);
})().catch(e => { console.error(e); process.exit(2); });
