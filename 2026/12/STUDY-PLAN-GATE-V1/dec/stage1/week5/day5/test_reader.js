// Test of the Week 5 Day 5 reader (reader/index.html, or the live /gate/today/ page) in headless Chrome, at phone
// and desktop size, in light and dark. Answers every check and practice question with its key (MSQ: every right
// option; NAT: the number), with one check wrong, one check blank and one practice MSQ half-right on purpose.
// Checks: the unanswered list and its go-to links before evaluation, scores, full wrong cards with solutions (and
// no go-to link) after it, the GATE evaluation, topic-level progress, square corners, smooth "done -> next", maths
// in every widget, sideways scrolling, a long-press pin that fits its content and can be dragged and resized, the
// GATE virtual calculator (30 sin = 0.5, 2 x^y 10 = 1024, 8 log_y x 2 = 3, memory, no text field, no hint text).
// Day 2 additions: every twin is hidden until its original is wrong, then shown in the wrong card and graded on its
// own without changing the score; terms go to the notes, their definition is edited and reset; notes keep their place,
// sort newest first and lead back; progress points and the forecast; pins that wrap; Python boxes edited and reset; the
// a,b format and order of a list NAT; no book or author name in the page.
// Day 3 additions (part "new"): two devices that share an in-memory stand-in for the cloud. The attempt log (a retry adds
// entries), formulas in notes with the live preview, the note line (full width, icons, hidden place), the coloured code
// editor, one running timer and one total for both devices, and the Just look boxes (colours, numbers, closing sentence).
// The four variants (phone/desktop, light/dark) run in six independent parts each (answers to readings 1-2 and 3-4, tools, notes, new, mech), at the same time.
// Week 4, Day 1 additions: the GATE tables side by side (phone too), pin titles, graphs with only a legend (no
// slider, no read-out) that redraw on a drag and can be pinned, a list NAT answered in an equivalent form, the
// column switch and side view with docked pins (desktop), Createday / Review notes saved locally and sent to
// <CLOUD_PATH>/notes, the notes strip on the phone (1/8 of the screen, Reading topics only), the copied review
// draft, and the study timer with its Settings day view (sessions sent to gate_sessions).
// Week 5, Day 1 additions (part "mech"): formulas in a number field, no scrolling past an answer without a dot, dots fixed after
// the final evaluation, maths and growing height in the notes under a box, a twin that stays in place when an option is chosen
// and when news comes from the cloud, SQL that runs in the page, tiles and roots as graphs inside a Just look box.
// Firebase is never reached: the host is mapped to 127.0.0.1 and every request is answered by a local route;
// the writes the page tries are recorded and checked.
// Fails on any console error; writes screenshots.
// Run: NODE_PATH=~/.cache/review-html/node_modules node test_reader.js [url] [outdir] [phone-light/answers|desktop-dark/tools|...]
const {chromium} = require('playwright-core');
const path = require('path');
const fs = require('fs');
const URL = process.argv[2] || 'file://' + path.join(__dirname, 'reader', 'index.html');
const OUT = process.argv[3] || path.join(__dirname, 'build', 'reader-shots');
fs.mkdirSync(OUT, {recursive: true});
// ---- everything that belongs to this day only: a new day changes this block and nothing below it ----
const CFG = {
  part: 'w5d5', label: 'W5D5', store: 'gate_w5d5_v1', cloud: 'gate_week5_day5', otherDay: 'W5D4',
  exam: {1: ['A'], 2: ['A'], 3: ['A', 'B'], 4: ['C']},          // letters, or the number as text
  multi: [1, 3, 4],                                             // the GATE questions that are MSQs (the paper marks them, also with one right option)
  // screenshots of the boxes: section, topic, selector, name
  shots: [[1, 0, '.cue', '05-cue'], [1, 1, '.note.see', '06-see'], [1, 1, '.note.look', '07-look-group'], [2, 1, '.note.look', '08-look-piece'], [1, 2, '.igraph', '09-graph'],
          [2, 2, '.igraph', '09-floor'], [3, 2, '.igraph', '09-kept'], [4, 2, '.igraph', '09-steps'], [1, 3, '.wg.prac:has(table)', '11-problem-table'], [2, 2, '.note.see', '12-see-rates'], [3, 3, '.wg.prac', '13-practice'],
          [3, 1, '.note.look', '08b-look-kept'], [4, 1, '.note.look', '08c-look-half'], [4, 2, '.note.see', '12b-see-log'], [1, 2, '.ex[data-db]', '14-sql']],
  graph: {s: 1, t: 2, legend: /^(same group|and A\.id [<=] B\.id)$/, third: /^and A\.id = B\.id$/},      // three legend buttons; a tap on the third one
  cues3: [1, 0],                                                        // a topic with three cue pictures or more
  seePin: {s: 1, t: 1, title: /^Table/},                                // a table in a [see] box, pinned by a long press
  term: {s: 2, t: 1, word: 'tail', def: /^The probability of being at least/, tex: '$P(X\\ge a)', formulas: 2},      // from FULL_DEF
  draft: {title: 'One row for each group, joined back to its members', topic: 'Give the count back to every member'},           // desktop: the topic of seePin, where the note is written
  attempts: {s: 2, t: 1, topic: 'The chance of one piece'},              // single-answer checks and MSQs, no NAT
  code: {s: 1, t: 2, head: /^SELECT A\.id, A\.album, B\.n/, from: 'A.album = B.album', to: 'A.album = B.album AND B.n > 9', kinds: 1,      // kinds: the query has keywords only, no number and no text
    run: ['1', 'Sun', '4', '2', 'Sea', '2', '3', 'Sun', '4', '4', 'Ice', '1', '5', 'Sun', '4', '6', 'Sea', '2', '7', 'Sun', '4'],
    run2: 'SELECT album, COUNT(*) AS n, AVG(len) FROM Song GROUP BY album ORDER BY n DESC;\nSELECT 1 WHERE NULL > 1', type: '-- <b>a "note"</b>'},
  nat: {s: 1, k: 0},                                                    // a practice topic with a number field
  half: {s: 3, k: 0},                                                   // a practice MSQ that is answered half right
  tiles: null, notebox: {s: 1, t: 1},
  look: {boxes: 4, pictures: 4},
};
const sec = k => `${CFG.part}-${k}`;
const SECS = [1, 2, 3, 4].map(sec);
const ONLY = process.argv[4];
const EXAM = Object.fromEntries(Object.entries(CFG.exam).map(([k, v]) => [sec(k), v]));
const TERMID = 'term-' + CFG.term.word.replace(/[^a-z0-9]+/g, '-');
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
if (!ONLY || !ONLY.includes('/')) {   // no part named: four variants, each in six independent parts, seven browsers at a time;
  // a group ("phone", "desktop-dark", "tools") runs only its parts, so groups can run side by side; WORKERS sets the browsers of one group
  const {spawn} = require('child_process');
  const jobs = ['mech', 'notes', 'tools', 'answers12', 'answers34', 'new'].flatMap(p => ['phone-light', 'phone-dark', 'desktop-light', 'desktop-dark'].map(v => v + '/' + p)).filter(j => !ONLY || j.includes(ONLY)), all = jobs.length, res = [];
  const next = () => { const v = jobs.shift(); if (!v) return Promise.resolve();
    return new Promise(done => { const p = spawn(process.execPath, [__filename, URL, OUT, v]); let o = '';
      p.stdout.on('data', d => o += d); p.stderr.on('data', d => o += d); p.on('close', c => { res.push([v, c, o]); console.log(`${v}: ${c ? 'FAILED\n' + o : 'ok'}`); done(); }); }).then(next); };
  Promise.all(Array.from({length: +process.env.WORKERS || 7}, next)).then(() => { console.log(`${res.filter(x => x[1] === 0).length} of ${res.length} parts ok`);
    process.exit(all > 0 && res.length === all && res.every(x => x[1] === 0) ? 0 : 1); });
} else (async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROME || ['/usr/bin/google-chrome-stable', '/opt/pw-browsers/chromium'].find(f => fs.existsSync(f)),
    args: ['--no-sandbox', '--host-resolver-rules=MAP *.firebaseio.com 127.0.0.1',
    // behind a proxy the proxy looks the host up: send it past the proxy, so that the line above holds for it too
    ...(process.env.HTTPS_PROXY ? ['--proxy-server=' + process.env.HTTPS_PROXY, '--proxy-bypass-list=*.firebaseio.com'] : [])]});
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
    if (tag !== ONLY.split('/')[0]) continue;
    const PART = ONLY.split('/')[1], T0 = Date.now();
    if (PART === 'mech') { await mechParts(browser, tag, dev, scheme); report[tag + ' seconds'] = Math.round((Date.now() - T0) / 1000); continue; }
    if (PART === 'new') { await newParts(browser, tag, dev, scheme); report[tag + ' seconds'] = Math.round((Date.now() - T0) / 1000); continue; }
    const ctx = await browser.newContext({...dev, colorScheme: scheme});
    const writes = [];
    await ctx.route(/firebaseio\.com/, r => { const q = r.request();
      if (q.method() !== 'GET') writes.push(q.method() + ' ' + q.url().replace(/^https:\/\/[^/]+/, ''));
      return /event-stream/.test(q.headers().accept || '')
        ? r.fulfill({status: 200, contentType: 'text/event-stream', body: ''})
        : r.fulfill({status: 200, contentType: 'application/json', body: 'null'}); });
    await ctx.addInitScript(k => { window.__K = k; }, CFG.store); await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    ctx.setDefaultTimeout(7000); ctx.setDefaultNavigationTimeout(45000);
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
    for (const sid of /^answers/.test(PART) ? SECS.filter(x => PART.slice(7).includes(x.slice(-1))) : []) {
      if (!(await page.locator(`#${sid}`).evaluate(e => e.classList.contains('open')))) await page.click(`#${sid} .uh`);
      await page.waitForTimeout(250);
      const openUnits = await page.locator('.unit.open').count();
      if (openUnits !== 1) errors.push(`${tag} ${sid}: ${openUnits} sections open, expected 1`);
      const exam = page.locator(`#${sid}-0`);
      { const wantMulti = CFG.multi.includes(+sid.slice(-1)) ? 1 : 0; if (await exam.locator('.opts.multi').count() !== wantMulti) errors.push(`${tag}: the ${sid} GATE question should ${wantMulti ? '' : 'not '}be an MSQ`); }
      if (typeof EXAM[sid] === 'string') await exam.locator('.nat input').fill(EXAM[sid]);
      else for (const L of EXAM[sid]) await exam.locator(`.opt[data-o="${L}"]`).click();
      await exam.screenshot({path: path.join(OUT, `${tag}-02-exam-${sid}.png`)});
      const topics = await page.locator(`#${sid} .tunit`).count();
      const TOPICS = 5;
      if (topics !== TOPICS) errors.push(`${tag} ${sid}: ${topics} topics, expected ${TOPICS}`);
      for (let t = 0; t < topics; t++) {
        const tu = page.locator(`#${sid} .tunit[data-t="${t}"]`);
        if (!(await tu.evaluate(e => e.classList.contains('open')))) { await tu.locator('.th').click(); await page.waitForTimeout(150); }
        const open = await page.locator(`#${sid} .tunit.open`).count();
        if (open !== 1) errors.push(`${tag} ${sid} topic ${t}: ${open} topics open, expected 1`);
        const isPrac = await tu.evaluate(e => !!e.querySelector('.wg.prac'));
        const qs = tu.locator(isPrac ? '.wg.prac:not(.twin)' : '.wg.check:not(.twin)');
        const tw = await tu.evaluate(e => { const o = [...e.querySelectorAll('.wg.check:not(.twin), .wg.prac:not(.twin)')], t = [...e.querySelectorAll('.wg.twin')];
          return {o: o.length, t: t.length, seen: t.filter(x => x.offsetParent).length, pair: o.every(q => t.some(x => x.dataset.twin === q.id && x.id === q.id + 't')),
            same: o.filter(q => { const x = t.find(y => y.dataset.twin === q.id); return x && x.querySelector('.wb').innerHTML === q.querySelector('.wb').innerHTML; }).length,
            kind: o.every(q => { const x = t.find(y => y.dataset.twin === q.id); return x && !!x.querySelector('.opts.multi') === !!q.querySelector('.opts.multi') && !!x.dataset.nat === !!q.dataset.nat; })}; });
        if (tw.o !== tw.t || tw.seen || !tw.pair || tw.same || !tw.kind) errors.push(`${tag} ${sid} t${t}: twins ${JSON.stringify(tw)}`);
        const n = await qs.count();
        if (isPrac && n !== 4) errors.push(`${tag} ${sid}: ${n} practice questions, expected 4`);
        let wrong = 0, blank = 0;
        for (let k = 0; k < n; k++) {
          const q = qs.nth(k);
          if (!(await q.getAttribute('data-key')) && (await q.getAttribute('data-nat')) === null) { errors.push(`${tag} ${sid} t${t}: question ${k + 1} has no key`); continue; }
          if (sid === sec(1) && t === 0 && k === 0) { await answerQ(q, true); wrong++; continue; }
          if (sid === sec(CFG.half.s) && isPrac && k === CFG.half.k) { await answerQ(q, true); wrong++; continue; }   // MSQ, one of two
          if (sid === sec(4) && t === 0 && k === n - 1) { blank++; continue; }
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
        if (isPrac && wrong + blank) {   // first wrong try: a hint, no answer, no card; green locks; the second wrong try opens all
          const w = tu.locator('.wg.prac.waiting').first();
          const first = await tu.evaluate(e => { const q = e.querySelector('.wg.prac.waiting');
            return {n: e.querySelectorAll('.wg.prac.waiting').length, hint: !!(q && q.querySelector('.phint').offsetParent), sol: !!(q && q.querySelector('details.reveal').offsetParent), cards: e.querySelectorAll('.wronglist .wrong').length}; });
          if (first.n !== wrong + blank || !first.hint || first.sol || first.cards) errors.push(`${tag} ${sid}: first try ${JSON.stringify(first)}`);
          if (scheme === 'light') await w.screenshot({path: path.join(OUT, `${tag}-04h-hint-${sid}.png`)});
          await w.locator('.conf [data-conf="g"]').click();
          const sel = await w.locator('.opt.sel').evaluateAll(a => a.map(x => x.dataset.o).join(''));
          await w.locator('.opt:not(.sel)').first().click();
          if (sel !== await w.locator('.opt.sel').evaluateAll(a => a.map(x => x.dataset.o).join(''))) errors.push(`${tag} ${sid}: a green answer changed`);
          await w.locator('[data-again]').click(); await page.waitForTimeout(200);
          if (await tu.locator('.wg.prac.waiting').count()) errors.push(`${tag} ${sid}: still waiting after the second try`);
          const note = tu.locator('.wg.prac:not(.twin) .unote').first();
          await note.locator('button').click(); await note.locator('textarea').fill('a test note under the problem');
          const saved = await page.evaluate(() => Object.values(JSON.parse(localStorage.getItem(window.__K + '_notes') || '{}')).filter(n => n.tag === 'review' && /under the problem/.test(n.text)).length);
          if (saved !== 1) errors.push(`${tag} ${sid}: ${saved} notes saved under the problem`);
        }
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
          const shown = await tu.evaluate(e => ({n: [...e.querySelectorAll('.wg.twin')].filter(x => x.offsetParent).length, inCard: e.querySelectorAll('.wronglist > .wrong > .wg.twin').length,
            ans: [...e.querySelectorAll('.wg.twin details.reveal')].filter(x => x.offsetParent).length}));
          if (shown.n !== wl || shown.inCard !== wl || shown.ans) errors.push(`${tag} ${sid} t${t}: twins shown ${JSON.stringify(shown)}, expected ${wl}`);
          if (scheme === 'light') await tu.locator('.evalbar').screenshot({path: path.join(OUT, `${tag}-04-wrong-${sid}-t${t}.png`)});
          const twin = tu.locator('.wronglist .wg.twin').first(), before = await tu.locator('.evscore').textContent();
          await twin.locator('[data-twingo]').click();
          if (!/first/.test(await twin.locator('.qmsg').textContent())) errors.push(`${tag} ${sid} t${t}: an empty twin was graded`);
          const tnat = await twin.getAttribute('data-nat');
          if (tnat !== null && tnat.includes(',')) { await twin.locator('.nat input').fill('1'); if (!/Write 2 numbers as a,b, in this order/.test(await twin.locator('.qmsg').textContent())) errors.push(`${tag}: list hint "${await twin.locator('.qmsg').textContent()}"`);
            await twin.locator('.nat input').fill(tnat); } else await answerQ(twin, true);
          await twin.locator('[data-twingo]').click(); await page.waitForTimeout(80);
          let tm = await twin.locator('.qmsg').textContent();
          if (tnat === null || !tnat.includes(',')) {
            if (!/Not quite/.test(tm)) errors.push(`${tag} ${sid} t${t}: wrong twin said "${tm}"`);
            await twin.locator('[data-twinre]').click(); await answerQ(twin, false); await twin.locator('[data-twingo]').click(); await page.waitForTimeout(80); tm = await twin.locator('.qmsg').textContent(); }
          const ta = await twin.evaluate(e => !!(e.querySelector('details.reveal') || {}).offsetParent);
          if (!/Correct/.test(tm) || !ta) errors.push(`${tag} ${sid} t${t}: right twin said "${tm}", answer shown ${ta}`);
          if (before !== await tu.locator('.evscore').textContent()) errors.push(`${tag} ${sid} t${t}: a twin changed the score`);
          if (scheme === 'light') await tu.locator('.evalbar').screenshot({path: path.join(OUT, `${tag}-04b-twin-${sid}-t${t}.png`)});
        }
        if (isPrac) {
          const sols = await tu.evaluate(e => [...e.querySelectorAll('.wg.prac:not(.twin) details.reveal')].filter(d => d.offsetParent).length);
          if (sols !== 4) errors.push(`${tag} ${sid}: ${sols} worked solutions visible after evaluating practice`);
        }
        if (isGate) {
          if (!/Correct/.test(await exam.locator('.qmsg').textContent())) errors.push(`${tag} ${sid}: GATE answer not graded correct`);
          const sol = await tu.evaluate(e => !!(e.querySelector('details[data-sol]') || {}).offsetParent);
          if (!sol) errors.push(`${tag} ${sid}: worked solution hidden after evaluation`);
        }
      }
      // every topic, wrong card and twin of the section is in the page now: one audit covers them all
      const m = await page.evaluate(MATH_AUDIT, `#${sid}`);
      const cut = await page.evaluate(id => [...document.querySelectorAll(`#${id} img`)].filter(i => i.naturalWidth && i.getAttribute('width')).filter(i => { const fit = getComputedStyle(i).objectFit, w = i.clientWidth, h = i.clientHeight;
        return w && h && fit === 'cover' && Math.abs(w / h - i.naturalWidth / i.naturalHeight) > 0.03; }).map(i => i.alt.slice(0, 40)), sid);
      if (cut.length) errors.push(`${tag} ${sid}: pictures with cut sides ${cut.join(' | ')}`);
      if (m.texerr || m.raw.length || m.zero || m.lowContrast.length) errors.push(`${tag} ${sid}: maths ${JSON.stringify(m)}`);
      const wide = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      if (wide > 2) errors.push(`${tag} ${sid}: page scrolls sideways by ${wide}px`);
      const segOn = await page.locator(`#${sid} .uh .segs i.on`).count();
      if (segOn !== TOPICS) errors.push(`${tag} ${sid}: ${segOn} of ${TOPICS} topic segments lit after evaluating every topic`);
    }
    if (/^answers/.test(PART)) {   // two of the four readings: half of the topics
    report[tag + ' answered'] = answered;
    report[tag + ' progress'] = await page.locator('#ringpct').textContent();
    if ((await page.locator('#ringpct').textContent()).trim() !== '50%') errors.push(`${tag}: progress ${await page.locator('#ringpct').textContent()} after every topic`);
    // retry clears a topic, and progress drops by one topic of 20
    { const tu = page.locator(`#${sec(PART.slice(-1))} .tunit[data-t="1"]`);
      if (!(await tu.evaluate(e => e.classList.contains('open')))) await tu.locator('.th').click();
      const rb = tu.locator('[data-reevalt]'); await rb.click(); await rb.click(); await page.waitForTimeout(150);
      const pct = (await page.locator('#ringpct').textContent()).trim();
      if (pct !== '45%') errors.push(`${tag}: after clearing one topic progress is ${pct}, expected 45%`); }
    { const pr = await page.evaluate(() => Object.values(JSON.parse(localStorage.getItem((window.__K + '_prog')) || '{}')));
      if (pr.length < 9 || !pr.every(p => p.t && p.n && p.of === 20 && p.d >= 0)) errors.push(`${tag}: progress points ${pr.length} ${JSON.stringify(pr.slice(0, 2))}`);
      if (!writes.some(w => new RegExp('^PUT /' + CFG.cloud + '/progress/p\\w+\\.json$').test(w))) errors.push(`${tag}: progress not sent to the cloud path`);
    }
    report[tag + ' seconds'] = Math.round((Date.now() - T0) / 1000);
    await ctx.close(); continue; }
    if (PART === 'tools') {
    // screenshots of the boxes
    for (const [k, t, sel, name] of CFG.shots) { const sid = sec(k);
      if (!(await page.locator(`#${sid}`).evaluate(e => e.classList.contains('open')))) await page.click(`#${sid} .uh`);
      const tu = page.locator(`#${sid} .tunit[data-t="${t}"]`);
      if (!(await tu.evaluate(e => e.classList.contains('open')))) await tu.locator('.th').click();
      await page.waitForTimeout(150);
      const el = tu.locator(sel).first();
      if (await el.count()) { await el.scrollIntoViewIfNeeded(); await page.waitForTimeout(200); await el.screenshot({path: path.join(OUT, `${tag}-${name}.png`)}); }
      else errors.push(`${tag}: missing ${sid} t${t} ${sel}`);
    }
    // the graph: only a graph and its legend; a drag redraws it; a legend tap switches the curve
    { await openT(sec(CFG.graph.s), CFG.graph.t); const gr = page.locator(`#${sec(CFG.graph.s)} .tunit[data-t="${CFG.graph.t}"] .igraph`); await gr.scrollIntoViewIfNeeded(); await page.waitForTimeout(200);
      const parts = await gr.evaluate(e => ({range: e.querySelectorAll('input').length, read: !!e.querySelector('.ig-read,.ig-ctl'),
        btns: [...e.querySelectorAll('button')].map(b => b.textContent), text: e.querySelector('.ig-h').textContent}));
      report[tag + ' graph'] = parts;
      if (parts.range || parts.read || parts.btns.some(b => !CFG.graph.legend.test(b)) || /drag|tap|move/i.test(parts.text)) errors.push(`${tag}: graph has controls or instructions ${JSON.stringify(parts)}`);
      const png = () => gr.locator('canvas').evaluate(c => c.toDataURL());
      const a0 = await png(); const cb = await gr.locator('canvas').boundingBox();
      await page.mouse.move(cb.x + cb.width * 0.3, cb.y + cb.height / 2); await page.mouse.down();
      await page.mouse.move(cb.x + cb.width * 0.8, cb.y + cb.height / 2, {steps: 5}); await page.mouse.up();
      const a1 = await png(); if (a0 === a1) errors.push(`${tag}: graph did not redraw on a drag`);
      await gr.locator('.ig-leg button').nth(2).click(); await page.waitForTimeout(80);
      const a2 = await png(); const on = await gr.locator('.ig-leg button.on').textContent();
      if (a2 === a1 || !CFG.graph.third.test(on)) errors.push(`${tag}: legend tap did not switch the curve (${on})`);
      if (scheme === 'light') await gr.screenshot({path: path.join(OUT, `${tag}-09b-graph-switched.png`)});
      // long-press the graph title: a titled pin with a drawn graph
      const hb = await gr.locator('.ig-h').boundingBox();
      await page.mouse.move(hb.x + 20, hb.y + hb.height / 2); await page.mouse.down(); await page.waitForTimeout(800); await page.mouse.up(); await page.waitForTimeout(300);
      const gp = await page.evaluate(() => { const p = document.querySelector('.pin.gpin'); if (!p) return null; const c = p.querySelector('canvas');
        return {title: p.querySelector('.pinh span').textContent, w: c.width, legend: p.querySelectorAll('.ig-leg button').length}; });
      report[tag + ' graph pin'] = gp;
      if (!gp || !/^Graph · /.test(gp.title) || gp.w < 100 || gp.legend !== 3) errors.push(`${tag}: graph pin ${JSON.stringify(gp)}`);
      if (gp) { await shot('15b-graph-pin'); await page.click('.pin.gpin [data-pinx]'); } }
    { const kept = await page.evaluate(() => document.querySelectorAll('.ua span b, .ua span .tt, .ua span button').length); if (kept) errors.push(`${tag}: ${kept} tappable terms in the not-answered lists`); }
    if (await page.locator('.note.card').count()) errors.push(`${tag}: a rules card is shown`);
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
    { if (!(await page.locator('#' + sec(1)).evaluate(e => e.classList.contains('open')))) await page.click('#' + sec(1) + ' .uh');
      const md = page.locator('#' + sec(1) + ' .donebar .markdone'); await md.scrollIntoViewIfNeeded(); await md.click(); await page.waitForTimeout(1700);
      const st = await page.evaluate(([a, b]) => ({one: document.querySelector(a).classList.contains('open'), two: document.querySelector(b).classList.contains('open'),
        top: document.querySelector(b).getBoundingClientRect().top}), ['#' + sec(1), '#' + sec(2)]);
      if (st.one || !st.two || st.top < 0 || st.top > 200) errors.push(`${tag}: mark done did not move on to the next section ${JSON.stringify(st)}`); }
    // long-press pin on a table: fits its content, drags, resizes
    { const tu = page.locator(`#${sec(CFG.seePin.s)} .tunit[data-t="${CFG.seePin.t}"]`);
      if (!(await page.locator('#' + sec(CFG.seePin.s)).evaluate(e => e.classList.contains('open')))) await page.click('#' + sec(1) + ' .uh');
      if (!(await tu.evaluate(e => e.classList.contains('open')))) await tu.locator('.th').click(); }
    const tbl = page.locator(`#${sec(CFG.seePin.s)} .tunit[data-t="${CFG.seePin.t}"] .note.see .tblwrap`).first();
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
      const ptitle = await page.locator('.pin .pinh span').textContent();
      report[tag + ' pin title'] = ptitle;
      if (!CFG.seePin.title.test(ptitle)) errors.push(`${tag}: pin title "${ptitle}"`);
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
    { const ct = await page.locator('#gcalc').evaluate(e => ({hint: !!e.querySelector('.gc-hint'), text: e.textContent}));
      if (ct.hint || /As in the GATE|type the number|deletes a digit/.test(ct.text)) errors.push(`${tag}: the calculator shows instructions`); }
    const gcBox = await page.locator('#gcalc').boundingBox();
    if (gcBox.x < -1 || gcBox.x + gcBox.width > dev.viewport.width + 1 || gcBox.y < 0) errors.push(`${tag}: calculator off screen ${JSON.stringify(gcBox)}`);
    await run(['d3', 'd0', 'sin']);
    await shot('17-calc');
    await page.click('#gc-x');
    }
    if (PART === 'notes') {
    // notes: the phone strip (Reading topics only) or the desktop side view; saved locally and sent to <CLOUD_PATH>/notes
    if (size === 'phone') {
      if (await page.locator('#gcalc.show').count()) await page.click('#gc-x');
      const tu = await openT(sec(2), 0); await page.waitForTimeout(700);
      const st = await page.evaluate(() => { const n = document.querySelector('#nstrip'); const r = n.getBoundingClientRect();
        return {on: document.body.classList.contains('strip'), h: Math.round(r.height), top: Math.round(r.top), toph: document.querySelector('#top').offsetHeight,
                font: parseFloat(getComputedStyle(document.querySelector('#ns-in')).fontSize)}; });
      report[tag + ' strip'] = st;
      if (!st.on || st.h < 95 || st.h > 115 || Math.abs(st.top - st.toph) > 2 || st.font < 16) errors.push(`${tag}: notes strip ${JSON.stringify(st)}`);
      await page.click('#nstrip [data-ntag="review"]');
      await page.fill('#ns-in', 'Why is the last key not checked?'); await page.waitForTimeout(1200);
      const chips = await page.locator('#ns-chips .chip').count();
      if (chips !== 1) errors.push(`${tag}: ${chips} note chips after typing a note`);
      await shot('19-strip');
      await openT(sec(2), 3); await page.waitForTimeout(700);
      if (await page.evaluate(() => document.body.classList.contains('strip'))) errors.push(`${tag}: notes strip shown in Practice`);
      await page.click('#notesbtn'); await page.waitForTimeout(250);
      const sheet = await page.evaluate(() => ({on: document.body.classList.contains('side-sheet'), items: document.querySelectorAll('#note-list .nitem').length,
        ta: parseFloat(getComputedStyle(document.querySelector('#note-in')).fontSize)}));
      if (!sheet.on || sheet.items !== 1 || sheet.ta < 16) errors.push(`${tag}: notes sheet ${JSON.stringify(sheet)}`);
      await shot('20-notes-sheet');
      await page.click('#notesbtn');
    } else {
      if (await page.locator('#gcalc.show').count()) await page.click('#gc-x');
      await page.click('#laysw [data-lay="left"]'); await page.waitForTimeout(300);
      await openT(sec(CFG.seePin.s), CFG.seePin.t); await page.waitForTimeout(400);
      const sv = await page.evaluate(() => { const m = document.querySelector('main#app').getBoundingClientRect(), s = document.querySelector('#side').getBoundingClientRect();
        return {mainL: Math.round(m.left), mainR: Math.round(m.right), sideL: Math.round(s.left), sideR: Math.round(s.right), sideW: Math.round(s.width),
                scroll: getComputedStyle(document.querySelector('#side')).overflowY}; });
      report[tag + ' side view'] = sv;
      if (sv.mainL > 130 || sv.sideL - sv.mainR < 8 || sv.sideL < sv.mainR || sv.sideR > 1366 || sv.sideW < 300 || sv.scroll !== 'auto') errors.push(`${tag}: side view ${JSON.stringify(sv)}`);
      const fig = page.locator(`#${sec(CFG.seePin.s)} .tunit[data-t="${CFG.seePin.t}"] .note.see .tblwrap`).first();
      await fig.scrollIntoViewIfNeeded(); const fb = await fig.boundingBox();
      await page.mouse.move(fb.x + 10, fb.y + fb.height / 2); await page.mouse.down(); await page.waitForTimeout(800); await page.mouse.up(); await page.waitForTimeout(250);
      const docked = await page.evaluate(() => ({side: document.querySelectorAll('#side-pins .pin').length, float: document.querySelectorAll('#pins .pin').length,
        title: (document.querySelector('#side-pins .pin .pinh span') || {}).textContent}));
      report[tag + ' docked pin'] = docked;
      if (docked.side !== 1 || docked.float || !/^Table \(/.test(docked.title || '')) errors.push(`${tag}: docked pin ${JSON.stringify(docked)}`);
      await page.click('#side [data-ntag="createday"]');
      await page.fill('#note-in', 'Add a picture of the validation set'); await page.waitForTimeout(1200);
      await page.click('#note-new');
      await page.click('#side [data-ntag="review"]');
      await page.fill('#note-in', 'Why is the test set used only once?'); await page.waitForTimeout(1200);
      await shot('19-side-view');
      await page.click('#laysw [data-lay="right"]'); await page.waitForTimeout(300); await shot('20-side-right');
      const right = await page.evaluate(() => ({main: Math.round(document.querySelector('main#app').getBoundingClientRect().right), side: Math.round(document.querySelector('#side').getBoundingClientRect().right)}));
      if (right.main < 1300 || right.side > right.main) errors.push(`${tag}: column right ${JSON.stringify(right)}`);
      await page.evaluate(() => { if (navigator.clipboard) navigator.clipboard.writeText = t => { window.__copied = t; return Promise.resolve(); }; });
      await page.click('#note-copy'); await page.waitForTimeout(400);
      const draft = await page.evaluate(async () => { if (window.__copied) return window.__copied; const ta = document.querySelector('#note-draft'); if (ta) return ta.value;
        try { return await navigator.clipboard.readText(); } catch (e) { return ''; } });
      report[tag + ' draft'] = draft.split('\n').slice(0, 9).join(' | ');
      if (!draft.includes(`#1 ${CFG.draft.title}\n+createday: Add a picture of the validation set (topic: ${CFG.draft.topic})\n+review: Why is the test set`))
        errors.push(`${tag}: review draft ${JSON.stringify(draft.slice(0, 400))}`);
      await page.click('#laysw [data-lay="centre"]'); await page.waitForTimeout(200);
      const back = await page.evaluate(() => ({side: !!(document.querySelector('#side') || {}).offsetParent, pins: document.querySelectorAll('#pins .pin').length}));
      if (back.side || back.pins !== 1) errors.push(`${tag}: back to centre ${JSON.stringify(back)}`);
      await page.click('.pin [data-pinx]');
    }
    { const ln = await page.evaluate(() => Object.values(JSON.parse(localStorage.getItem((window.__K + '_notes')) || '{}')).filter(n => !n.del));
      const want = size === 'phone' ? 1 : 2;
      if (ln.length !== want || ln.some(n => !n.sid || !n.topic || !/^(createday|review)$/.test(n.tag))) errors.push(`${tag}: stored notes ${JSON.stringify(ln).slice(0, 300)}`);
      const nw = writes.filter(w => new RegExp('^PUT /' + CFG.cloud + '/notes/n[\\w]+\\.json$').test(w));
      if (nw.length < want) errors.push(`${tag}: notes not sent to the cloud path: ${JSON.stringify(writes.slice(-6))}`); }
    // Day 2: terms, the definition editor, sorting, the place of a note, code boxes, no source names
    { const phone = size === 'phone';
      if (!phone) { await page.click('#laysw [data-lay="left"]'); await page.waitForTimeout(250); }
      const tu = await openT(sec(CFG.term.s), CFG.term.t); await page.waitForTimeout(300);
      const tt = tu.locator('b.term.tt', {hasText: new RegExp('^' + CFG.term.word + '$')}).first(); await tt.scrollIntoViewIfNeeded(); await tt.click(); await page.waitForTimeout(150);
      await tt.click();
      if (phone) { await page.click('#notesbtn'); await page.waitForTimeout(250); }
      const L = () => page.evaluate(() => [...document.querySelectorAll('#note-list .nitem')].map(e => ({id: e.dataset.nid, tag: e.querySelector('.nt').textContent, t: e.querySelector('.nx').textContent, pos: !!e.querySelector('[data-npos]')})));
      let l = await L();
      if (l.length !== (phone ? 2 : 3) || l[0].tag !== 'Term' || !new RegExp('^' + CFG.term.word + CFG.term.def.source.slice(1), 'i').test(l[0].t) || l.some(x => !x.pos)) errors.push(`${tag}: notes after a term tap ${JSON.stringify(l)}`);
      const id = '#note-list [data-nid="' + TERMID + '"]';
      await page.locator(id + ' .ndef').dblclick(); await page.waitForTimeout(100);
      const fs2 = await page.locator(id + ' textarea').evaluate(e => parseFloat(getComputedStyle(e).fontSize));
      if (fs2 < 16) errors.push(`${tag}: definition field ${fs2}px`);
      await page.evaluate(() => document.querySelector('#nstrip [data-ntag], #side [data-ntag]') && window.dispatchEvent(new Event('resize'))); await page.waitForTimeout(650);   // a background repaint must not close the field
      await page.fill(id + ' textarea', 'My own words'); await page.keyboard.press('Enter'); await page.waitForTimeout(150);
      if (!/My own words/.test(await page.locator(id + ' .ndef').textContent())) errors.push(`${tag}: definition not edited`);
      await shot('23-notes-sorted');
      await page.click(id + ' [data-nreset]'); await page.waitForTimeout(100);
      if (!CFG.term.def.test(await page.locator(id + ' .ndef').textContent()) || await page.locator(id + ' [data-nreset]').count()) errors.push(`${tag}: definition not reset`);
      await page.selectOption('#note-sort', 'old'); l = await L(); if (l[l.length - 1].tag !== 'Term') errors.push(`${tag}: oldest first ${JSON.stringify(l.map(x => x.tag))}`);
      await page.selectOption('#note-sort', 'sec'); if (!(await page.locator('#note-list .nl-g').count())) errors.push(`${tag}: by section has no groups`);
      await page.selectOption('#note-sort', 'new');
      const pos = await page.evaluate(() => Object.values(JSON.parse(localStorage.getItem((window.__K + '_notes')))).map(n => n.pos));
      if (pos.some(p => !p || typeof p.t !== 'number' || !(p.f >= 0) || !(p.y > 0))) errors.push(`${tag}: note places ${JSON.stringify(pos)}`);
      report[tag + ' note places'] = pos;
      // the place leads back: close the section first
      const y0 = await page.evaluate(id => JSON.parse(localStorage.getItem((window.__K + '_notes')))[id].pos, TERMID);
      await page.evaluate(() => window.scrollTo(0, 0)); await page.locator(id + ' [data-npos]').click(); await page.waitForTimeout(1400);
      const back = await page.evaluate(w => ({t: +document.querySelector('.unit.open .tunit.open').dataset.t, sid: document.querySelector('.unit.open').dataset.s, y: window.scrollY,
        vis: (() => { const r = [...document.querySelectorAll('.tunit.open b.term.tt')].find(b => b.textContent === w).getBoundingClientRect(); return r.top > 0 && r.top < innerHeight; })()}), CFG.term.word);
      if (back.sid !== sec(CFG.term.s) || back.t !== y0.t || !back.vis) errors.push(`${tag}: note place led to ${JSON.stringify(back)}, wanted ${JSON.stringify(y0)}`);
      if (!phone) {   // two small pins stand side by side, a third wraps
        const pinOf = async (loc) => { await loc.scrollIntoViewIfNeeded(); await page.waitForTimeout(150); const b = await loc.boundingBox(); await page.mouse.move(b.x + 12, b.y + b.height / 2); await page.mouse.down(); await page.waitForTimeout(750); await page.mouse.up(); await page.waitForTimeout(200); };
        const tc = await openT(sec(CFG.cues3[0]), CFG.cues3[1]); for (const k of [0, 1, 2]) await pinOf(tc.locator('.cue .cimg').nth(k));
        const r = await page.evaluate(() => { const s = document.querySelector('#side-pins').getBoundingClientRect(); return {w: Math.round(s.width), pins: [...document.querySelectorAll('#side-pins .pin')].map(p => { const b = p.getBoundingClientRect(); return [Math.round(b.left - s.left), Math.round(b.top - s.top), Math.round(b.width)]; })}; });
        report[tag + ' wrapped pins'] = r;
        if (r.pins.length !== 3 || r.pins[0][1] !== r.pins[1][1] || r.pins[1][0] < r.pins[0][2] || r.pins.some(p => p[0] + p[2] > r.w + 2)) errors.push(`${tag}: pins do not sit side by side ${JSON.stringify(r)}`);
        await shot('24-pins-wrap');
        while (await page.locator('.pin').count()) await page.locator('.pin [data-pinx]').first().click();
        await page.click('#laysw [data-lay="centre"]'); await page.waitForTimeout(150);
      }
      if (CFG.code) {
      // the Python box
      const t0 = await openT(sec(CFG.code.s), CFG.code.t), ex = t0.locator('.ex[data-py]'); await ex.scrollIntoViewIfNeeded();
      const orig = await ex.evaluate(e => e._src);
      await ex.locator('[data-pyedit]').click();
      if ((await ex.locator('textarea').inputValue()) !== orig || !CFG.code.head.test(orig)) errors.push(`${tag}: editor does not hold the code`);
      await ex.locator('textarea').fill(orig.replace(CFG.code.from, CFG.code.to));
      const src = await ex.evaluate(e => e.querySelector('script.src').textContent); if (!src.includes(CFG.code.to)) errors.push(`${tag}: the edited code is not what Run uses`);
      await ex.screenshot({path: path.join(OUT, `${tag}-25-code-edit.png`)});
      await ex.locator('[data-pyreset]').click();
      const rs = await ex.evaluate(e => ({src: e.querySelector('script.src').textContent === e._src, ta: !!e.querySelector('textarea'), pre: !!e.querySelector('pre').offsetParent, st: localStorage.getItem((window.__K + '_code'))}));
      if (!rs.src || rs.ta || !rs.pre || rs.st !== '{}') errors.push(`${tag}: code not reset ${JSON.stringify(rs)}`);
      }
      const names = await page.evaluate(() => { const d = JSON.parse(document.querySelector('#bookdata').textContent); const t = Object.values(d.secs).join(' ').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ');
        return t.match(/Bishop|Silberschatz|Korth|Thomas|Strang|Cormen|Goodrich|Russell|Norvig|Deisenroth|Rosen|\bRoss\b|\bRice\b|textbook|§|Theorem \d/i); });
      if (names) errors.push(`${tag}: the page names a source: ${names[0]}`);
    }
    // progress points and the forecast: 18 of 20 topics as saved points, then the rest is predicted
    {
      const p2 = await ctx.newPage(); p2.on('pageerror', e => errors.push(tag + ' forecast page: ' + e.message));
      await p2.addInitScript(() => { const o = {}; [1, 2, 3, 5, 6, 8].forEach((n, k) => { o['p' + k] = {id: 'p' + k, t: Date.now() - (6 - k) * 9e5, n, of: 20, d: [7, 9, 6, 15, 8, 14][k] * 6e4}; });
        localStorage.setItem((window.__K + '_prog'), JSON.stringify(o)); localStorage.setItem((window.__K + '_act'), '0'); });
      await p2.goto(URL, {waitUntil: 'load'}); await p2.waitForSelector('.mod'); await p2.click('#nav button[data-view="settings"]'); await p2.waitForTimeout(400);
      const fc = await p2.evaluate(() => ({line: document.querySelector('#prog-line').textContent, dots: document.querySelectorAll('#prog-plot .pt').length, f: !!document.querySelector('#prog-plot .f'), rows: document.querySelectorAll('#prog-table tbody tr').length}));
      report[tag + ' forecast'] = fc;
      // least squares by hand for (0,0),(7,1),(16,2),(22,3),(37,5),(45,6),(59,8): the line reaches 20 at 148.6 min -> 90 min left
      const X = [0, 7, 16, 22, 37, 45, 59], Y = [0, 1, 2, 3, 5, 6, 8], av = a => a.reduce((p, q) => p + q) / a.length, mx = av(X), my = av(Y);
      const m = X.reduce((a, x, i) => a + (x - mx) * (Y[i] - my), 0) / X.reduce((a, x) => a + (x - mx) ** 2, 0), left = Math.round((20 - (my - m * mx)) / m - 59);
      const said = fc.line.match(/About (?:(\d+) h )?(\d+) min/); const got = said ? (+said[1] || 0) * 60 + +said[2] : -1;
      const shown8 = /8 of 20 topics done/.test(fc.line);
      if (fc.dots !== 6 || !fc.f || fc.rows !== 6 || Math.abs(got - left) > 1) errors.push(`${tag}: forecast ${JSON.stringify(fc)}, expected ${left} min left (line says 8 of 20: ${shown8})`);
      const bb = await p2.locator('#prog-plot svg').boundingBox(); await p2.mouse.move(bb.x + bb.width * 0.3, bb.y + bb.height / 2); await p2.waitForTimeout(80);
      const tip = await p2.locator('.prog-tip').textContent(); if (!/topics at \d+ min/.test(tip)) errors.push(`${tag}: chart read-out "${tip}"`);
      await p2.locator('#progcard').screenshot({path: path.join(OUT, `${tag}-26-forecast.png`)});
      await p2.close(); }
    // the study timer: start, stop, the session in Settings > Sessions and in gate_sessions
    { await page.click('#timerbtn'); await page.waitForTimeout(100);
      await page.click('#gt-go'); await page.waitForTimeout(1200);
      const running = await page.evaluate(() => ({btn: document.querySelector('#timert').textContent, run: document.querySelector('#timerbtn').classList.contains('run')}));
      if (!running.run || !/^\d+:\d\d$/.test(running.btn)) errors.push(`${tag}: timer not running ${JSON.stringify(running)}`);
      await page.evaluate(() => localStorage.setItem('gate_timer_run', String(Date.now() - 25 * 60000)));
      await page.waitForTimeout(1100); await shot('21-timer');
      await page.click('#gt-go'); await page.waitForTimeout(300); await page.click('#gt-x');
      await page.click('#nav button[data-view="settings"]'); await page.waitForTimeout(500);
      const ses = await page.evaluate(() => ({ev: [...document.querySelectorAll('#sess-cal .sess-ev')].map(e => e.textContent), sum: document.querySelector('#sess-sum').textContent}));
      report[tag + ' sessions'] = ses;
      if (ses.ev.length !== 1 || !ses.ev[0].includes(CFG.label + ' · 25 min') || !/25 min in 1 session/.test(ses.sum)) errors.push(`${tag}: sessions ${JSON.stringify(ses)}`);
      if (!writes.some(w => /^PUT \/gate_sessions\/s\w+\.json$/.test(w))) errors.push(`${tag}: session not sent to gate_sessions`);
      await page.locator('#sesscard').scrollIntoViewIfNeeded(); await page.waitForTimeout(150);
      await page.locator('#sesscard').screenshot({path: path.join(OUT, `${tag}-22-sessions.png`)});
      await page.click('#nav button[data-view="read"]'); await page.waitForTimeout(200); }
    }
    if (PART === 'notes') report[tag + ' cloud writes (routed, never sent)'] = [...new Set(writes.map(w => w.replace(/\/[^/]+\.json$/, '/…')))];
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
    report[tag + ' seconds'] = Math.round((Date.now() - T0) / 1000);
    await ctx.close();
  }
  await browser.close();
  finish();
})().catch(e => { console.log(String(e).slice(0, 400)); finish(); process.exit(1); });
function finish() {
  fs.writeFileSync(path.join(OUT, `report-${ONLY.replace('/', '-')}.json`), JSON.stringify(report, null, 1));
  if (errors.length) { console.log('ERRORS (' + errors.length + '):\n' + errors.join('\n')); process.exit(1); }
  console.log('OK, screenshots in', OUT);
}

// ---------------------------------------------------------------- part "new": web rules 29-35, two devices, one stand-in cloud
async function newParts(browser, tag, dev, scheme) {
  const db = {};   // the stand-in for the database: GET, PUT and PATCH on a tree
  const seat = u => decodeURIComponent(new (globalThis.URL)(u).pathname).replace(/\.json$/, '').split('/').filter(Boolean);
  const route = r => { const q = r.request(), p = seat(q.url());
    if (/event-stream/.test(q.headers().accept || '')) return r.fulfill({status: 200, contentType: 'text/event-stream', body: ''});
    let o = db; for (const k of p.slice(0, -1)) o = (o[k] = o[k] || {});
    const last = p[p.length - 1];
    if (q.method() === 'PUT') o[last] = JSON.parse(q.postData()); else if (q.method() === 'PATCH') o[last] = Object.assign(o[last] || {}, JSON.parse(q.postData()));
    return r.fulfill({status: 200, contentType: 'application/json', body: JSON.stringify(o[last] === undefined ? null : o[last])}); };
  const bad = (what, x) => errors.push(`${tag} new: ${what} ${typeof x === 'string' ? x : JSON.stringify(x)}`.slice(0, 500));
  const device = async (name, clock) => { const c = await browser.newContext({...dev, colorScheme: scheme}); c.setDefaultTimeout(7000); c.setDefaultNavigationTimeout(45000);
    await c.addInitScript(k => { window.__K = k; }, CFG.store); await c.route(/firebaseio\.com/, route); await c.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    const p = await c.newPage(); if (clock) await p.clock.install();
    p.on('pageerror', e => bad(name + ' pageerror', e.message)); p.on('console', m => { if (m.type() === 'error' && !/net::ERR_FAILED|ERR_BLOCKED|fonts\./.test(m.text())) bad(name, m.text()); });
    await p.goto(URL, {waitUntil: 'load'}); await p.waitForSelector('.mod'); return p; };
  const A = await device('A');
  const wait = ms => A.waitForTimeout(ms);
  const open = async (p, sid, t) => { if (!(await p.locator('#' + sid).isVisible())) await p.click('#part-0 .mh');
    if (!(await p.locator('#' + sid).evaluate(e => e.classList.contains('open')))) { await p.click(`#${sid} .uh`); await wait(200); }
    const tu = p.locator(`#${sid} .tunit[data-t="${t}"]`); if (!(await tu.evaluate(e => e.classList.contains('open')))) { await tu.locator('.th').click(); await wait(150); } return tu; };
  // 29: the attempt log
  { const tu = await open(A, sec(CFG.attempts.s), CFG.attempts.t), qs = tu.locator('.wg.check:not(.twin)'), n = await qs.count();
    const right = async k => { const q = qs.nth(k); for (const L of (await q.getAttribute('data-key')).split('')) await q.locator(`.opt[data-o="${L}"]`).click(); };
    const k0 = await qs.nth(0).getAttribute('data-key'), w0 = k0 === 'a' ? 'b' : 'a';
    await qs.nth(0).locator(`.opt[data-o="${w0}"]`).click(); for (let k = 1; k < n - 1; k++) await right(k);      // one wrong, one left out
    await tu.locator('[data-evalt]').click(); await tu.locator('[data-evalt]').click(); await wait(250);
    const twin = tu.locator('.wronglist .wg.twin').first(); await twin.locator(`.opt[data-o="${await twin.getAttribute('data-key')}"]`).click(); await twin.locator('[data-twingo]').click(); await wait(200);
    const log = () => Object.values((db[CFG.cloud] || {}).attempts || {}).sort((a, b) => a.t - b.t || (a.id < b.id ? -1 : 1));
    let l = log(), id0 = await qs.nth(0).getAttribute('id'), f = l.find(x => x.q === id0);
    if (l.length !== n + 1 || !f || f.c !== w0 || f.key !== k0 || f.ok !== 0 || f.n !== 1 || f.k !== 'check' || f.topic !== CFG.attempts.topic || !f.sec || !f.t || l.filter(x => x.c === '').length !== 1 || l.filter(x => x.k === 'twin' && x.ok === 1).length !== 1) bad('attempts', l);
    await tu.locator('[data-reevalt]').click(); await tu.locator('[data-reevalt]').click(); await wait(150); for (let k = 0; k < n; k++) await right(k);
    await tu.locator('[data-evalt]').click(); await wait(250); l = log();
    const mine = l.filter(x => x.q === id0);
    if (l.length !== 2 * n + 1 || mine.length !== 2 || mine[0].ok !== 0 || mine[0].n !== 1 || mine[1].ok !== 1 || mine[1].n !== 2) bad('a retry must add an entry', mine);
    report[tag + ' attempts'] = l.length + ' entries, first of ' + id0 + ' ' + JSON.stringify(mine[0]); }
  const B = await device('B'); await wait(500);
  { const m = await B.evaluate(() => Object.keys(JSON.parse(localStorage.getItem((window.__K + '_att')) || '{}')).length); if (m !== Object.keys(db[CFG.cloud].attempts).length) bad('the second device did not get the attempt log', m); }
  // 30, 31: formulas in notes, the live preview, the line under the text, the hidden place
  { const tu = await open(A, sec(CFG.term.s), CFG.term.t); await wait(600);
    const tt = tu.locator('b.term.tt', {hasText: new RegExp('^' + CFG.term.word + '$')}).first(); await tt.scrollIntoViewIfNeeded(); await tt.click();
    if (dev.isMobile) await A.click('#notesbtn'); else await A.click('#laysw [data-lay="left"]'); await wait(300);
    const id = '#note-list [data-nid="' + TERMID + '"]';
    await A.waitForSelector(id + ' .ndef .ntex svg', {timeout: 45000});   // the formula script comes over the network once
    const draw = await A.locator(id).evaluate(e => { const r = x => x.getBoundingClientRect(), n = r(e.querySelector('.nx')), m = r(e.querySelector('.nmeta')), b = r(e), kids = [...e.querySelectorAll('.nmeta > *')].filter(x => x.offsetWidth).map(r);
      return {svg: e.querySelectorAll('.ndef svg').length, raw: e.querySelector('.ndef').textContent.includes('$'), full: n.width / b.width, under: m.top >= n.bottom - 1, line: Math.max(...kids.map(k => k.top + k.height / 2)) - Math.min(...kids.map(k => k.top + k.height / 2)),
        reset: !!e.querySelector('[data-nreset]'), del: !!e.querySelector('.nmeta [data-ndel]'), time: e.querySelector('time').textContent, zero: [...e.querySelectorAll('.ndef svg')].some(s => r(s).width < 4)}; });
    report[tag + ' note'] = draw;
    if (draw.svg !== CFG.term.formulas || draw.raw || draw.zero || draw.full < .9 || !draw.under || draw.line > 4 || draw.reset || !draw.del || !/\d\d:\d\d/.test(draw.time)) bad('term note', draw);
    await A.locator(id + ' .ndef').dblclick(); await wait(150);
    const ta = A.locator(id + ' textarea'); if (!(await ta.inputValue()).includes(CFG.term.tex)) bad('the editor does not hold the TeX', await ta.inputValue());
    await ta.fill('Slope $f(1-f)$ and $\\frac{1}{2'); await wait(300);
    let pv = await A.locator(id + ' .nprev').evaluate(e => ({svg: e.querySelectorAll('svg').length, text: e.textContent}));
    if (pv.svg !== 1 || !pv.text.includes('$\\frac{1}{2')) bad('unfinished formula in the preview', pv);
    await ta.fill('Slope $f(1-f)$ and $\\frac{1}{2$'); await wait(300); pv = await A.locator(id + ' .nprev').evaluate(e => ({svg: e.querySelectorAll('svg').length, text: e.textContent}));
    if (pv.svg !== 1 || !pv.text.includes('$\\frac{1}{2$')) bad('a broken formula in the preview', pv);
    await ta.fill('Slope $f(1-f)$ and $\\frac{1}{2}$'); await wait(300); pv = await A.locator(id + ' .nprev').evaluate(e => ({svg: e.querySelectorAll('svg').length, text: e.textContent}));
    if (pv.svg !== 2 || pv.text.includes('$')) bad('preview', pv);
    await A.locator(id).screenshot({path: path.join(OUT, `${tag}-30-note-preview.png`)});
    await A.keyboard.press('Enter'); await wait(250);
    const ed = await A.locator(id).evaluate(e => ({svg: e.querySelectorAll('.ndef svg').length, reset: (e.querySelector('[data-nreset]') || {}).textContent, w: (e.querySelector('[data-nreset]') || {}).offsetWidth}));
    if (ed.svg !== 2 || ed.reset !== '↺' || ed.w > 40) bad('edited definition', ed);
    await A.fill('#note-in', 'Why is $\\sigma\'(0)=\\frac14$ the largest?'); await wait(300);
    if ((await A.locator('#note-in + .nprev svg').count()) !== 1) bad('no preview under a new note', '');
    const free = await A.locator('#note-list .nitem:not([data-nid^="term"])').first().evaluate(e => ({svg: e.querySelectorAll('.nx svg').length, place: !!(e.querySelector('.npos') || {}).offsetParent}));
    if (free.svg !== 1 || !free.place) bad('own note', free);
    await A.locator('#notesbox').screenshot({path: path.join(OUT, `${tag}-31-notes.png`)});
    await A.click('#note-place'); await wait(100);
    const hid = await A.evaluate(() => [...document.querySelectorAll('#note-list .npos')].filter(x => x.offsetParent).length); if (hid) bad('the place is still shown', hid);
    await A.locator(id + ' [data-nreset]').click(); await wait(200); if (!CFG.term.def.test(await A.locator(id + ' .ndef').textContent()) || await A.locator(id + ' [data-nreset]').count()) bad('reset icon', '');
    await A.reload(); await A.waitForSelector('.mod'); await wait(400);
    if (dev.isMobile) await A.click('#notesbtn'); await A.waitForSelector(id);
    const again = await A.evaluate(() => ({shown: [...document.querySelectorAll('#note-list .npos')].filter(x => x.offsetParent).length, saved: Object.values(JSON.parse(localStorage.getItem((window.__K + '_notes')))).every(n => n.sid && n.topic && n.pos)}));
    if (again.shown || !again.saved) bad('the hidden place after a reload', again);
    if (dev.isMobile) await A.click('#notesbtn'); else await A.click('#laysw [data-lay="centre"]'); }
  if (CFG.code) {
  // 32: the coloured editor
  { const tu = await open(A, sec(CFG.code.s), CFG.code.t), ex = tu.locator('.ex[data-py]'); await ex.scrollIntoViewIfNeeded(); await ex.locator('[data-pyedit]').click(); await wait(150);
    const same = await ex.evaluate(e => { const t = e.querySelector('textarea'), p = e.querySelector('.edhl'), a = getComputedStyle(t), b = getComputedStyle(p), c = getComputedStyle(p.querySelector('code')), ks = ['fontSize', 'fontFamily', 'lineHeight', 'letterSpacing', 'tabSize', 'fontWeight'];
      const col = s => getComputedStyle(p.querySelector(s)).color; const src = document.createElement('div');
      return {diff: ks.filter(k => a[k] !== b[k] || a[k] !== c[k]), pad: a.paddingLeft === b.paddingLeft && a.paddingTop === b.paddingTop, clear: /, 0\)|transparent/.test(a.webkitTextFillColor || a.color), text: p.textContent === t.value + '\n',
        cols: new Set(['.k', '.s1', '.mi', '.c1', '.nb'].filter(q => p.querySelector(q)).map(col)).size, kinds: ['.k', '.s1', '.mi', '.c1', '.nb'].filter(q => p.querySelector(q)).length, off: [t.getBoundingClientRect().left - p.getBoundingClientRect().left, t.getBoundingClientRect().top - p.getBoundingClientRect().top], old: [...e.querySelectorAll(':scope > pre')].some(x => x.offsetParent), fs: parseFloat(a.fontSize)}; });
    report[tag + ' editor'] = same;
    if (same.diff.length || !same.pad || !same.clear || !same.text || same.cols < Math.min(4, same.kinds) || same.kinds < (CFG.code.kinds || 2) || same.off.some(v => Math.abs(v) > .5) || same.old || (dev.isMobile && same.fs < 16)) bad('editor', same);
    await ex.locator('textarea').press('Control+End'); await A.keyboard.type(CFG.code.type + '\n'); await wait(100);
    const typed = await ex.evaluate(e => { const c = e.querySelector('.edhl code'), t = e.querySelector('textarea'); return {ok: c.textContent === t.value + '\n', com: [...c.querySelectorAll('.c1')].pop().textContent, inj: !!c.querySelector('b'), src: e.querySelector('script.src').textContent === t.value}; });
    if (!typed.ok || typed.com !== CFG.code.type.trim() || typed.inj || !typed.src) bad('typing in the editor', typed);
    await ex.locator('textarea').evaluate(t => { t.style.width = '140px'; t.scrollLeft = 90; }); await wait(100);
    if (await ex.getAttribute('data-db')) await ex.locator('textarea').evaluate(t => { t.style.whiteSpace = 'pre'; t.scrollLeft = 90; }); await wait(60);
    const tr = await ex.locator('.edhl code').evaluate(c => c.style.transform); if (!/translate\(-90px/.test(tr)) bad('the colours do not scroll with the text', tr);
    await ex.locator('textarea').evaluate(t => { t.style.width = ''; t.style.whiteSpace = ''; t.scrollLeft = 0; });
    await ex.screenshot({path: path.join(OUT, `${tag}-32-editor.png`)}); await ex.locator('[data-pyreset]').click();
    if (await ex.locator('.edwrap').count()) bad('reset leaves the editor open', ''); }
  }
  // 33: one timer for all devices
  { const sync = async p => { await p.evaluate(() => { window.dispatchEvent(new Event('focus')); }); await wait(350); };
    const st = p => p.evaluate(() => ({run: +localStorage.getItem('gate_timer_run') || 0, on: document.querySelector('#timerbtn').classList.contains('run'), day: (document.querySelector('#gt-day') || {}).textContent, n: Object.keys(JSON.parse(localStorage.getItem('gate_sessions_local') || '{}')).length}));
    await wait(1600); await A.click('#timerbtn'); await A.click('#gt-go'); await wait(300);
    const run = db.gate_timer_run; if (!run || !run.s || run.day !== CFG.label || !run.u) bad('start is not shared', run || 'nothing');
    await B.click('#timerbtn'); await wait(500); let b = await st(B); if (b.run !== run.s || !b.on) bad('the second device does not show the running timer', b);
    // the same run, started 25 minutes ago (after local midnight or not, the total follows the clock)
    const s25 = Date.now() - 25 * 60000; db.gate_timer_run = {s: s25, day: CFG.label, u: Date.now() + 1}; await wait(1600); await sync(A); await sync(B);
    await wait(1100); const a1 = await st(A), b1 = await st(B); if (a1.run !== s25 || b1.run !== s25 || a1.day !== b1.day) bad('running totals differ', [a1, b1]);
    await B.click('#gt-go'); await wait(400); await wait(1500); await sync(A);
    const a2 = await st(A), b2 = await st(B), ss = Object.values(db.gate_sessions || {}).filter(x => x.s === s25);
    if (a2.run || a2.on || b2.run || ss.length !== 1 || a2.day !== b2.day || a2.n !== b2.n || db.gate_timer_run.s !== 0) bad('stop on the second device', [a2, b2, db.gate_timer_run, db.gate_sessions]);
    report[tag + ' timer'] = [a2.day, b2.day, Object.keys(db.gate_sessions).length + ' sessions in the cloud'];
    // a session that another day page saved counts as well; the 30-second check alone brings it (device C, its own clock)
    const C = await device('C', true); await C.clock.runFor(2000); await wait(300);
    db.gate_timer_run = {s: Date.now() - 6e4, day: CFG.otherDay, u: Date.now() + 5}; await C.clock.runFor(31000); await wait(400);
    const c1 = await st(C); if (c1.run !== db.gate_timer_run.s) bad('the 30-second check', c1); await C.context().close();
    // an older day page on device A stops the run: it only removes the start time
    await wait(1600); await sync(A); if ((await st(A)).run !== db.gate_timer_run.s) bad('device A did not take the new run', await st(A));      // the page looks at most every 1.5 s
    await wait(1600); await A.evaluate(() => localStorage.removeItem('gate_timer_run')); await sync(A); if (db.gate_timer_run.s !== 0) bad('a stop on an older day page is not shared', db.gate_timer_run);
    await A.locator('#gtimer').screenshot({path: path.join(OUT, `${tag}-33-timer.png`)}); await A.click('#gt-x'); }
  // 34: Just look boxes
  { const lum = c => { let m = c.match(/[\d.]+/g).map(Number); if (/^color\(srgb/.test(c)) m = m.map(v => v * 255); const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(m[0]) + .7152 * f(m[1]) + .0722 * f(m[2]); };
    let total = 0, pics = 0;
    for (const sid of SECS) for (let t = 0; t < 3; t++) { await open(A, sid, t);
      const L = await A.evaluate(id => [...document.querySelectorAll(id + ' .note.look')].map(e => { const vis = [...e.querySelectorAll('.qa, .qb, .qc, .qd')].filter(x => (x.ownerSVGElement || x).getClientRects().length), by = {};
        vis.forEach(x => { const k = x.getAttribute('class').trim(), c = getComputedStyle(x); (by[k] = by[k] || new Set()).add(x.ownerSVGElement ? c.fill : c.color); });
        return {title: e.querySelector('.nh').textContent, by: Object.fromEntries(Object.entries(by).map(([k, v]) => [k, [...v]])), num: !!e.querySelector('.lookex p'), end: (e.querySelector('.lkend') || {}).textContent, pic: !!e.querySelector('.lkp img, .lkp canvas'), bg: [getComputedStyle(e).backgroundColor, getComputedStyle(e.querySelector('.lookex')).backgroundColor]}; }), `#${sid} .tunit[data-t="${t}"]`);
      for (const x of L) { total++; if (x.pic) pics++; const cols = Object.values(x.by).flat();
        if (Object.keys(x.by).length < 2 || Object.values(x.by).some(v => v.length !== 1) || new Set(cols).size !== cols.length || !x.num || !x.end) bad('look box', x);
        for (const c of cols) for (const g of x.bg) { const r = (Math.max(lum(c), lum(g)) + .05) / (Math.min(lum(c), lum(g)) + .05); if (r < 4.5) bad('weak colour ' + r.toFixed(2), c + ' on ' + g); } } }
    report[tag + ' look boxes'] = total + ', with a picture ' + pics; if (total !== CFG.look.boxes || pics < CFG.look.pictures) bad('look boxes', [total, pics]); }
  await A.context().close(); await B.context().close();
}

async function mechParts(browser, tag, dev, scheme) {
  const db = {}, bad = (what, x) => errors.push(`${tag} mech: ${what} ${typeof x === 'string' ? x : JSON.stringify(x)}`.slice(0, 500));
  const c = await browser.newContext({...dev, colorScheme: scheme}); c.setDefaultTimeout(7000);
  await c.addInitScript(k => { window.__K = k; }, CFG.store); await c.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await c.route(/firebaseio\.com/, r => { const q = r.request(), p = q.url().replace(/^https:\/\/[^/]+\//, '').replace(/\.json.*$/, '').split('/');
    if (/event-stream/.test(q.headers().accept || '')) return r.fulfill({status: 200, contentType: 'text/event-stream', body: ''});
    let o = db; for (const k of p.slice(0, -1)) o = (o[k] = o[k] || {}); const last = p[p.length - 1];
    if (q.method() === 'PUT') o[last] = JSON.parse(q.postData()); else if (q.method() === 'PATCH') o[last] = Object.assign(o[last] || {}, JSON.parse(q.postData()));
    return r.fulfill({status: 200, contentType: 'application/json', body: JSON.stringify(o[last] === undefined ? null : o[last])}); });
  const A = await c.newPage(), wait = ms => A.waitForTimeout(ms);
  A.on('pageerror', e => bad('pageerror', e.message)); A.on('console', m => { if (m.type() === 'error' && !/net::ERR_FAILED|ERR_BLOCKED|fonts\./.test(m.text())) bad('console', m.text()); });
  await A.goto(URL, {waitUntil: 'load'}); await A.waitForSelector('.mod');
  const open = async (sid, t) => { if (!(await A.locator('#' + sid).isVisible())) await A.click('#part-0 .mh');
    if (!(await A.locator('#' + sid).evaluate(e => e.classList.contains('open')))) { await A.click(`#${sid} .uh`); await wait(250); }
    const tu = A.locator(`#${sid} .tunit[data-t="${t}"]`); if (!(await tu.evaluate(e => e.classList.contains('open')))) { await tu.locator('.th').click(); await wait(250); } return tu; };
  const topIn = l => l.evaluate(e => Math.round(e.getBoundingClientRect().top)), scrollY = () => A.evaluate(() => Math.round(window.pageYOffset));
  // a number field that calculates
  { const tu = await open(sec(CFG.nat.s), 3), q = tu.locator('.wg.prac[data-nat]:not(.twin)').nth(CFG.nat.k), inp = q.locator('.nat input'), key = await q.getAttribute('data-nat');
    const cases = [['=2+3*4', '14'], ['=2^10', '1024'], ['=-2^2', '4'], ['=(1+2)/4', '0.75'], ['=50%*8', '4'], ['=1/0', '#DIV/0!'], ['=FOO(1)', '#NAME?'], ['=SUM(1,2,3)-AVERAGE(2,4)', '3'], ['=COMBIN(9,2)', '36'], ['=fact(5)', '120'],
      ['=SQRT(16)+LOG2(8)', '7'], ['=LOG(1000)', '3'], ['=LOG(8,2)', '3'], ['=ROUND(2.345,2)', '2.35'], ['=MOD(-7,3)', '2'], ['=MAX(3;9;4)', '9'], ['=2+', '…'], ['=SUM(1,', '…'], ['=2 3', '#VALUE!'], ['=PI()', '3.14159265'], ['=5−7', '−2'], ['=6×7÷2', '21'], ['=√(49)', '7'], ['=SQRT(-1)', '#NUM!'], ['=3)', '#VALUE!']];
    for (const [f, w] of cases) { await inp.fill(f); const g = (await q.locator('.fxres').textContent()).trim(); if (g !== w) bad('formula ' + f, [g, w]); }
    await inp.fill('12'); if (await q.locator('.fxres, .fxbar').count()) bad('a plain number shows the formula tools', '');
    await inp.fill(''); await q.locator('[data-fxgo]').click(); await A.keyboard.type('7'); await q.locator('[data-fxk="×"]').click(); await A.keyboard.type('com');
    if (!/^COMBIN$/.test(await q.locator('.fxbar .fxf').first().textContent())) bad('no function is offered while typing', await q.locator('.fxbar').textContent());
    await q.locator('[data-fxk="COMBIN("]').click(); if (!/COMBIN\(n, k\)/.test(await q.locator('.fxhelp').textContent())) bad('no help for the arguments', '');
    await A.keyboard.type('4,2)'); if ((await inp.inputValue()) !== '=7×COMBIN(4,2)' || (await q.locator('.fxres').textContent()).trim() !== '42') bad('keys and typing', [await inp.inputValue(), await q.locator('.fxres').textContent()]);
    await q.screenshot({path: path.join(OUT, `${tag}-42-formula.png`)});
    await inp.fill(`=(${key}+5)-5`); await q.locator('[data-conf="y"]').click();
    const o = tu.locator('.wg.prac:not(.twin)'); const n = await o.count();
    await tu.locator('[data-evalt]').click(); await tu.locator('[data-evalt]').click(); await wait(300);
    if (!/Correct/.test(await q.locator('.qmsg').textContent())) bad('a right formula is not graded right', await q.locator('.qmsg').textContent());
    const id = await q.getAttribute('id'), l = Object.values(db[CFG.cloud].attempts).filter(x => x.q === id);
    if (l.length !== 1 || l[0].ok !== 1 || +l[0].val !== +key || l[0].conf !== 'y' || !l[0].c.startsWith('=')) bad('the formula in the log', l);
    // graded: the dot cannot be changed; a problem that waits for its second try can
    if (await q.locator('.conf button:not([disabled])').count()) bad('a dot can be changed after the evaluation', '');
    if (n > 1 && await tu.locator('.wg.prac.waiting .conf button[disabled]').count()) bad('a waiting problem has fixed dots', '');
    // the worked solution: steps on lines of their own
    if ((await q.locator('.solrow').count()) < 3) bad('the solution has no steps', await q.locator('.solrow').count());
    await q.screenshot({path: path.join(OUT, `${tag}-49-solution.png`)}); }
  // no scrolling past an answer without a dot
  { const tu = await open(sec(CFG.attempts.s), CFG.attempts.t), q = tu.locator('.wg.check:not(.twin)').first(); await q.scrollIntoViewIfNeeded(); await q.locator('.opt').first().click(); await wait(100);
    const box = await q.boundingBox(); await A.mouse.move(box.x + 30, Math.min(box.y + 20, dev.viewport.height - 90));
    const wheel = async (dy, k) => { for (let i = 0; i < k; i++) { await A.mouse.wheel(0, dy); await wait(40); } await wait(250); };
    await wheel(300, 10); let t = await topIn(q); if (t < 20 || t > 330) bad('the page went past an answer without a dot', t);
    if (!/How sure/.test(await A.evaluate(() => document.body.textContent))) bad('no word about the dot', '');
    await wheel(-200, 3); if (await topIn(q) <= t) bad('scrolling back is blocked too', [t, await topIn(q)]);
    await wheel(300, 6); await A.screenshot({path: path.join(OUT, `${tag}-44-gate.png`)});
    await q.locator('[data-conf="r"]').click(); await wheel(300, 6); if (await topIn(q) > -300) bad('the page is still held after a dot', await topIn(q)); }
  // a twin: choosing keeps the page still, with news from the cloud as well
  { const tu = await open(sec(CFG.attempts.s), CFG.attempts.t), q = tu.locator('.wg.check:not(.twin)').first(), key = await q.getAttribute('data-key');
    await q.locator(`.opt[data-o="${key === 'a' ? 'b' : 'a'}"]`).click(); await tu.locator('[data-evalt]').click(); await tu.locator('[data-evalt]').click(); await wait(900);
    const tw = tu.locator('.wronglist .wg.twin').first(); await tw.evaluate(e => window.scrollTo(0, e.getBoundingClientRect().top + window.pageYOffset - 160)); await wait(400);
    await tw.locator('[data-twingo]').click(); await wait(100); const y0 = await scrollY(), t0 = await topIn(tw);
    for (const L of ['a', 'c', 'b']) { await tw.locator(`.opt[data-o="${L}"]`).click(); await wait(180); if (Math.abs(await topIn(tw) - t0) > 1 || Math.abs(await scrollY() - y0) > 1) bad('the page moved when a twin was answered', [L, t0, await topIn(tw), y0, await scrollY()]); }
    await wait(900); const u = db[CFG.cloud].universal; if (!u) bad('nothing saved in the cloud', '');
    else { db[CFG.cloud].universal = JSON.parse(JSON.stringify({...u, clientId: 'other', updatedAt: Date.now() + 1000, q: {...u.q, [sec(CFG.attempts.s) + '-0']: {c: 'x'}}}));
      await A.evaluate(() => { window.dispatchEvent(new Event('focus')); document.dispatchEvent(new Event('visibilitychange')); window.dispatchEvent(new Event('online')); }); await wait(900);
      if (Math.abs(await topIn(tw) - t0) > 2) bad('news from the cloud moved the page', [t0, await topIn(tw)]);
      report[tag + ' twin'] = {before: t0, after: await topIn(tw), sel: await tw.locator('.opt.sel').count()}; if (await tw.locator('.opt.sel').count() !== 1) bad('the choice on the twin was lost', ''); } }
  // the note under a box: maths and height
  { const tu = await open(CFG.part + '-' + CFG.notebox.s, CFG.notebox.t), look = tu.locator('.note.look').first(); await look.scrollIntoViewIfNeeded(); await look.locator('[data-unote]').click();
    const ta = look.locator('.unote textarea'), h0 = (await ta.boundingBox()).height; await ta.fill('Why is $\\frac{n(n-1)}{2}$ half?\n1\n2\n3\n4\n5\n6\n7'); await A.waitForSelector('.unote .nprev svg', {timeout: 45000});
    const g = await ta.evaluate(e => ({h: e.clientHeight, s: e.scrollHeight})); if (g.s > g.h + 1 || g.h < h0 + 60) bad('the note field scrolls inside', [h0, g]);
    await look.locator('.unote').screenshot({path: path.join(OUT, `${tag}-43-note.png`)});
    if (CFG.tiles) {
    // tiles: a drag changes n, the read-out follows
    const gr = tu.locator(`.note.look .igraph[data-g="${CFG.tiles.g}"]`); await gr.scrollIntoViewIfNeeded(); await wait(150); const b = await gr.locator('canvas').boundingBox();
    const px = x => b.x + 44 + (x - 2) / 8 * (b.width - 56); await A.mouse.move(px(5), b.y + b.height / 2); await A.mouse.down(); await A.mouse.move(px(8), b.y + b.height / 2, {steps: 4}); await A.mouse.up(); await wait(80);
    let rd = await gr.evaluate(e => e._st.read); if (!/^n = 8:.*= 28$/.test(rd)) bad('tiles', rd); await gr.locator('.ig-leg button').nth(1).click(); rd = await gr.evaluate(e => e._st.read);
    await gr.screenshot({path: path.join(OUT, `${tag}-50-tiles.png`)});
    } }
  if (CFG.code && CFG.code.run) {
  // SQL in the page
  { const tu = await open(sec(CFG.code.s), CFG.code.t), ex = tu.locator('.ex[data-db]'); await ex.scrollIntoViewIfNeeded(); await ex.locator('[data-run]').click(); await A.waitForSelector('.ex[data-db] .out.sqlout', {timeout: 30000});
    const cells = await ex.locator('.out td').allTextContents(); if (JSON.stringify(cells) !== JSON.stringify(CFG.code.run)) bad('SQL result', cells);
    await ex.locator('[data-pyedit]').click(); const v = await ex.locator('textarea').inputValue(); await ex.locator('textarea').fill(v.replace(CFG.code.from, CFG.code.to)); await ex.locator('[data-run]').click(); await wait(300);
    if (!/^0 rows/.test(await ex.locator('.out .sqln').textContent())) bad('SQL after an edit', await ex.locator('.out').textContent());
    await ex.locator('textarea').fill('SELEC 1'); await ex.locator('[data-run]').click(); await wait(200); if (!/syntax error/.test(await ex.locator('.out.err').textContent())) bad('SQL error text', '');
    await ex.locator('textarea').fill(CFG.code.run2); await ex.locator('[data-run]').click(); await wait(200);
    if ((await ex.locator('.out table').count()) !== 2) bad('two queries give two tables', ''); await ex.screenshot({path: path.join(OUT, `${tag}-41-sql.png`)}); await ex.locator('[data-pyreset]').click();
    // rule 52: cells, rows, columns and tables with the controls of the page; the tables stay after a reload; Reset brings the printed ones back
    const run = async () => { await ex.locator('[data-run]').click(); await A.waitForSelector('.ex[data-db] .out:not([hidden]) *', {timeout: 8000}); return ex.locator('.out td').allTextContents(); };
    const printed = await ex.evaluate(e => ({row: e.querySelector('.tblrow').innerHTML, db: e.dataset.db})), nr = JSON.parse(printed.db)[0].rows.length, nc = JSON.parse(printed.db)[0].cols.length;
    await ex.locator('[data-tbedit]').click(); if ((await ex.locator('[data-tb]').count()) !== nr * nc + nc + 1) bad('fields of the table', await ex.locator('[data-tb]').count());
    if (dev.isMobile && (await ex.locator('[data-tb]').first().evaluate(e => parseFloat(getComputedStyle(e).fontSize))) < 16) bad('a table field under 16px', '');
    await ex.locator('[data-tb="0,0,1"]').fill('Ice'); let got = await run(); if (got[2] !== '2' || got[1] !== 'Ice') bad('a changed cell', got);
    await ex.locator('[data-tbdo="R,0"]').click(); for (const [k, v] of [['0', '8'], ['1', 'Ice'], ['2', '9']]) await ex.locator(`[data-tb="0,${nr},${k}"]`).fill(v);
    got = await run(); if (got.length !== (nr + 1) * 3 || got[2] !== '2' && got[2] !== '3') bad('a new row', got);
    await ex.locator('[data-tbdo="r,0,0"]').click(); got = await run(); if (got.length !== nr * 3 || got[0] !== '2') bad('a removed row', got);
    await ex.locator('[data-tbdo="C,0"]').click(); await ex.locator(`[data-tb="0,h,${nc}"]`).fill('my note'); await ex.locator(`[data-tb="0,h,${nc}"]`).press('Tab');
    if ((await ex.locator(`[data-tb="0,h,${nc}"]`).inputValue()) !== 'my_note') bad('a column name is made safe', await ex.locator(`[data-tb="0,h,${nc}"]`).inputValue());
    await ex.locator(`[data-tb="0,0,${nc}"]`).fill('<b>x</b>'); await ex.locator('[data-tbdo="T"]').click(); await ex.locator('[data-tb="1,n"]').fill('Extra'); await ex.locator('[data-tb="1,0,1"]').fill('2.5');
    await ex.locator('[data-tbdo="R,1"]').click(); await ex.locator('[data-tb="1,1,0"]').fill('5');
    await ex.locator('.tblrow').screenshot({path: path.join(OUT, `${tag}-45-tables.png`)});
    await ex.locator('[data-pyedit]').click(); await ex.locator('textarea').fill('SELECT COUNT(my_note), (SELECT SUM(value) FROM Extra), (SELECT COUNT(*) FROM Extra) FROM Song'); got = await run(); if (JSON.stringify(got) !== '["1","2.5","2"]') bad('a new column and a new table', got);
    await ex.locator('[data-tbdo^="c,0,"]').first().click(); if (JSON.parse(await ex.getAttribute('data-db'))[0].cols.length !== nc) bad('a removed column', await ex.getAttribute('data-db'));
    await ex.locator('[data-tbedit]').click(); if (await ex.locator('[data-tb]').count() || (await ex.locator('.tblrow table').count()) !== 2) bad('Done shows the tables', '');
    await A.reload(); await A.waitForSelector('.mod'); await wait(400); await open(sec(CFG.code.s), CFG.code.t); if ((await ex.locator('.tblrow table').count()) !== 2) bad('the tables after a reload', await ex.locator('.tblrow table').count());
    await ex.locator('[data-pyreset]').click(); const back = await ex.evaluate(e => ({row: e.querySelector('.tblrow').innerHTML, db: e.dataset.db, st: localStorage.getItem(window.__K + '_tabs'), hid: e.querySelector('[data-pyreset]').hidden}));
    if (back.row !== printed.row || back.db !== printed.db || back.st !== '{}' || !back.hid) bad('Reset brings the printed tables back', back);
    const w = await A.evaluate(() => document.documentElement.scrollWidth - window.innerWidth); if (w > 2) bad('the page scrolls sideways', w); }
  }
  await c.close();
}
