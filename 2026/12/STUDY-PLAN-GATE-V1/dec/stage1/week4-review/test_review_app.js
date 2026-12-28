// Test of the Week 4 Review app (app/index.html, or the live /review/gate/ page) in headless Chrome, at phone and
// desktop size, in light and dark. Nine independent parts for each of the four variants, seven browsers at a time:
//   d1 .. d4, rep  Week 4 Days 1 to 4, Week 3 repair + spaced: every topic is answered, evaluated and scored. In
//             phone-light and desktop-dark every question is answered wrong on purpose, so every wrong card and every twin
//             is drawn, audited and then answered with its key; the other variants answer one question of a topic wrong.
//             Also: no answer and no Run button before the evaluation, maths, sideways scrolling, topic segments.
//   paper     the practice paper: six sets, 18/18/18/18/18/10; one wrong, one blank; solutions; the attempt log
//   new       a device with progress from before the update (Day 1 done, set S1 graded): nothing is lost, twins stand in
//             its wrong cards, the log takes the old answers once; retry; forecast from the base point; terms, formulas and
//             live preview in notes; one timer on two devices; look boxes
//   mech      formulas in a number field, hint and second try, no scrolling past an answer without a dot, fixed dots, a twin that
//             stays in place, maths and height in the note under a box, SQL in the page, every graph redraws on a drag
//   tools     pins, side view, calculator, the forecast drawing, sessions, cue cards, close-ups
// Firebase is never reached: the host is mapped to 127.0.0.1 and every request is answered by an in-memory stand-in; the
// writes the page tries must all go to gate_week4_review, gate_sessions or gate_timer_run.
// Fails on any console error; writes screenshots.
// Run: NODE_PATH=~/.cache/review-html/node_modules node test_review_app.js [url] [outdir] [phone-light/d1|desktop-dark/new|...]
const {chromium} = require('playwright-core');
const path = require('path');
const fs = require('fs');
const URL = process.argv[2] || 'file://' + path.join(__dirname, 'app', 'index.html');
const OUT = process.argv[3] || path.join(__dirname, 'build', 'app-shots');
const ONLY = process.argv[4];
fs.mkdirSync(OUT, {recursive: true});
const SIZES = {phone: {viewport: {width: 390, height: 844}, deviceScaleFactor: 2, isMobile: true, hasTouch: true},
               desktop: {viewport: {width: 1366, height: 900}, deviceScaleFactor: 1}};
const PKEYS = [];      // practice keys straight from practice.md
for (const ln of fs.readFileSync(path.join(__dirname, 'practice.md'), 'utf8').split('\n')) {
  if (/^## S\d/.test(ln)) PKEYS.push([]);
  const m = ln.match(/^\s+Answer:\s*([A-D])\s*$/); if (m) PKEYS[PKEYS.length - 1].push(m[1]);
}
const PARTS = {d1: /^w4d1-/, d2: /^w4d2-/, d3: /^w4d3-/, d4: /^w4d4-/, rep: /^(w3-repair|spaced)-/};
const TOPICS = 86, DAY1 = 16, TWINS = 207, LOOKS = 23;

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
const T0 = Date.now();
// a live page: downloaded once, and every part but "tools" gets these bytes at the live address (seven downloads of 4 MB
// at the same time run into the time limit on a slow line); "tools" loads the page from the network, with its worker
const LIVE = /^https?:/.test(URL), COPY = path.join(OUT, 'live-page.html');
if (LIVE && (!ONLY || !fs.existsSync(COPY))) require('child_process').execFileSync('curl', ['-sf', '--compressed', URL, '-o', COPY]);
if (!ONLY) {
  const {spawn} = require('child_process');
  const only = process.env.GROUP || '', jobs = ['d2', 'd3', 'd1', 'd4', 'new', 'mech', 'rep', 'paper', 'tools'].flatMap(p => ['phone-light', 'desktop-dark', 'phone-dark', 'desktop-light'].map(v => v + '/' + p)).filter(j => j.includes(only)), all = jobs.length, res = [];
  const next = () => { const v = jobs.shift(); if (!v) return Promise.resolve();
    return new Promise(done => { const p = spawn(process.execPath, [__filename, URL, OUT, v]); let o = '';
      p.stdout.on('data', d => o += d); p.stderr.on('data', d => o += d);
      p.on('close', c => { res.push(c); console.log(`${v}: ${c ? 'FAILED\n' + o : 'ok ' + (o.match(/\d+ s$/m) || [''])[0]}`); done(); }); }).then(next); };
  Promise.all(Array.from({length: +process.env.WORKERS || 7}, next)).then(() => { console.log(`${res.filter(c => c === 0).length} of ${res.length} parts ok`);
    process.exit(all > 0 && res.length === all && res.every(c => c === 0) ? 0 : 1); });
} else (async () => {
  const [tag, PART] = ONLY.split('/'), [size, scheme] = tag.split('-'), dev = SIZES[size], phone = size === 'phone';
  const bad = (what, x) => errors.push(`${tag}/${PART}: ${what} ${x === undefined ? '' : typeof x === 'string' ? x : JSON.stringify(x)}`.slice(0, 600));
  const browser = await chromium.launch({executablePath: process.env.CHROME || ['/usr/bin/google-chrome-stable', '/opt/pw-browsers/chromium'].find(f => fs.existsSync(f)), args: ['--no-sandbox', '--host-resolver-rules=MAP *.firebaseio.com 127.0.0.1',
    // behind a proxy the proxy looks the host up: send it past the proxy, so that the line above holds for it too
    ...(process.env.HTTPS_PROXY ? ['--proxy-server=' + process.env.HTTPS_PROXY, '--proxy-bypass-list=*.firebaseio.com'] : [])]});
  const db = {}, writes = [];
  const route = r => { const q = r.request(), p = decodeURIComponent(new (globalThis.URL)(q.url()).pathname).replace(/\.json$/, '').split('/').filter(Boolean);
    if (/event-stream/.test(q.headers().accept || '')) return r.fulfill({status: 200, contentType: 'text/event-stream', body: ''});
    let o = db; for (const k of p.slice(0, -1)) o = (o[k] = o[k] || {});
    const last = p[p.length - 1]; if (q.method() !== 'GET') writes.push(q.method() + ' ' + p.join('/'));
    if (q.method() === 'PUT') o[last] = JSON.parse(q.postData()); else if (q.method() === 'PATCH') o[last] = Object.assign(o[last] || {}, JSON.parse(q.postData()));
    return r.fulfill({status: 200, contentType: 'application/json', body: JSON.stringify(o[last] === undefined ? null : o[last])}); };
  const device = async name => { const own = LIVE && PART !== 'tools', c = await browser.newContext({...dev, colorScheme: scheme, serviceWorkers: own ? 'block' : 'allow'}); c.setDefaultTimeout(8000); c.setDefaultNavigationTimeout(60000);
    if (own) await c.route(u => u.href.split('#')[0] === URL, r => r.fulfill({status: 200, contentType: 'text/html; charset=utf-8', body: fs.readFileSync(COPY)}));
    await c.route(/firebaseio\.com/, route); await c.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    const p = await c.newPage(); p.on('pageerror', e => bad(name + ' pageerror', e.message));
    p.on('console', m => { if (m.type() === 'error' && !/net::ERR_FAILED|ERR_BLOCKED|fonts\./.test(m.text())) bad(name + ' console', m.text()); });
    await p.goto(URL, {waitUntil: 'load'}); await p.waitForSelector('.mod'); return p; };
  const openS = async (p, sid) => { const mod = p.locator(`.mod:has(#${sid})`);
    if (!(await mod.evaluate(e => e.classList.contains('open')))) { await mod.locator('.mh').click(); await p.waitForTimeout(150); }
    if (!(await p.locator('#' + sid).evaluate(e => e.classList.contains('open')))) { await p.click(`#${sid} .uh`); await p.waitForTimeout(200); } };
  const openT = async (p, sid, t) => { await openS(p, sid); const tu = p.locator(`#${sid} .tunit[data-t="${t}"]`);
    if (!(await tu.evaluate(e => e.classList.contains('open')))) { await tu.locator('.th').click(); await p.waitForTimeout(120); } return tu; };
  const answer = async (q, wrong) => { const nat = await q.getAttribute('data-nat');
    if (nat !== null) { await q.locator('.nat input').fill(wrong ? nat.split(',').map(x => +x + 7).join(',') : nat); return; }
    const key = await q.getAttribute('data-key'), all = key === key.toUpperCase() ? 'ABCD' : 'abcd';
    for (const L of wrong ? [[...all].find(x => !key.includes(x))] : key) await q.locator(`.opt[data-o="${L}"]`).click(); };
  const audit = async (p, sel, what) => { const m = await p.evaluate(MATH_AUDIT, sel); if (m.texerr || m.raw.length || m.zero || m.lowContrast.length) bad(what + ': maths', m);
    const wide = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); if (wide > 2) bad(what + ': page scrolls sideways by', wide); };
  const A = await device('A'), wait = ms => A.waitForTimeout(ms), shot = n => A.screenshot({path: path.join(OUT, `${tag}-${n}.png`)});

  if (PARTS[PART]) {
    const init = await A.evaluate(() => { const secs = Object.values(JSON.parse(document.querySelector('#bookdata').textContent).secs).join(' ');
      return {mods: document.querySelectorAll('.mod').length, secs: [...document.querySelectorAll('.unit')].map(u => u.id), segs: document.querySelectorAll('#tsegs i').length, h1: document.querySelector('h1').textContent,
        paper: !!document.querySelector('#nav button[data-view="practice"]').offsetParent, twins: (secs.match(/class="twinhome"/g) || []).length,
        rounded: [...document.querySelectorAll('.unit .uh, .btn, #top, .mh')].filter(e => parseFloat(getComputedStyle(e).borderTopLeftRadius) > 0).length, body: parseFloat(getComputedStyle(document.body).fontSize),
        see: (secs.match(/note see.*?(?=<div class="(?:note|wg|tunit))/gs) || []).filter(x => (x.match(/class="seep"/g) || []).length < 2).length, marks: /&lt;(?:-|==|#)&gt;/.test(secs), src: (secs.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ').match(/Bishop|Silberschatz|Korth|Thomas|Strang|Cormen|Goodrich|Boyd|\bRoss\b|\bRice\b|textbook|§|Theorem \d/i) || [''])[0]}; });
    if (init.mods !== 6 || init.secs.length !== 26 || init.segs !== TOPICS || init.twins !== TWINS || !init.paper || !/Week 4/.test(init.h1) || init.rounded || init.src || init.see || init.marks || (phone && (init.body < 14 || init.body > 17))) bad('page', init);
    if (PART === 'd1') await shot('01-home');
    const ALL = tag === 'phone-light' || tag === 'desktop-dark';
    let nq = 0, nt = 0, topicsDone = 0;
    for (const sid of init.secs.filter(s => PARTS[PART].test(s))) {
      await openS(A, sid);
      const topics = await A.locator(`#${sid} .tunit`).count(); topicsDone += topics;
      for (let t = 0; t < topics; t++) {
        const tu = await openT(A, sid, t), qs = tu.locator('.wg.q:not(.twin)'), n = await qs.count(), gate = await tu.evaluate(e => !!e.querySelector('details[data-sol]'));
        const pre = await tu.evaluate(e => { const v = x => !!x.offsetParent; return {twins: [...e.querySelectorAll('.wg.twin')].filter(v).length, ans: [...e.querySelectorAll('.wg.q details.reveal, details[data-sol]')].filter(v).length, run: [...e.querySelectorAll('.wg.q .ex .minibtn')].filter(v).length,
          pair: [...e.querySelectorAll('.twinhome')].every(h => { const x = h.querySelector('.wg.twin'), o = document.getElementById(h.dataset.for); return x && o && x.id === o.id + 't' && !!x.dataset.nat === !!o.dataset.nat && !!x.querySelector('.opts.multi') === !!o.querySelector('.opts.multi') && x.querySelector('.wb').innerHTML !== o.querySelector('.wb').innerHTML; })}; });
        if (pre.twins || pre.ans || pre.run || !pre.pair) bad(`${sid} t${t} before evaluation`, pre);
        let wrong = 0; const wrongIds = [];
        for (let k = 0; k < n; k++) { const w = !gate && (ALL || k === 0); await answer(qs.nth(k), w); nq++; if (w) { wrong++; wrongIds.push(await qs.nth(k).getAttribute('id')); } }
        const ev = tu.locator('[data-evalt]');
        if (!(await ev.count())) { if (n) bad(`${sid} t${t}: no evaluate button`); const nx = tu.locator('[data-next]');
          if (await nx.count()) await nx.first().click(); else await A.locator(`#${sid} [data-tick="${sid}"]`).last().click(); await wait(150); continue; }
        await ev.click(); await wait(120); if (await tu.locator('.evwarn').count()) { bad(`${sid} t${t}: warning`, await tu.locator('.evwarn').textContent()); await ev.click(); await wait(100); }
        // practice: the first wrong try gives a hint, no answer and no card; the second wrong try opens everything
        if (await tu.locator('.wg.prac.waiting').count()) { const f = await tu.evaluate(e => { const v = x => !!(x && x.offsetParent), q = [...e.querySelectorAll('.wg.prac.waiting')]; return {n: q.length, hint: q.every(x => v(x.querySelector('.phint'))), sol: q.some(x => v(x.querySelector('details.reveal'))), cards: e.querySelectorAll('.wronglist .wrong').length}; });
          if (f.n !== wrong || !f.hint || f.sol || f.cards) bad(`${sid} t${t}: first try`, f);
          for (let g = 0; g < 40 && await tu.locator('.wg.prac.waiting [data-again]').count(); g++) { await tu.locator('.wg.prac.waiting [data-again]').first().click(); await wait(30); } await wait(120); }
        const total = n, score = await tu.locator('.evscore').textContent(); if (!score.startsWith(`${total - wrong} / ${total}`)) bad(`${sid} t${t}: score`, score);
        const cards = await tu.evaluate(e => [...e.querySelectorAll('.wronglist>.wrong')].map(w => ({sol: !!w.querySelector('.wsol'), opts: w.querySelectorAll('.wo').length, nat: !!w.querySelector('.wnat'), stem: w.querySelector('.wq').textContent.trim().length > 14 || !!w.querySelector('.wq svg'), twin: (w.querySelector(':scope>.wg.twin') || {}).id || '',
          ans: [...w.querySelectorAll('.wg.twin details.reveal')].filter(x => x.offsetParent).length, code: [...w.querySelectorAll('.wq .ex[data-db], .wq .ex[data-py]')].map(x => [...x.querySelectorAll('.minibtn')].filter(y => y.offsetParent).map(y => y.textContent).join())})));
        const has = await A.evaluate(ids => ids.map(i => !!document.getElementById(i + 't')), wrongIds);
        if (cards.length !== wrong || cards.some((c, i) => !c.sol || !c.stem || !(c.opts === 4 || c.nat) || c.ans || c.twin !== (has[i] ? wrongIds[i] + 't' : '') || c.code.some(x => x !== 'Edit,▶ Run'))) bad(`${sid} t${t}: wrong cards`, cards);
        const tw = tu.locator('.wronglist .wg.twin'), nw = await tw.count();
        for (let k = 0; k < nw; k++) { const x = tw.nth(k); nt++;
          if (k === 0) { await x.locator('[data-twingo]').click(); if (!/first/.test(await x.locator('.qmsg').textContent())) bad(`${sid} t${t}: an empty twin was graded`);
            await answer(x, true); await x.locator('[data-twingo]').click(); if (!/Not quite/.test(await x.locator('.qmsg').textContent())) bad(`${sid} t${t}: wrong twin`, await x.locator('.qmsg').textContent()); await x.locator('[data-twinre]').click(); }
          await answer(x, false); await x.locator('[data-twingo]').click();
          const r = await x.evaluate(e => ({m: e.querySelector('.qmsg').textContent, a: !!(e.querySelector('details.reveal') || {}).offsetParent, run: [...e.querySelectorAll('.ex .minibtn')].filter(y => y.offsetParent).length, code: e.querySelectorAll('.ex').length}));
          if (!/Correct/.test(r.m) || !r.a || (r.code && r.run !== 2)) bad(`${sid} t${t}: right twin`, r); }
        if (score !== await tu.locator('.evscore').textContent()) bad(`${sid} t${t}: a twin changed the score`);
        if (scheme === 'light' && wrong && ['w4d2-1/2', 'w4d3-2/3', 'w3-repair-1/2'].includes(sid + '/' + t)) await tu.locator('.wronglist>.wrong').first().screenshot({path: path.join(OUT, `${tag}-04-wrong-${sid}.png`)});
        if (gate && !(await tu.evaluate(e => !!e.querySelector('details[data-sol]').offsetParent))) bad(`${sid}: worked solution hidden after the evaluation`);
      }
      await audit(A, '#' + sid, sid);
      const cut = await A.evaluate(id => [...document.querySelectorAll(`#${id} img`)].filter(i => i.naturalWidth && i.clientWidth && getComputedStyle(i).objectFit === 'cover' && Math.abs(i.clientWidth / i.clientHeight - i.naturalWidth / i.naturalHeight) > .03).map(i => i.alt.slice(0, 40)), sid);
      if (cut.length) bad(`${sid}: pictures with cut sides`, cut);
      const on = await A.locator(`#${sid} .uh .segs i.on`).count(); if (on !== topics) bad(`${sid}: segments lit`, `${on} of ${topics}`);
    }
    const pct = (await A.textContent('#ringpct')).trim(), wantPct = Math.round(100 * topicsDone / TOPICS) + '%'; if (pct !== wantPct) bad('progress', `${pct}, expected ${wantPct}`);
    report.answered = nq; report.twins = nt;
    const small = await A.evaluate(() => [...document.querySelectorAll('input:not([type]), input[type=text], textarea')].filter(e => e.offsetParent && parseFloat(getComputedStyle(e).fontSize) < 16).length); if (phone && small) bad('text fields under 16px', small);
  }

  if (PART === 'paper') {
    await A.click('#nav [data-view="practice"]'); await A.waitForSelector('.prac-sec-card');
    if ((await A.locator('.prac-sec-card').count()) !== 6 || PKEYS.map(k => k.length).join() !== '18,18,18,18,18,10') bad('sets', PKEYS.map(k => k.length));
    let logged = 0;
    for (const si of tag === 'phone-light' ? [0, 1, 2, 3, 4, 5] : tag === 'desktop-dark' ? [1, 4] : [4]) { const keys = PKEYS[si]; let wrong = 0, blank = 0;
      await A.click(`[data-p-open="s${si + 1}"]`); await wait(150);
      for (let i = 0; i < keys.length; i++) {
        if (si === 4 && i === 2) blank++; else if (si === 4 && i === 0) { await A.click(`.prac-opt[data-p-opt="${keys[i] === 'A' ? 'B' : 'A'}"]`); wrong++; } else await A.click(`.prac-opt[data-p-opt="${keys[i]}"]`);
        if (si === 4 && i === 0) { const run = await A.evaluate(() => [...document.querySelectorAll('.prac-qstem .minibtn')].filter(e => e.offsetParent).length); if (run) bad('Run is shown before the answer', run); if (scheme === 'light') await shot('14-paper-code'); }
        if (i < keys.length - 1) await A.click(`[data-p-go="${i + 1}"]`); }
      await audit(A, '#prac-root', `s${si + 1}`);
      await A.click('[data-p-eval="1"]'); if (await A.locator('[data-p-eval="force"]').count()) await A.click('[data-p-eval="force"]'); await A.waitForSelector('.prac-scorebig');
      const sc = (await A.locator('.prac-scorebig b').textContent()).trim(), want = keys.length - wrong - blank; if (!new RegExp('^' + want + '\\s*/\\s*' + keys.length).test(sc)) bad(`s${si + 1}: score`, sc);
      const sol = await A.evaluate(() => [document.querySelectorAll('#prac-root details.reveal.sol').length, document.querySelectorAll('#prac-root details.reveal.sol[open]').length]); if (sol[0] !== keys.length || sol[1] !== wrong + blank) bad(`s${si + 1}: solutions`, sol);
      await audit(A, '#prac-root', `s${si + 1} review`); logged += keys.length; await wait(150);
      const l = Object.values((db.gate_week4_review || {}).attempts || {}); if (l.length !== logged || l.some(x => x.k !== 'paper' || !x.key || !x.t || x.n !== 1) || l.filter(x => !x.ok).length !== (si >= 4 && logged ? (l.some(x => x.q === 'paper-73') ? 2 : 0) : 0)) bad(`s${si + 1}: log`, [l.length, logged, l.filter(x => !x.ok)]);
      if (scheme === 'light') await A.locator('.prac-revcard').first().screenshot({path: path.join(OUT, `${tag}-15-paper-solution-s${si + 1}.png`)});
      await A.click('[data-p-back="1"]'); await wait(100); }
    report.logged = logged;
  }

  if (PART === 'new') {
    // progress as the page saved it before this version: Day 1 done with some wrong answers, set S1 graded, no log
    const old = await A.evaluate(() => { const B = JSON.parse(document.querySelector('#bookdata').textContent), s = {v: 2, q: {}, done: {}, lab: {}, star: {}, prac: {full: {}}}, t0 = Date.now() - 864e5, want = {n: 0, wrong: [], paper: 0};
      Object.keys(B.secs).filter(k => /^w4d1-/.test(k)).forEach((sid, i) => { const box = document.createElement('template'); box.innerHTML = B.secs[sid]; s.done[sid] = t0 + i;
        box.content.querySelectorAll('.tunit').forEach(tu => { s.q['ev-' + sid + '-t' + tu.dataset.t] = {c: 'ev', t: t0 + i}; });
        box.content.querySelectorAll('.wg.q:not(.twin)').forEach(w => { const key = w.dataset.nat || w.dataset.key; if (!key) return; const twin = box.content.querySelector(`[data-for="${w.id}"]`); let c = key; if (twin) { c = w.dataset.nat ? key.split(',').map(x => +x + 9).join(',') : [...(key === key.toUpperCase() ? 'ABCD' : 'abcd')].find(x => !key.includes(x)); want.wrong.push(w.id); }
          s.q[w.id] = {c, ok: twin ? 0 : 1}; want.n++; }); });
      const ps = B.practice[0], ans = {}; ps.qs.forEach((q, i) => { ans['q' + q.n] = i < 7 ? (q.key === 'A' ? 'B' : 'A') : q.key; });
      s.prac.full.s1 = {idx: 17, ans, submitted: true, score: 11, total: 18, correct: 11, wrong: 7, blank: 0, submittedAt: t0, updatedAt: t0, history: [{score: 11, total: 18, answered: 18, at: t0, ans}]}; s.updatedAt = t0; want.paper = 18; return {s, want}; });
    for (const k of Object.keys(db)) delete db[k]; db.gate_week4_review = {universal: old.s}; await A.context().close();
    const P = await device('P'); await P.waitForTimeout(4200);
    const L = () => Object.values(db.gate_week4_review.attempts || {});
    { const s = await P.evaluate(() => ({pct: document.querySelector('#ringpct').textContent, pc: document.querySelector('[data-pc="0"]').textContent})); if (s.pct !== Math.round(100 * DAY1 / TOPICS) + '%' || s.pc !== `${DAY1}/${DAY1} topics`) bad('old progress', s);
      const l = L(), sd = l.filter(x => /^seed-/.test(x.id)); if (sd.length !== old.want.n || l.length !== old.want.n + 18 || sd.filter(x => !x.ok).length !== old.want.wrong.length || l.filter(x => x.k === 'paper' && x.ok).length !== 11 || sd.some(x => !x.t || !x.topic || !x.key)) bad('the old answers in the log', [sd.length, l.length, old.want.n]);
      let tw = 0; for (const sid of ['w4d1-1', 'w4d1-2', 'w4d1-3', 'w4d1-4']) { await openS(P, sid); tw += await P.locator(`#${sid} .wronglist>.wrong>.wg.twin`).count(); await audit(P, '#' + sid, 'old ' + sid); } if (tw !== old.want.wrong.length) bad('twins for old wrong answers', [tw, old.want.wrong.length]);
      await P.click('#nav [data-view="practice"]'); await P.waitForSelector('.prac-sec-card'); if (!/11\s*\/\s*18/.test(await P.locator('.prac-sec-card').first().textContent())) bad('S1 score', await P.locator('.prac-sec-card').first().textContent());
      await P.click('#nav [data-view="settings"]'); await P.waitForTimeout(150); const line = await P.textContent('#prog-line'); if (!/^16 of 86 topics done\. The forecast starts after two more topics\.$/.test(line)) bad('forecast line at the start', line); await P.click('#nav [data-view="read"]'); }
    // a new topic, a retry, a twin: entries are added; the forecast starts at 16
    { const tu = await openT(P, 'w4d2-1', 2), qs = tu.locator('.wg.q:not(.twin)'), n0 = L().length, nq = await qs.count(), id0 = await qs.nth(0).getAttribute('id'); await answer(qs.nth(0), true); await tu.locator('[data-evalt]').click(); await tu.locator('[data-evalt]').click(); await P.waitForTimeout(250);
      const x = tu.locator('.wronglist .wg.twin').first(); await answer(x, false); await x.locator('[data-twingo]').click(); await P.waitForTimeout(150);
      let l = L(); if (l.length !== n0 + nq + 1 || l.filter(e => e.k === 'twin' && e.ok).length !== 1) bad('log after a topic', l.slice(n0));
      await tu.locator('[data-reevalt]').click(); await tu.locator('[data-reevalt]').click(); await P.waitForTimeout(150); for (let k = 0; k < nq; k++) await answer(qs.nth(k), false); await tu.locator('[data-evalt]').click(); await P.waitForTimeout(250);
      l = L().filter(e => e.q === id0).sort((a, b) => a.n - b.n); if (l.length !== 2 || l[0].ok || !l[1].ok || l[1].n !== 2) bad('a retry must add an entry', l);
      await P.evaluate(() => { const k = 'gate_w4rev_v1_prog', o = JSON.parse(localStorage.getItem(k)); if (!o.base || o.base.n !== 16) throw new Error('base ' + JSON.stringify(o.base)); let i = 0; Object.values(o).filter(p => p.id !== 'base').forEach(p => { p.d = 6e5; }); [18, 20].forEach(n => { o['x' + n] = {id: 'x' + n, t: Date.now() + ++i * 1000, n, of: 86, d: 6e5}; }); localStorage.setItem(k, JSON.stringify(o)); localStorage.setItem('gate_w4rev_v1_act', '0'); });
      await P.reload(); await P.waitForSelector('.mod'); await P.click('#nav [data-view="settings"]'); await P.waitForTimeout(600); const line = await P.textContent('#prog-line');
      // points (0,16) (10,17) (20,18) (30,20): slope .13, intercept 15.8 -> 86 topics at 540 min, 510 min left
      const g = line.match(/About (?:(\d+) h ?)?(?:(\d+) min)? of reading left\. 20 of 86 topics done, 4 of them in the last 30 min of reading/); if (!g || Math.abs((+g[1] || 0) * 60 + (+g[2] || 0) - 510) > 1) bad('forecast', line);
      await P.locator('#progcard').screenshot({path: path.join(OUT, `${tag}-26-forecast.png`)}); await P.click('#nav [data-view="read"]'); }
    const B = await device('B'); await B.waitForTimeout(700);
    { const m = await B.evaluate(() => Object.keys(JSON.parse(localStorage.getItem('gate_w4rev_v1_att') || '{}')).length); await B.waitForTimeout(3000); if (m !== L().length) bad('the second device and the log', [m, L().length]); }
    // terms, formulas and the live preview in notes
    { const tu = await openT(P, 'w4d1-4', 2); await P.waitForTimeout(600); const tt = tu.locator('b.term.tt', {hasText: /^Projection$/}).first(); await tt.scrollIntoViewIfNeeded(); await tt.click();
      if (phone) await P.click('#notesbtn'); else await P.click('#laysw [data-lay="left"]'); await P.waitForTimeout(300); const id = '#note-list [data-nid="term-projection"]'; await P.waitForSelector(id + ' .ndef .ntex svg', {timeout: 45000});
      const d = await P.locator(id).evaluate(e => ({svg: e.querySelectorAll('.ndef svg').length, raw: e.textContent.includes('$'), full: e.querySelector('.nx').getBoundingClientRect().width / e.getBoundingClientRect().width, reset: !!e.querySelector('[data-nreset]')})); if (d.svg !== 1 || d.raw || d.full < .9 || d.reset) bad('term note', d);
      await P.locator(id + ' .ndef').dblclick(); await P.waitForTimeout(120); const ta = P.locator(id + ' textarea'); await ta.fill('Rows of $r\\div s$ and $\\frac{1}{2'); await P.waitForTimeout(300);
      let v = await P.locator(id + ' .nprev').evaluate(e => [e.querySelectorAll('svg').length, e.textContent.includes('$\\frac{1}{2')]); if (v[0] !== 1 || !v[1]) bad('unfinished formula in the preview', v);
      await ta.fill('Rows of $r\\div s$ and $\\frac{1}{2}$'); await P.waitForTimeout(300); v = await P.locator(id + ' .nprev svg').count(); if (v !== 2) bad('preview', v); await P.keyboard.press('Enter'); await P.waitForTimeout(200);
      await P.locator(id + ' [data-nreset]').click(); await P.waitForTimeout(150); if (!/^A matrix with/.test(await P.locator(id + ' .ndef').textContent())) bad('reset of a definition');
      await P.fill('#note-in', 'Why is $P$ times $P$ again $P$?'); await P.waitForTimeout(1300); await P.locator('#notesbox').screenshot({path: path.join(OUT, `${tag}-31-notes.png`)});
      const nn = Object.values(db.gate_week4_review.notes || {}); if (nn.length !== 2 || nn.some(n => n.day !== 'W4R' || !n.sid || !n.pos)) bad('notes in the cloud', nn); if (phone) await P.click('#notesbtn'); else await P.click('#laysw [data-lay="centre"]'); }
    // one timer for all devices
    { const sync = async p => { await p.evaluate(() => { window.dispatchEvent(new Event('focus')); }); await p.waitForTimeout(400); }; const st = p => p.evaluate(() => ({run: +localStorage.getItem('gate_timer_run') || 0, on: document.querySelector('#timerbtn').classList.contains('run'), day: document.querySelector('#gt-day').textContent}));
      await P.waitForTimeout(1600); await P.click('#timerbtn'); await P.click('#gt-go'); await P.waitForTimeout(300); const run = db.gate_timer_run; if (!run || !run.s || run.day !== 'W4R') bad('start is not shared', run || 'nothing');
      await B.click('#timerbtn'); await B.waitForTimeout(1300); await sync(B); let b = await st(B); if (b.run !== run.s || !b.on) bad('the running timer on the second device', b);
      const s25 = Date.now() - 25 * 6e4; db.gate_timer_run = {s: s25, day: 'W4R', u: Date.now() + 1}; await P.waitForTimeout(1600); await sync(P); await sync(B); await P.waitForTimeout(1100); await B.click('#gt-go'); await P.waitForTimeout(1900); await sync(P);
      const a2 = await st(P), b2 = await st(B), ss = Object.values(db.gate_sessions || {}).filter(x => x.s === s25); if (a2.run || b2.run || ss.length !== 1 || a2.day !== b2.day || db.gate_timer_run.s) bad('stop on the second device', [a2, b2, db.gate_timer_run, ss]); report.timer = a2.day; await P.click('#gt-x'); }
    // Just look boxes
    { const lum = c => { let m = c.match(/[\d.]+/g).map(Number); if (/^color\(srgb/.test(c)) m = m.map(v => v * 255); const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(m[0]) + .7152 * f(m[1]) + .0722 * f(m[2]); }; let total = 0, pics = 0;
      for (const [sid, t] of await P.evaluate(() => Object.entries(JSON.parse(document.querySelector('#bookdata').textContent).secs).flatMap(([k, x]) => { const d = document.createElement('template'); d.innerHTML = x; return [...d.content.querySelectorAll('.tunit')].filter(u => u.querySelector('.note.look')).map(u => [k, u.dataset.t]); }))) { const tu = await openT(P, sid, t), boxes = tu.locator('.note.look');
        const X = await boxes.evaluateAll(es => es.map(e => { const by = {}; [...e.querySelectorAll('.qa, .qb, .qc, .qd')].filter(x => (x.ownerSVGElement || x).getClientRects().length).forEach(x => { const k = x.getAttribute('class').trim(), c = getComputedStyle(x); (by[k] = by[k] || new Set()).add(x.ownerSVGElement ? c.fill : c.color); });
          return {title: e.querySelector('.nh').textContent, by: Object.fromEntries(Object.entries(by).map(([k, v]) => [k, [...v]])), num: !!e.querySelector('.lookex p'), end: (e.querySelector('.lkend') || {}).textContent, pic: !!e.querySelector('.lkp img, .fig img, .igraph'), bg: [getComputedStyle(e).backgroundColor, getComputedStyle(e.querySelector('.lookex')).backgroundColor]}; }));
        for (const x of X) { total++; pics += x.pic; const cols = Object.values(x.by).flat(); if (Object.keys(x.by).length < 2 || Object.values(x.by).some(v => v.length !== 1) || new Set(cols).size !== cols.length || !x.num || !x.end) bad('look box', x);
          for (const c of cols) for (const g of x.bg) { const r = (Math.max(lum(c), lum(g)) + .05) / (Math.min(lum(c), lum(g)) + .05); if (r < 4.5) bad('weak colour ' + r.toFixed(2), c + ' on ' + g); } }
        for (let k = 0; k < X.length; k++) await boxes.nth(k).screenshot({path: path.join(OUT, `${tag}-34-look-${sid}-${t}-${k}.png`)}); }
      if (total !== LOOKS || pics !== LOOKS) bad('look boxes', [total, pics]); }
  }

  if (PART === 'mech') {
    const topIn = l => l.evaluate(e => Math.round(e.getBoundingClientRect().top)), scrollY = () => A.evaluate(() => Math.round(window.pageYOffset)), log = () => Object.values((db.gate_week4_review || {}).attempts || {});
    // a number field that calculates; a hint after the first wrong try; dots that stay fixed after the evaluation
    { const tu = await openT(A, 'w4d1-4', 3), all = tu.locator('.wg.prac:not(.twin)'), q = tu.locator('.wg.prac[data-nat]:not([data-list]):not(.twin)').first(), inp = q.locator('.nat input'), key = await q.getAttribute('data-nat'), n = await all.count();
      for (const [f, w] of [['=2+3*4', '14'], ['=2^10', '1024'], ['=1/0', '#DIV/0!'], ['=COMBIN(9,2)', '36'], ['=LOG(8,2)', '3'], ['=2+', '…'], ['=√(49)', '7'], ['=3)', '#VALUE!']]) { await inp.fill(f); const g = (await q.locator('.fxres').textContent()).trim(); if (g !== w) bad('formula ' + f, [g, w]); }
      const id = await q.getAttribute('id'); for (let k = 0; k < n; k++) if (await all.nth(k).getAttribute('id') !== id) { await answer(all.nth(k), k === n - 1); await all.nth(k).locator('[data-conf="y"]').click(); }
      await inp.fill(`=(${key}+5)-5`); await q.locator('[data-conf="g"]').click(); await tu.locator('[data-evalt]').click(); await wait(300);
      if (!/Correct/.test(await q.locator('.qmsg').textContent())) bad('a right formula is not graded right', await q.locator('.qmsg').textContent());
      const l = log().filter(x => x.q === id); if (l.length !== 1 || l[0].ok !== 1 || l[0].conf !== 'g' || !l[0].c.startsWith('=')) bad('the formula in the log', l);
      if (await q.locator('.conf button:not([disabled])').count()) bad('a dot can be changed after the evaluation');
      const w = tu.locator('.wg.prac.waiting'); if (await w.count() !== 1 || !(await w.locator('.phint').isVisible()) || await w.locator('.conf button[disabled]').count()) bad('the problem that waits for its second try', await w.count());
      else { if (scheme === 'light') await w.screenshot({path: path.join(OUT, `${tag}-41-hint.png`)}); const wid = await w.getAttribute('id'), x = A.locator('#' + wid), nat = await x.getAttribute('data-nat'), k = await x.getAttribute('data-key');
        if (nat !== null) await answer(x, false); else { for (const o of await x.locator('.opt.sel').all()) if (!k.includes(await o.getAttribute('data-o'))) await o.click(); for (const L of k) if (!(await x.locator(`.opt[data-o="${L}"].sel`).count())) await x.locator(`.opt[data-o="${L}"]`).click(); }
        await x.locator('[data-again]').click(); await wait(250); if (await tu.locator('.wg.prac.waiting').count() || !/Correct/.test(await x.locator('.qmsg').textContent())) bad('a right second try', await x.locator('.qmsg').textContent()); } }
    // no scrolling past an answer without a dot
    { const tu = await openT(A, 'w4d2-1', 2), q = tu.locator('.wg.check:not(.twin)').first(); await q.scrollIntoViewIfNeeded(); const key = await q.getAttribute('data-key'); await q.locator(`.opt[data-o="${key === 'a' ? 'b' : 'a'}"]`).click(); await wait(100);
      const box = await q.boundingBox(); await A.mouse.move(box.x + 30, Math.min(box.y + 20, dev.viewport.height - 90)); const wheel = async (dy, k) => { for (let i = 0; i < k; i++) { await A.mouse.wheel(0, dy); await wait(40); } await wait(250); };
      await wheel(300, 10); const t = await topIn(q); if (t < 20 || t > 330) bad('the page went past an answer without a dot', String(t)); await wheel(-200, 3); if (await topIn(q) <= t) bad('scrolling back is blocked too');
      await q.locator('[data-conf="r"]').click(); await wheel(300, 6); if (await topIn(q) > -300) bad('the page is still held after a dot', String(await topIn(q)));
      // a twin: choosing keeps the page still, with news from the cloud as well
      await tu.locator('[data-evalt]').click(); await wait(80); if (await tu.locator('.evwarn').count()) await tu.locator('[data-evalt]').click(); await wait(900); const tw = tu.locator('.wronglist .wg.twin').first(); await tw.evaluate(e => window.scrollTo(0, e.getBoundingClientRect().top + window.pageYOffset - 160)); await wait(400);
      const y0 = await scrollY(), t0 = await topIn(tw); for (const L of ['a', 'c', 'b']) { await tw.locator(`.opt[data-o="${L}"]`).click(); await wait(180); if (Math.abs(await topIn(tw) - t0) > 1 || Math.abs(await scrollY() - y0) > 1) bad('the page moved when a twin was answered', [L, t0, await topIn(tw)]); }
      await wait(900); const u = (db.gate_week4_review || {}).universal; if (!u) bad('nothing saved in the cloud'); else { db.gate_week4_review.universal = JSON.parse(JSON.stringify({...u, clientId: 'other', updatedAt: Date.now() + 1000, q: {...u.q, 'w4d4-1-0': {c: '9'}}}));
        await A.evaluate(() => { window.dispatchEvent(new Event('focus')); document.dispatchEvent(new Event('visibilitychange')); window.dispatchEvent(new Event('online')); }); await wait(900); if (Math.abs(await topIn(tw) - t0) > 2) bad('news from the cloud moved the page', [t0, await topIn(tw)]); if (await tw.locator('.opt.sel').count() !== 1) bad('the choice on the twin was lost'); } }
    // the note under a box: maths and height
    { const tu = await openT(A, 'w4d1-1', 0), look = tu.locator('.note.look').first(); await look.scrollIntoViewIfNeeded(); await look.locator('[data-unote]').click(); const ta = look.locator('.unote textarea'), h0 = (await ta.boundingBox()).height; await ta.fill('Why is $\\frac{n(n-1)}{2}$ half?\n1\n2\n3\n4\n5\n6\n7'); await A.waitForSelector('.unote .nprev svg', {timeout: 45000});
      const g = await ta.evaluate(e => ({h: e.clientHeight, s: e.scrollHeight})); if (g.s > g.h + 1 || g.h < h0 + 60) bad('the note field scrolls inside', [h0, g]); if (scheme === 'light') await look.locator('.unote').screenshot({path: path.join(OUT, `${tag}-43-note.png`)}); }
    // SQL in the page
    { const ex = (await openT(A, 'w4d3-2', 0)).locator('.ex[data-db]').first(); await ex.scrollIntoViewIfNeeded(); await ex.locator('[data-run]').click(); await A.waitForSelector('.ex[data-db] .out.sqlout', {timeout: 30000}); const cells = await ex.locator('.out td').allTextContents(); if (cells.length !== 21 || !cells.includes('Ankush') || !cells.includes('Gopal')) bad('SQL result', cells);
      await ex.locator('[data-pyedit]').click(); const v = await ex.locator('textarea').inputValue(); await ex.locator('textarea').fill(v.replace("'Jaipur'", "'Delhi'")); await ex.locator('[data-run]').click(); await wait(300); if (!/^0 rows/.test(await ex.locator('.out .sqln').textContent())) bad('SQL after an edit', await ex.locator('.out').textContent());
      await ex.locator('textarea').fill('SELEC 1'); await ex.locator('[data-run]').click(); await wait(200); if (!/syntax error/.test(await ex.locator('.out.err').textContent())) bad('SQL error text'); await ex.locator('[data-pyreset]').click(); await ex.locator('[data-run]').click(); await wait(200); await ex.screenshot({path: path.join(OUT, `${tag}-44-sql.png`)}); }
    // every graph: a drag redraws it, the legend holds no instruction
    for (const [sid, t, g] of [['w4d1-3', 2, 'flat'], ['w4d2-1', 2, 'closed'], ['w4d2-4', 2, 'unit'], ['w4d3-3', 2, 'sig'], ['w4d4-4', 2, 'sse']]) { const gr = (await openT(A, sid, t)).locator(`.igraph[data-g="${g}"]`).first(); if (!(await gr.count())) { bad('no graph', g); continue; }
      await gr.scrollIntoViewIfNeeded(); await wait(200); const png = () => gr.locator('canvas').evaluate(c => c.toDataURL()), a0 = await png(), b = await gr.locator('canvas').boundingBox(); await gr.screenshot({path: path.join(OUT, `${tag}-45-graph-${g}.png`)});
      await A.mouse.move(b.x + b.width * .35, b.y + b.height / 2); await A.mouse.down(); await A.mouse.move(b.x + b.width * .75, b.y + b.height * .4, {steps: 5}); await A.mouse.up(); await wait(100); if (a0 === await png()) bad('a drag does not redraw', g);
      await gr.screenshot({path: path.join(OUT, `${tag}-46-graph-${g}-moved.png`)}); }
    const wide = await A.evaluate(() => document.documentElement.scrollWidth - innerWidth); if (wide > 2) bad('page scrolls sideways', String(wide));
  }

  if (PART === 'tools') {
    for (const [sid, t, sel, name] of [['w4d1-1', 0, '.wg.exam', '05-exam'], ['w4d3-2', 0, '.wg.exam', '06-exam-tables'], ['w4d4-3', 0, '.wg.exam', '06-exam-tree'], ['w4d4-1', 2, '.fig', '08-figure'], ['w4d3-3', 2, '.note.see', '09-see'], ['w4d1-1', 2, '.cue', '10-cue'], ['w3-repair-1', 2, '.wg.prac', '11-repair']]) {
      const tu = await openT(A, sid, t), el = tu.locator(sel).first(); if (await el.count()) { await el.scrollIntoViewIfNeeded(); await wait(150); await el.screenshot({path: path.join(OUT, `${tag}-${name}.png`)}); } else bad('missing', `${sid} t${t} ${sel}`); }
    const press = async loc => { await loc.scrollIntoViewIfNeeded(); await wait(200); const b = await loc.boundingBox(); await A.mouse.move(b.x + 10, b.y + b.height / 2); await A.mouse.down(); await wait(800); await A.mouse.up(); await wait(250); };
    const tbl = (await openT(A, 'w4d3-2', 0)).locator('.tblwrap').first(); await press(tbl);
    { const n = await A.locator('.pin').count(), t = n ? await A.locator('.pin .pinh span').first().textContent() : ''; report.pin = t; if (n !== 1 || t.length < 4) bad('pin', [n, t]); await shot('15-pin'); await A.locator('.pin [data-pinx]').first().click(); }
    if (!phone) { await A.click('#laysw [data-lay="left"]'); await wait(300); await press(tbl); const s = await A.evaluate(() => { const m = document.querySelector('main#app').getBoundingClientRect(), d = document.querySelector('#side').getBoundingClientRect(); return {gap: d.left - m.right, w: d.width, pins: document.querySelectorAll('#side-pins .pin').length}; }); if (s.gap < 8 || s.w < 300 || s.pins !== 1) bad('side view', s); await shot('19-side'); await A.locator('.pin [data-pinx]').first().click(); await A.click('#laysw [data-lay="centre"]'); }
    else { await wait(600); const s = await A.evaluate(() => ({on: document.body.classList.contains('strip'), fs: parseFloat(getComputedStyle(document.querySelector('#ns-in')).fontSize)})); if (!s.on || s.fs < 16) bad('notes strip', s); await shot('19-strip'); }
    await A.click('#calcbtn'); const calc = async ks => { await A.click('#gcalc [data-gk="C"]'); for (const k of ks) await A.click(`#gcalc [data-gk="${k}"]`); return (await A.locator('#gc-val').textContent()).trim(); };
    for (const [ks, w] of [[['d3', 'd0', 'sin'], '0.5'], [['d2', 'pow', 'd1', 'd0', 'eq'], '1024'], [['d8', 'logy', 'd2', 'eq'], '3'], [['lp', 'd2', 'add', 'd3', 'rp', 'mul', 'd4', 'eq'], '20']]) { const g = await calc(ks); if (g !== w) bad('calculator', [ks, g, w]); } await shot('17-calc'); await A.click('#gc-x');
    await A.click('#timerbtn'); await A.click('#gt-go'); await wait(1300); await A.evaluate(() => localStorage.setItem('gate_timer_run', String(Date.now() - 25 * 6e4))); await wait(1100); await A.click('#gt-go'); await wait(300); await A.click('#gt-x');
    await A.click('#nav [data-view="settings"]'); await wait(500); const ses = await A.evaluate(() => [document.querySelectorAll('#sess-cal .sess-ev').length, document.querySelector('#sess-sum').textContent]); if (!ses[0] || !/25 min/.test(ses[1])) bad('sessions', ses); if (!writes.some(w => /^PUT gate_sessions\/s\w+$/.test(w))) bad('session not sent');
    await audit(A, '#view-settings', 'settings'); await shot('22-settings'); await A.click('#nav [data-view="read"]');
    await openS(A, 'w4d1-1'); await A.locator('#w4d1-1 .donebar .markdone').click(); await wait(1700); const go = await A.evaluate(() => [document.querySelector('#w4d1-1').classList.contains('open'), document.querySelector('#w4d1-2').classList.contains('open'), document.querySelector('#w4d1-2').getBoundingClientRect().top]); if (go[0] || !go[1] || go[2] < 0 || go[2] > 220) bad('mark done -> next section', go);
    await A.click('#nav [data-view="cards"]'); await wait(300); await A.click('#card').catch(() => {}); await wait(600); await shot('18-card'); await audit(A, '#deck', 'cue card');
  }
  const out = writes.filter(w => !/^\w+ (gate_week4_review\/|gate_sessions\/|gate_timer_run$)/.test(w)); if (out.length) bad('writes outside the review paths', out.slice(0, 3));
  await browser.close(); finish();
})().catch(e => { errors.push(String(e.stack || e).slice(0, 900)); finish(); });
function finish() {
  if (errors.length) { console.log('PROBLEMS (' + errors.length + '):\n' + errors.slice(0, 30).join('\n')); process.exit(1); }
  console.log(JSON.stringify(report)); console.log('ok', Math.round((Date.now() - T0) / 1000) + ' s'); process.exit(0);
}
