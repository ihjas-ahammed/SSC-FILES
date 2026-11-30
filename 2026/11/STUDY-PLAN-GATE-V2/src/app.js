(function () {
'use strict';
const D = window.PLAN_DATA;
const KEY = 'study_plan_gate_v2';
const ORDER = D.order;
const C = {}; D.courses.forEach(c => { C[c.id] = c; c.byU = {}; c.units.forEach(u => { u.title = u.t.replace(/\s*\(\d+\)$/, ''); c.byU[u.u] = u; }); });
const SETSBY = {}; D.sets.forEach(s => { SETSBY[s.key] = s; });
const REV = [['PS', 'LA'], ['PDSA', 'GA'], ['DB', 'ML'], ['CO', 'AI']];
const DOWN = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
const DOWL = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];
const MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
const ROMAN = ['', 'I', 'II', 'III', 'IV'];
const PHASE = { learn: 'Learn', catchup: 'Learn, catch-up', mock: 'Mock', revise: 'Revise' };

/* ------------------------------------------------------------ dates */
const p2 = n => (n < 10 ? '0' : '') + n;
const pd = s => Date.UTC(+s.slice(0, 4), +s.slice(5, 7) - 1, +s.slice(8, 10));
const fmtd = ms => new Date(ms).toISOString().slice(0, 10);
const add = (s, n) => fmtd(pd(s) + n * 864e5);
const diff = (a, b) => Math.round((pd(b) - pd(a)) / 864e5);
const wdOf = s => (new Date(pd(s)).getUTCDay() + 6) % 7;
const dnum = s => +s.slice(8, 10);
const short = s => dnum(s) + ' ' + MON[+s.slice(5, 7) - 1];
const long = s => DOWL[wdOf(s)] + ' ' + dnum(s) + ' ' + MON[+s.slice(5, 7) - 1] + ' ' + s.slice(0, 4);
function realToday() { const d = new Date(); return d.getFullYear() + '-' + p2(d.getMonth() + 1) + '-' + p2(d.getDate()); }
let override = null;
try { const m = /[?&]today=(\d{4}-\d{2}-\d{2})/.exec(location.search); if (m) override = m[1]; } catch (e) { }
const todayISO = () => override || realToday();

/* ------------------------------------------------------------ storage */
const EMPTY = Object.freeze({});
function blank() { return { v: 1, settings: { exam: D.exam }, blocks: {} }; }
function norm(o) { o.v = 1; o.settings = Object.assign({ exam: D.exam }, o.settings || {}); o.blocks = o.blocks || {}; return o; }
function loadStore() { try { const o = JSON.parse(localStorage.getItem(KEY)); if (o && typeof o === 'object' && o.blocks) return norm(o); } catch (e) { } return blank(); }
let store = loadStore();
function save() { try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) { } }
function rec(date, slot) { const b = store.blocks[date]; return (b && b[slot]) || EMPTY; }
function recW(date, slot) { const b = store.blocks[date] || (store.blocks[date] = {}); return b[slot] || (b[slot] = {}); }
const isNum = v => v !== null && v !== undefined && v !== '' && !isNaN(+v);

/* ------------------------------------------------------------ calendar days */
function planDays(exam) {
  const out = D.plan.filter(d => d.date < exam);
  const last = D.plan[D.plan.length - 1].date;
  for (let d = add(last, 1); d < exam; d = add(d, 1)) {
    const wd = wdOf(d), w = Math.floor(diff(D.start, d) / 7) + 1;
    const day = { date: d, week: w, phase: 'revise', a: null, b: null };
    if (wd === 6) { day.a = { kind: 'test', min: 40 }; day.b = { kind: 'mark', min: 20 }; }
    else if (wd <= 3) { day.a = { kind: 'rev', course: REV[wd][0], min: 75 }; day.b = { kind: 'rev', course: REV[wd][1], min: 45 }; }
    else day.a = { kind: 'formula', min: 60 };
    out.push(day);
  }
  return out;
}

/* ------------------------------------------------------------ engine */
function simulate(today) {
  const exam = store.settings.exam;
  const days = planDays(exam);
  const eff = today < D.start ? D.start : today;
  const Q = {}, doneMin = {};
  ORDER.forEach(c => {
    const us = C[c].units;
    Q[c] = us.filter(u => u.tier === 'A').concat(us.filter(u => u.tier === 'B')).map(u => ({ u: u.u, rem: u.min, tier: u.tier, mod: u.mod, full: u.min }));
    doneMin[c] = {};
  });
  const lastLearn = {};
  days.forEach(d => { if (d.a && d.a.kind === 'learn') lastLearn[d.a.course] = d.date; });
  const sets = {}; D.sets.forEach(s => { sets[s.key] = { status: 'new', score: null, pos: 0 }; });
  const cover = {}; let seq = 0;
  const rep = {};
  const pendingWrong = []; let repractice = null; let gaMix = 0, revCnt = 0, gaPos = 0;
  const REVROT = ORDER.filter(c => c !== 'GA').sort((a, b) => C[b].marks - C[a].marks);
  const GAQ = []; D.sets.filter(x => x.c === 'GA').forEach(x => x.qs.forEach(q => GAQ.push({ m: x.m, n: q.n })));
  const tests = [];
  const mocks = { 1: { sit: {}, lost: {} }, 2: { sit: {}, lost: {} }, 3: { sit: {}, lost: {} } };
  const poolDays = days.filter(d => d.b && (d.b.kind === 'buffer' || d.b.kind === 'redo')).map(d => d.date);
  const out = []; let snap = null;

  const remA = (c, m) => Q[c].filter(e => e.tier === 'A' && e.rem > 0 && (m == null || e.mod === m)).length;
  const totA = (c, m) => C[c].units.filter(u => u.tier === 'A' && u.mod === m).length;
  function updateCover(d) {
    ORDER.forEach(c => {
      if (c === 'GA') return;
      for (let m = 1; m <= 4; m++) {
        const k = c + '|' + m;
        if (cover[k] != null) continue;
        const ok = totA(c, m) === 0 ? (lastLearn[c] != null && d > lastLearn[c]) : remA(c, m) === 0;
        if (ok) cover[k] = ++seq;
      }
    });
  }
  function take(c, minutes, consume, onlyA) {
    const q = Q[c], res = []; let left = minutes, i = 0;
    while (left >= 10 && i < q.length) {
      const e = q[i];
      if (onlyA && e.tier !== 'A') break;
      let t;
      if (e.rem <= left) t = e.rem;
      else { t = Math.min(left, e.rem - 10); if (t < 10) { i++; continue; } }   // never start or leave a part under 10 minutes; try a later unit
      res.push({ c, u: e.u, min: t, part: t < e.rem, cont: e.rem < e.full });
      left -= t;
      if (consume) { e.rem -= t; if (e.rem <= 0) { q.splice(i, 1); continue; } }
      i++;
    }
    return res;
  }
  function waiting(d) {
    const L = [];
    ORDER.forEach(c => {
      if (c === 'GA' || lastLearn[c] == null || d <= lastLearn[c]) return;
      const rem = Q[c].filter(e => e.tier === 'A' && e.rem > 0);
      const m = rem.reduce((s, e) => s + e.rem, 0);
      if (m > 0) L.push({ c, min: m, units: rem.length, mph: C[c].marks / (m / 60) });
    });
    L.sort((a, b) => b.mph - a.mph);
    return L;
  }
  function takeWaiting(d, minutes, consume) {
    let res = [], left = minutes;
    for (const w of waiting(d)) {
      const got = take(w.c, left, consume, true);
      res = res.concat(got); left -= got.reduce((s, x) => s + x.min, 0);
      if (left < 10) break;
    }
    return res;
  }
  const credit = list => list.forEach(x => { doneMin[x.c][x.u] = (doneMin[x.c][x.u] || 0) + x.min; });
  const poolSets = () => D.sets.filter(s => s.c !== 'GA' && (sets[s.key].status === 'redo' || sets[s.key].status === 'missed'));
  const dropOrder = P => P.slice().sort((a, b) => C[a.c].marks - C[b.c].marks || a.marks - b.marks);
  function dropExcess(R) {
    const P = poolSets(); const n = P.length - R;
    if (n > 0) dropOrder(P).slice(0, n).forEach(s => { sets[s.key].status = 'dropped'; });
  }
  const poolTop = () => poolSets().sort((a, b) => b.marks - a.marks || C[b.c].marks - C[a.c].marks)[0] || null;
  function partOf(set, pos, minutes) {
    const qs = []; let marks = 0;
    for (let i = pos; i < set.qs.length; i++) {
      const q = set.qs[i];
      if (qs.length && (marks + q.k) * 3 > minutes) break;
      qs.push(q); marks += q.k;
    }
    return { qs, marks, from: pos + 1, to: pos + qs.length, total: set.qs.length, end: pos + qs.length };
  }
  function nextCourse(d, c) {
    const x = days.find(y => y.date > d && y.a && y.a.kind === 'learn' && y.a.course !== c);
    return x ? x.a.course : null;
  }
  function fillLearn(b, d, c, minutes, consume, r) {
    let left = minutes, units = [];
    const addU = (list, early) => { if (early) list.forEach(x => { x.early = true; }); units = units.concat(list); left -= list.reduce((s, x) => s + x.min, 0); };
    if (c) addU(take(c, left, consume, true));
    if (left >= 10) addU(takeWaiting(d, left, consume));
    if (left >= 10) {
      const top = poolTop();
      if (top) {
        const part = partOf(top, sets[top.key].pos, left);
        if (part.qs.length && part.marks * 3 <= left) {
          b.extra = { set: top, part }; left -= part.marks * 3;
          if (consume) { const st = sets[top.key]; st.pos = part.end; if (st.pos >= top.qs.length) st.status = 'solved'; }
        }
      }
    }
    if (left >= 10 && c) addU(take(c, left, consume, false));
    if (left >= 10) { const nc = nextCourse(d, c); if (nc) addU(take(nc, left, consume, false), true); }
    if (left >= 10) {   // everything queued is finished: review the course (or the next course by marks)
      const rc = c || REVROT[revCnt++ % REVROT.length];
      b.review = rc; left = 0;
    }
    b.units = units; b.recall = left; b.reserve = 15;
    if (r.done && consume) credit(units);
  }
  function weakRank() {
    const lost = {}; ORDER.forEach(c => lost[c] = 0);
    [1, 2, 3].forEach(m => ORDER.forEach(c => { lost[c] += +mocks[m].lost[c] || 0; }));
    const any = ORDER.some(c => lost[c] > 0);
    const r = ORDER.slice().sort((a, b) => (any ? lost[b] - lost[a] : 0) || C[b].marks - C[a].marks);
    return { rank: r, lost, any };
  }
  function pickPyq(w) {
    if (repractice && repractice.week === w) {
      const cs = D.sets.filter(s => s.c === repractice.course);
      if (cs.length) { cs.sort((a, b) => (rep[a.key] || 0) - (rep[b.key] || 0) || a.m - b.m); return { set: cs[0], mode: 'repractice' }; }
    }
    const avail = D.sets.filter(s => s.c !== 'GA' && sets[s.key].status === 'new' && cover[s.c + '|' + s.m] != null);
    if (!avail.length) return null;
    const rc = {};
    ORDER.forEach(c => { let r = 0; for (let m = 1; m <= 4; m++) { const v = cover[c + '|' + m]; if (v != null && v > r) r = v; } rc[c] = r; });
    const recent = ORDER.filter(c => rc[c] > 0).sort((a, b) => rc[b] - rc[a])[0];
    let pick = avail.filter(s => s.c === recent).sort((a, b) => a.m - b.m)[0];
    if (!pick) pick = avail.slice().sort((a, b) => rc[a.c] - rc[b.c] || a.m - b.m)[0];
    return { set: pick, mode: 'new' };
  }
  function peekA(c, mod, minutes) {
    let us = C[c].units.filter(u => u.tier === 'A' && u.mod === mod);
    if (!us.length) us = C[c].units.filter(u => u.tier === 'A');
    const res = []; let left = minutes;
    for (const u of us) { if (left <= 0) break; const t = Math.min(u.min, left); res.push({ c, u: u.u, min: t, part: t < u.min, cont: false }); left -= t; }
    return res;
  }
  const weekCourses = w => {
    const n = {};
    days.forEach(d => { if (d.week === w && d.a && d.a.kind === 'learn') n[d.a.course] = (n[d.a.course] || 0) + 1; });
    return Object.keys(n).sort((a, b) => n[b] - n[a]);
  };

  for (const day of days) {
    const d = day.date, wd = wdOf(d), isPast = d < eff, w = day.week;
    updateCover(d);
    if (d === eff) {
      const nextU = {}; ORDER.forEach(c => { const e = Q[c][0]; nextU[c] = e ? e.u : null; });
      const P = poolSets(), R = poolDays.filter(x => x >= d).length;
      const drop = P.length > R ? dropOrder(P).slice(0, P.length - R).map(s => s.key) : [];
      snap = { waiting: waiting(d), pool: P.map(s => ({ key: s.key, status: sets[s.key].status })), slotsLeft: R, drop, nextU };
    }
    let restart = false;
    const learnPhase = day.phase === 'learn' || day.phase === 'catchup';
    if (learnPhase && rec(d, 'b').restart) restart = true;
    if (learnPhase && d === eff && out.length >= 3 && out.slice(-3).every(x => x.status === 'missed') && !rec(d, 'a').done && !rec(d, 'b').done) restart = true;

    const mk = (slot, spec, preview) => {
      const r = rec(d, slot);
      const consume = !preview && (!isPast || !!r.done);
      const b = { slot, kind: spec.kind, min: spec.min, date: d, course: spec.course || null, units: [], done: !!r.done, rec: r };
      switch (spec.kind) {
        case 'learn': {
          fillLearn(b, d, spec.course, spec.min - 15, consume, r);
          break;
        }
        case 'buffer': {
          if (slot === 'a') {
            if (pendingWrong.length) { const pw = preview ? pendingWrong[0] : pendingWrong.shift(); b.kind = 'wrongtopics'; b.course = pw.course; b.topics = pw.topics; }
            else {
              fillLearn(b, d, null, spec.min - 15, consume, r);
            }
          } else {
            const R = poolDays.filter(x => x >= d).length; dropExcess(R);
            const top = poolTop();
            if (top) { b.kind = 'pool'; b.set = top; b.mode = 'pool'; b.part = partOf(top, sets[top.key].pos, spec.min); settle(top, b.part, r, 'pool', isPast); }
            else { fillGA(b, spec.min, r); }
          }
          break;
        }
        case 'pyq': {
          const pk = pickPyq(w);
          if (!pk) { fillGA(b, spec.min, r); b.fallback = true; }
          else { b.set = pk.set; b.mode = pk.mode; b.part = partOf(pk.set, pk.mode === 'repractice' ? 0 : sets[pk.set.key].pos, spec.min); settle(pk.set, b.part, r, pk.mode, isPast); }
          break;
        }
        case 'ga': fillGA(b, spec.min, r); break;
        case 'redo': {
          const R = poolDays.filter(x => x >= d).length; dropExcess(R);
          const top = poolTop();
          if (top) { b.kind = 'pool'; b.set = top; b.mode = 'pool'; b.part = partOf(top, sets[top.key].pos, spec.min); settle(top, b.part, r, 'pool', isPast); }
          break;
        }
        case 'errrev': {
          const wr = weakRank(); b.course = wr.rank[spec.idx]; b.noData = !wr.any;
          const mod = w === 10 ? wd - 1 : (spec.idx === 0 ? 1 : 3);
          b.mod = mod; b.units = peekA(b.course, mod, spec.min);
          break;
        }
        case 'mock': b.mock = spec.mock; b.sitting = spec.sitting; break;
        case 'mockmark':
          b.mock = spec.mock; b.sitting = spec.sitting;
          if (r.done) { const M = mocks[spec.mock]; M.sit[spec.sitting] = isNum(r.score) ? +r.score : null; ORDER.forEach(c => { if (isNum((r.lost || {})[c])) M.lost[c] = (M.lost[c] || 0) + +r.lost[c]; }); }
          break;
        case 'test': {
          const wc = weekCourses(w); b.courses = wc.length ? wc : [weakRank().rank[0]];
          const earlier = ORDER.filter(c => c !== 'GA' && lastLearn[c] != null && lastLearn[c] < add(d, -6) && wc.indexOf(c) < 0);
          b.earlier = earlier; break;
        }
        case 'mark': {
          const wc = weekCourses(w);
          const prim = w >= 10 ? weakRank().rank[0] : (wc[0] || weakRank().rank[0]);
          b.primary = prim;
          if (r.done && isNum(r.score)) {
            const s = +r.score; const t = { date: d, week: w, course: prim, score: s, wrong: r.wrong || '', verdict: s >= 14 ? 'go' : s >= 10 ? 'go-wrong' : 'go-repractice' };
            tests.push(t); b.result = t;
            if (t.verdict === 'go-wrong') pendingWrong.push({ course: prim, topics: r.wrong || '' });
            if (t.verdict === 'go-repractice') repractice = { course: prim, week: w + 1 };
          } else if (isPast && !r.done) tests.push({ date: d, week: w, course: prim, none: true });
          break;
        }
        case 'rev': b.course = spec.course; break;
        case 'formula': break;
      }
      return b;
    };
    function fillGA(b, minutes, r) {
      b.kind = 'ga'; b.course = 'GA'; b.reserve = 10;
      let left = minutes - 10, units = take('GA', left, true);
      left -= units.reduce((x, y) => x + y.min, 0);
      const consume = r.done || !isPast;
      if (left >= 10) { const w = takeWaiting(d, left, consume); units = units.concat(w); left -= w.reduce((x, y) => x + y.min, 0); }
      if (left >= 10) {
        const top = poolTop();
        if (top) {
          const part = partOf(top, sets[top.key].pos, left);
          if (part.qs.length && part.marks * 3 <= left) {
            b.extra = { set: top, part }; left -= part.marks * 3;
            if (consume) { const st = sets[top.key]; st.pos = part.end; if (st.pos >= top.qs.length) st.status = 'solved'; }
          }
        }
      }
      if (left >= 10) {   // spare time: mixed General Aptitude practice, 3 minutes a question
        const k = Math.min(20, Math.floor(left / 3)); b.mixedQs = [];
        for (let j = 0; j < k; j++) b.mixedQs.push(GAQ[gaPos++ % GAQ.length]);
        left -= 3 * k; b.mixed = true;
      }
      b.units = units; b.recall = left;
      if (r.done) credit(units);
      let key = null;
      if (units.length && units[0].c === 'GA') { const k = 'GA-' + C.GA.byU[units[0].u].mod; if (sets[k].status === 'new') { sets[k].status = 'attached'; key = k; } }
      if (!key) { const gs = D.sets.filter(x => x.c === 'GA'); key = gs[gaMix++ % gs.length].key; }
      b.set = SETSBY[key]; b.mode = 'ga'; b.part = partOf(b.set, 0, 999);
    }
    function settle(set, part, r, mode, past) {
      const st = sets[set.key];
      if (mode === 'repractice') { rep[set.key] = (rep[set.key] || 0) + 1; return; }
      const pct = isNum(r.score) ? +r.score / part.marks : null;
      if (r.done || !past) {
        if (r.done && pct != null && pct < 0.6) { st.status = 'redo'; st.pos = 0; }
        else { st.pos = part.end; if (st.pos >= set.qs.length) { st.status = 'solved'; st.score = isNum(r.score) ? +r.score : null; } }
      } else if (mode === 'new') st.status = 'missed';
    }

    let sa = day.a, sb = day.b;
    if (restart) {
      sa = null;
      sb = { kind: 'pyq', min: 45 };   // next unsolved PYQ set, else a General Aptitude block
    }
    const blocks = {};
    if (sa) blocks.a = mk('a', sa);
    if (sb) blocks.b = mk('b', sb);
    const real = [blocks.a && !blocks.a.deferred ? blocks.a : null, blocks.b].filter(Boolean);
    const total = real.reduce((s, b) => s + b.min, 0);
    const k = real.filter(b => b.done).length;
    let status;
    if (isPast) status = k === real.length ? 'done' : k === 0 ? 'missed' : 'half';
    else status = k === real.length && k > 0 ? 'done' : k > 0 ? 'half' : 'planned';
    out.push({ date: d, week: w, phase: day.phase, wd, restart, blocks, total, status });
  }
  if (!snap) snap = { waiting: [], pool: [], slotsLeft: 0, drop: [], nextU: {} };
  return { days: out, doneMin, tests, mocks, sets, snap, eff, exam, weak: weakRank() };
}

/* ------------------------------------------------------------ helpers for display */
const esc = s => String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
let SIM = null, STATE = { tab: 'today', calSel: null, weekAnchor: null, viewToday: true };
function recompute() { SIM = simulate(todayISO()); }
const dayOf = d => SIM.days.find(x => x.date === d);
const cname = c => C[c] ? C[c].name : c;
const cshort = c => C[c] ? C[c].short || C[c].id : c;
function modRoman(m) { return 'module ' + ROMAN[m]; }
function setLabel(s) { return cshort(s.c) + ' ' + modRoman(s.m); }

function kindLabel(b) {
  switch (b.kind) {
    case 'learn': return cname(b.course);
    case 'pyq': return b.set ? 'PYQ set: ' + setLabel(b.set) : 'PYQ';
    case 'pool': return 'PYQ redo: ' + setLabel(b.set);
    case 'ga': return 'General Aptitude';
    case 'buffer': return 'Buffer: waiting list';
    case 'wrongtopics': return 'Wrong topics: ' + cname(b.course);
    case 'test': return 'Weekly self-test';
    case 'mark': return 'Mark and log the test';
    case 'mock': return 'Mock ' + b.mock + ', sitting ' + b.sitting;
    case 'mockmark': return 'Mark mock ' + b.mock + ', sitting ' + b.sitting;
    case 'errrev': return 'Error revision: ' + cname(b.course);
    case 'redo': return 'Redo wrong questions';
    case 'rev': return 'Revision: ' + cname(b.course);
    case 'formula': return 'Formula sheets only';
  }
  return b.kind;
}
function doneTest(b) {
  switch (b.kind) {
    case 'learn': case 'buffer': return 'Close the book. Write the block’s key results from memory (5 lines), then solve 3 end-of-section problems; 2 of 3 correct.';
    case 'wrongtopics': return 'Redo the questions you got wrong on these topics, then solve 3 more of them; 2 of 3 correct.';
    case 'pyq': case 'pool': {
      const n = b.part.qs.length, k = b.part.marks;
      return 'Solve the ' + n + ' question' + (n > 1 ? 's' : '') + ' listed, timed at 3 minutes a mark (' + (k * 3) + ' min for ' + k + ' marks). Done at 60% of the marks or more (' + Math.ceil(0.6 * k) + ' of ' + k + '). Below 60% the set is marked redo.';
    }
    case 'ga': return '8 questions, 6 correct.';
    case 'mock': return 'Sit ' + (b.sitting === 1 ? 'Q.1 to Q.32' : 'Q.33 to Q.65') + ' as one timed sitting of 90 minutes. Done when the sitting is finished.';
    case 'mockmark': return 'Mark the sitting (30 minutes). Log the marks scored and the marks lost in each course.';
    case 'test': return '20 questions in 40 minutes, no notes. Done when all 20 are attempted.';
    case 'mark': return 'Mark the test (20 minutes). Log the score out of 20 and the topics you got wrong. No new material today.';
    case 'errrev': return 'Redo every mock question you lost marks on in this course, then re-read only those units; solve 3 end-of-section problems on them, 2 of 3 correct.';
    case 'redo': return 'Redo every question marked wrong in the mocks, tests and PYQ sets until each is right.';
    case 'rev': return 'Read the course revision bullets, then redo the questions marked wrong in this course.';
    case 'formula': return 'Read your formula sheets for all courses. No new problems.';
  }
  return '';
}
function fmtTimer(sec) { sec = Math.max(0, Math.floor(sec)); return p2(Math.floor(sec / 3600)) + ':' + p2(Math.floor(sec / 60) % 60) + ':' + p2(sec % 60); }
function elapsed(r) { return (r.t || 0) + (r.run ? (Date.now() - r.run) / 1000 : 0); }

function unitLi(x) {
  const u = C[x.c].byU[x.u];
  const note = (x.part ? ' (first part)' : x.cont ? ' (rest)' : '') + (x.early ? ' (early start)' : '');
  const link = u.pdf ? ' <a href="' + esc(u.pdf) + '#page=' + u.page + '" target="_blank" rel="noopener">open p. ' + u.page + '</a>' : '';
  return '<li><div class="t"><span>' + esc(u.title) + '<span class="muted">' + note + '</span>' + (u.tier === 'B' ? '<span class="tierB">tier B</span>' : '') + '</span><span class="min">' + x.min + ' min</span></div>' +
    '<div class="src">' + (x.c !== undefined ? '<b>' + esc(cshort(x.c)) + '</b> · ' : '') + esc(u.book) + ', page ' + u.page + ' of the ' + modRoman(u.mod) + ' PDF' + link + '</div></li>';
}
function setHTML(s, part) {
  const qs = part.qs.map(q => '<li><span>' + (q.y ? q.y + ' \u00b7 Q.' + q.n : 'Practice question ' + q.n) + (q.q ? '<br><span class="small muted">' + esc(q.q) + '</span>' : '') + '</span><span>' + q.k + ' mark' + (q.k > 1 ? 's' : '') + (q.pdf ? ' \u00b7 <a href="' + esc(q.pdf) + '" target="_blank" rel="noopener">DA' + q.y + '.pdf</a>' : '') + '</span></li>').join('');
  const split = part.total > part.qs.length;
  return '<div class="small muted">' + esc(cname(s.c)) + ', ' + modRoman(s.m) + (split ? ' (part: questions ' + part.from + ' to ' + part.to + ' of ' + part.total + ')' : '') + ': ' + part.qs.length + ' questions, ' + part.marks + ' marks, ' + (part.marks * 3) + ' min at 3 min a mark</div><ul class="qlist">' + qs + '</ul>';
}
function inputsFor(b, locked) {
  const r = b.rec; const dis = locked ? ' disabled' : '';
  const attrs = 'data-date="' + b.date + '" data-slot="' + b.slot + '"';
  let h = '';
  if ((b.kind === 'pyq' || b.kind === 'pool') && b.set) {
    h += '<label>Marks scored (of ' + b.part.marks + ')</label><input type="number" inputmode="decimal" min="0" max="' + b.part.marks + '" step="0.25" data-field="score" ' + attrs + ' value="' + esc(r.score == null ? '' : r.score) + '"' + dis + '>';
    if (isNum(r.score)) { const pct = Math.round(100 * r.score / b.part.marks); h += '<div class="small ' + (pct < 60 ? '' : 'muted') + '">' + pct + '%' + (pct < 60 ? ': below 60%, this set goes to redo' : '') + '</div>'; }
  } else if (b.kind === 'ga' && b.set) {
    h += '<label>Correct answers (of 8)</label><input type="number" inputmode="numeric" min="0" max="8" data-field="score" ' + attrs + ' value="' + esc(r.score == null ? '' : r.score) + '"' + dis + '>';
  } else if (b.kind === 'mockmark') {
    h += '<label>Marks scored in this sitting</label><input type="number" inputmode="decimal" step="0.25" data-field="score" ' + attrs + ' value="' + esc(r.score == null ? '' : r.score) + '"' + dis + '>';
    h += '<label>Marks lost, by course</label><div class="scores">' + ORDER.map(c => '<div><label>' + esc(c) + '</label><input type="number" inputmode="decimal" step="0.25" data-field="lost:' + c + '" ' + attrs + ' value="' + esc((r.lost || {})[c] == null ? '' : r.lost[c]) + '"' + dis + '></div>').join('') + '</div>';
  } else if (b.kind === 'mark') {
    h += '<label>Score (out of 20)</label><input type="number" inputmode="numeric" min="0" max="20" data-field="score" ' + attrs + ' value="' + esc(r.score == null ? '' : r.score) + '"' + dis + '>';
    h += '<label>Wrong topics</label><textarea data-field="wrong" ' + attrs + dis + '>' + esc(r.wrong || '') + '</textarea>';
  }
  return h;
}
function verdictText(t) {
  const c = cname(t.course);
  if (t.verdict === 'go') return 'Go on (14 or more).';
  if (t.verdict === 'go-wrong') return 'Go on (10 to 13). The next buffer day’s Block A is the wrong topics of ' + c + '.';
  return 'Go on with the calendar (under 10). Next week’s Monday, Wednesday and Friday Block B are re-practice of ' + c + '. Block A does not slip.';
}
function tailHTML(b) {
  let h = '';
  if (b.extra) h += '<div class="small" style="margin-top:6px"><b>Redo set (fills spare time)</b></div>' + setHTML(b.extra.set, b.extra.part);
  if (b.mixedQs) h += '<div class="small" style="margin-top:6px"><b>Mixed General Aptitude practice</b> (' + b.mixedQs.length + ' questions, 3 min each)</div><div class="small muted">' + b.mixedQs.map(q => 'module ' + ROMAN[q.m] + ' q' + q.n).join(', ') + '</div>';
  if (b.review) { const rc = C[b.review]; h += '<div class="small" style="margin-top:6px"><b>Review: ' + esc(rc.name) + '</b> (every unit is already done)</div><ul class="units">' + rc.revision.map(x => '<li>' + esc(x) + '</li>').join('') + '</ul>'; }
  if (b.recall > 0) h += '<div class="small recall">Recall: re-derive today\u2019s key results \u00b7 ' + b.recall + ' min</div>';
  return h;
}
function blockBody(b) {
  let h = '';
  const L = b.units && b.units.length ? '<ul class="units">' + b.units.map(unitLi).join('') + '</ul>' : '';
  switch (b.kind) {
    case 'learn': case 'buffer': h += L + tailHTML(b); if (b.note) h += '<div class="muted small">' + esc(b.note) + '</div>'; break;
    case 'wrongtopics': h += '<div class="small">Topics you logged as wrong: ' + (b.topics ? esc(b.topics) : '<span class="muted">none logged</span>') + '</div>'; break;
    case 'pyq': case 'pool':
      if (b.mode === 'repractice') h += '<div class="small muted">Re-practice: last Sunday’s test was under 10.</div>';
      if (b.mode === 'pool') h += '<div class="small muted">A set that was missed or scored under 60%.</div>';
      h += setHTML(b.set, b.part); break;
    case 'ga':
      if (b.fallback) h += '<div class="small muted">No PYQ set is ready yet (no module is fully covered), so this slot is General Aptitude.</div>';
      h += L + tailHTML(b);
      if (b.set) h += '<div class="small" style="margin-top:6px"><b>Done-test set</b></div>' + setHTML(b.set, b.part);
      break;
    case 'errrev':
      if (b.noData) h += '<div class="small muted">No mock marks logged yet, so the course is chosen by marks. Log marks lost in the mock marking blocks.</div>';
      else h += '<div class="small muted">Course chosen by marks lost in the mocks so far.</div>';
      h += '<div class="small">Units to re-read (tier A, ' + modRoman(b.mod) + '):</div>' + L; break;
    case 'redo': h += '<div class="small">Redo every question marked wrong in the mocks, Sunday tests and PYQ sets. No PYQ set is waiting.</div>'; break;
    case 'mock': {
      const m = D.mocks[b.mock];
      h += '<div class="small">' + esc(m.name) + '. Sitting ' + b.sitting + ': ' + (b.sitting === 1 ? 'Q.1 to Q.32' : 'Q.33 to Q.65') + ', 90 minutes.</div><div class="small"><a href="' + esc(m.pdf) + '" target="_blank" rel="noopener">Open the paper PDF</a></div>';
      break;
    }
    case 'mockmark': { const m = D.mocks[b.mock]; h += '<div class="small">' + esc(m.name) + (m.target ? '. Target for the full paper: ' + m.target + ' of 100.' : '.') + '</div>'; break; }
    case 'test': {
      const wc = b.courses; const earlier = b.earlier;
      const n1 = earlier.length ? 12 : 16;
      h += '<ul class="qlist"><li><span>' + n1 + ' from this week’s course' + (wc.length > 1 ? 's' : '') + '</span><span>' + esc(wc.map(cshort).join(', ')) + '</span></li>' +
        (earlier.length ? '<li><span>4 from earlier courses</span><span>' + esc(earlier.map(cshort).join(', ')) + '</span></li>' : '') +
        '<li><span>4 General Aptitude</span><span>GA</span></li></ul><div class="small muted">Sources: the PYQ sets of those courses, and the CS, MA, EC, EE papers in <a href="' + esc(D.pyqFolder) + '" target="_blank" rel="noopener">PYQ/</a>.</div>';
      break;
    }
    case 'rev': {
      const c = C[b.course];
      h += '<ul class="units">' + c.revision.map(x => '<li>' + esc(x) + '</li>').join('') + '</ul>';
      const pool = D.sets.filter(s => s.c === b.course && (SIM.sets[s.key].status === 'redo' || SIM.sets[s.key].status === 'missed'));
      if (pool.length) h += '<div class="small">Sets to redo: ' + pool.map(s => esc(setLabel(s))).join(', ') + '</div>';
      break;
    }
    case 'formula': h += '<div class="small">Formula sheets for all eight courses, one pass, 60 minutes.</div>'; break;
    case 'mark': {
      if (b.result) h += '<div class="small"><b>Go / no-go:</b> ' + esc(verdictText(b.result)) + '</div>';
      break;
    }
  }
  return h;
}
function blockHTML(b, canEdit) {
  const r = b.rec;
  const locked = !canEdit || b.deferred;
  const status = b.deferred ? 'later' : b.done ? 'done' : (b.date < SIM.eff ? 'missed' : 'planned');
  const label = kindLabel(b);
  const tid = 'block-' + b.slot;
  const attrs = 'data-date="' + b.date + '" data-slot="' + b.slot + '"';
  let h = '<section class="card blk' + (b.done ? ' is-done' : status === 'missed' ? ' is-missed' : '') + '" data-testid="' + tid + '" data-status="' + status + '" data-kind="' + b.kind + '" data-minutes="' + b.min + '">';
  h += '<div class="head"><span class="tag ' + b.slot + '">' + b.slot.toUpperCase() + '</span><div class="grow"><h3>' + esc(label) + '</h3></div><span class="chip ' + (status === 'later' ? '' : status) + '">' + (status === 'later' ? 'next' : status) + '</span></div>';
  h += '<div class="small muted">' + b.min + ' min' + (b.kind === 'learn' && b.units.length ? ' · ' + b.units.length + ' unit' + (b.units.length > 1 ? 's' : '') + ' + ' + b.reserve + ' min done-test' : '') + '</div>';
  if (b.deferred) h += '<div class="banner" style="margin-top:8px">Restart day: not today. This is the front of the queue for this course’s next slot.</div>';
  h += blockBody(b);
  if (b.reserve) h += '<div class="dt-row" data-testid="done-test-row"><span>Done-test \u00b7 ' + b.reserve + ' min</span></div>';
  const t = doneTest(b);
  if (t) h += '<div class="test"><b>Done when:</b> ' + esc(t) + '</div>';
  if (!b.deferred) h += inputsFor(b, locked);
  if (!b.deferred) {
    h += '<div class="ctl"><span class="timer" data-timer ' + attrs + '>' + fmtTimer(elapsed(r)) + '</span>' +
      '<button data-act="timer" ' + attrs + ' data-testid="block-timer"' + (locked ? ' disabled' : '') + '>' + (r.run ? 'Pause' : 'Start') + '</button><span class="spacer"></span>' +
      '<button class="primary" data-act="done" data-testid="block-done" ' + attrs + (locked ? ' disabled' : '') + '>' + (b.done ? 'Done ✓ undo' : 'Done') + '</button></div>';
  }
  return h + '</section>';
}
function dayBlocks(day, canEdit) {
  let h = '';
  if (day.restart) h += '<div class="banner" data-testid="restart-note">Three missed days in a row. Today is a restart day: Block B only, 45 minutes.</div>';
  if (day.restart) { if (day.blocks.b) h += blockHTML(day.blocks.b, canEdit); h += '<div class="small muted" data-testid="restart-line">No Block A today. The normal day resumes tomorrow.</div>'; }
  else { if (day.blocks.a) h += blockHTML(day.blocks.a, canEdit); if (day.blocks.b) h += blockHTML(day.blocks.b, canEdit); }
  h += '<div class="card total" data-testid="day-total" data-minutes="' + day.total + '"><span>Total for the day</span><span>' + day.total + ' min <span class="muted small">of 120</span></span></div>';
  return h;
}

/* ------------------------------------------------------------ views */
function viewToday() {
  const today = todayISO();
  const eff = SIM.eff;
  const day = dayOf(eff);
  let h = '<div data-testid="today-screen">';
  if (!day) {
    return h + '<div class="card"><h2>' + esc(long(today)) + '</h2><p class="muted">There is no plan for this date' + (today >= SIM.exam ? ': the exam date (' + short(SIM.exam) + ') has been reached or passed.' : '.') + ' Use the Calendar tab.</p></div></div>';
  }
  const idx = SIM.days.indexOf(day) + 1;
  const toExam = diff(today, SIM.exam);
  h += '<div class="card hero"><div class="date">' + esc(long(eff)) + '</div><div class="meta"><span>Day ' + idx + ' of ' + SIM.days.length + '</span><span>' + toExam + ' days to exam (' + short(SIM.exam) + ')</span><span class="chip phase-' + day.phase + '">' + PHASE[day.phase] + ' · week ' + day.week + '</span></div></div>';
  if (today < D.start) h += '<div class="banner" data-testid="starts-in">Starts in ' + diff(today, D.start) + ' day' + (diff(today, D.start) > 1 ? 's' : '') + '. This is the plan for Monday ' + short(D.start) + '.</div>';
  h += dayBlocks(day, true);
  return h + '</div>';
}
function blockShort(b) {
  if (!b) return '';
  let t = kindLabel(b);
  if (b.kind === 'learn' && b.units.length) t = cshort(b.course) + ': ' + C[b.units[0].c].byU[b.units[0].u].title + (b.units.length > 1 ? ' +' + (b.units.length - 1) : '');
  return t + ' · ' + b.min + ' min';
}
function statusMark(s) { return s === 'done' ? '✓' : s === 'half' ? '½' : s === 'missed' ? '×' : ''; }
function viewWeek() {
  const anchor = STATE.weekAnchor || SIM.eff;
  const mon = add(anchor, -wdOf(anchor));
  let h = '<div class="wk"><div class="row sp"><button data-act="weekprev" aria-label="Previous week">‹ Prev</button><b>' + short(mon) + ' to ' + short(add(mon, 6)) + '</b><button data-act="weeknext" aria-label="Next week">Next ›</button></div><div style="height:10px"></div>';
  for (let i = 0; i < 7; i++) {
    const d = add(mon, i), day = dayOf(d);
    if (!day) {
      h += '<div class="card small muted">' + DOWN[i] + ' ' + short(d) + (d === SIM.exam ? ': exam date' : d < D.start ? ': before the plan starts' : ': no plan') + '</div>'; continue;
    }
    h += '<button class="day card' + (d === SIM.eff ? ' is-today' : '') + '" data-act="openday" data-date="' + d + '" data-testid="week-day-' + d + '" data-status="' + day.status + '">' +
      '<div class="row sp"><b>' + DOWN[i] + ' ' + short(d) + '</b><span class="row"><span class="chip phase-' + day.phase + '">' + PHASE[day.phase] + '</span><span class="chip ' + day.status + '">' + day.status + '</span></span></div>' +
      (day.blocks.a && !day.blocks.a.deferred ? '<div class="l"><b>A</b> ' + esc(blockShort(day.blocks.a)) + (day.blocks.a.done ? ' ✓' : '') + '</div>' : '') +
      (day.blocks.b ? '<div class="l"><b>B</b> ' + esc(blockShort(day.blocks.b)) + (day.blocks.b.done ? ' ✓' : '') + '</div>' : '') +
      '<div class="l">Total ' + day.total + ' min' + (day.restart ? ' · restart day' : '') + '</div></button>';
  }
  return h + '</div>';
}
function viewCalendar() {
  const first = D.start, lastDay = SIM.days.length ? SIM.days[SIM.days.length - 1].date : D.start;
  const endDate = SIM.exam > lastDay ? SIM.exam : lastDay;
  const sel = STATE.calSel || SIM.eff;
  let h = '<div class="legend"><span class="phase-learn">Learn</span><span class="phase-catchup">Catch-up</span><span class="phase-mock">Mock</span><span class="phase-revise">Revise</span><span class="phase-learn">✓ done</span><span class="phase-learn">½ half</span><span class="phase-learn">× missed</span></div>';
  h += '<div class="cal-head">' + DOWN.map(x => '<div>' + x + '</div>').join('') + '</div>';
  for (let ws = first; ws <= endDate; ws = add(ws, 7)) {
    h += '<div class="cal-row">';
    for (let i = 0; i < 7; i++) {
      const d = add(ws, i); const day = dayOf(d);
      const m1 = dnum(d) === 1 || d === first;
      if (day) {
        h += '<button class="cal-day phase-' + day.phase + (d === sel ? ' sel' : '') + (d === SIM.eff ? ' today' : '') + '" data-act="calsel" data-date="' + d + '" data-testid="cal-day-' + d + '" data-status="' + day.status + '" aria-label="' + esc(long(d)) + ', ' + day.status + '">' +
          '<span class="m">' + (m1 ? MON[+d.slice(5, 7) - 1] : '&nbsp;') + '</span><span class="n">' + dnum(d) + '</span><span class="s">' + statusMark(day.status) + '</span></button>';
      } else if (d === SIM.exam) {
        h += '<div class="cal-day cal-exam" data-testid="cal-exam"><span class="m">' + MON[+d.slice(5, 7) - 1] + '</span><span class="n">' + dnum(d) + '</span><span class="s">exam</span></div>';
      } else h += '<div class="cal-day empty"></div>';
    }
    h += '</div>';
  }
  const sd = dayOf(sel);
  h += '<div style="height:10px"></div>';
  if (sd) {
    h += '<div class="card hero" data-testid="day-detail" data-date="' + sel + '"><div class="date" style="font-size:18px">' + esc(long(sel)) + '</div><div class="meta"><span class="chip phase-' + sd.phase + '">' + PHASE[sd.phase] + ' · week ' + sd.week + '</span><span class="chip ' + sd.status + '">' + sd.status + '</span></div></div>';
    h += dayBlocks(sd, sel <= SIM.eff);
    if (sel > SIM.eff) h += '<div class="small muted">Future day: the plan is a projection and changes as you finish or miss earlier days.</div>';
  }
  return h;
}

function progressStats() {
  const res = {};
  ORDER.forEach(c => {
    const us = C[c].units, dm = SIM.doneMin[c];
    const A = us.filter(u => u.tier === 'A');
    const totalMin = A.reduce((s, u) => s + u.min, 0);
    let doneMin = 0, doneUnits = 0;
    A.forEach(u => { const m = Math.min(u.min, dm[u.u] || 0); doneMin += m; if (m >= u.min - 0.01) doneUnits++; });
    const doneB = us.filter(u => u.tier === 'B' && (dm[u.u] || 0) >= u.min - 0.01).length;
    const mods = [1, 2, 3, 4].map(m => {
      const ua = A.filter(u => u.mod === m); const t = ua.reduce((s, u) => s + u.min, 0);
      const dd = ua.reduce((s, u) => s + Math.min(u.min, dm[u.u] || 0), 0);
      return { m, total: t, done: dd, n: ua.length, nd: ua.filter(u => (dm[u.u] || 0) >= u.min - 0.01).length };
    });
    const share = totalMin ? doneMin / totalMin : 0;
    res[c] = { nB: us.filter(u => u.tier === 'B').length, nC: us.filter(u => u.tier === 'C').length, totalA: A.length, doneUnits, doneB, totalMin, doneMin, share, covered: C[c].marks * share, remaining: C[c].marks * (1 - share), mods };
  });
  return res;
}
function viewProgress() {
  const ps = progressStats();
  let cov = 0; ORDER.forEach(c => { cov += ps[c].covered; });
  let h = '<h2>Progress</h2><div class="card"><div class="row sp"><b>Marks covered</b><span data-testid="marks-covered">' + cov.toFixed(1) + ' of 300</span></div><div class="bar" style="margin-top:6px"><i style="width:' + (cov / 3) + '%"></i></div><div class="small muted" style="margin-top:6px">A course’s marks times the share of its tier A minutes done. Only blocks marked done count.</div></div>';
  const W = SIM.snap.waiting;
  h += '<div class="card" data-testid="waiting-list"><b>Waiting list</b>';
  if (!W.length) h += '<div class="small muted">Empty. It fills when a course’s slots end with tier A units left.</div>';
  else h += '<table><tr><th>Course</th><th class="r">Units</th><th class="r">Min</th><th class="r">Marks/h</th></tr>' + W.map(w => '<tr><td>' + esc(cshort(w.c)) + '</td><td class="r">' + w.units + '</td><td class="r">' + w.min + '</td><td class="r">' + w.mph.toFixed(1) + '</td></tr>').join('') + '</table><div class="small muted">Ordered by marks per hour. Buffer days take from the top.</div>';
  const pool = SIM.snap.pool;
  if (pool.length) {
    h += '<div class="small" style="margin-top:8px"><b>PYQ sets waiting for a buffer day</b> (' + SIM.snap.slotsLeft + ' slot' + (SIM.snap.slotsLeft === 1 ? '' : 's') + ' left)</div><div class="small">' +
      pool.map(p => { const s = SETSBY[p.key]; return esc(setLabel(s)) + ' (' + s.marks + ' marks, ' + p.status + (SIM.snap.drop.indexOf(p.key) >= 0 ? ', will be dropped' : '') + ')'; }).join('; ') + '</div>';
  }
  const dropped = D.sets.filter(s => SIM.sets[s.key].status === 'dropped');
  if (dropped.length) h += '<div class="small" data-testid="dropped-sets" style="margin-top:6px"><b>Dropped sets:</b> ' + dropped.map(s => esc(setLabel(s))).join(', ') + '</div>';
  h += '</div>';
  ORDER.forEach(c => {
    const s = ps[c], cc = C[c];
    const nx = SIM.snap.nextU[c];
    h += '<div class="card" data-testid="progress-' + c + '"><div class="row sp"><b>' + esc(cc.name) + '</b><span class="chip">' + cc.marks + ' marks</span></div>' +
      '<div class="small" style="margin-top:4px">Tier A units done: <b>' + s.doneUnits + ' of ' + s.totalA + '</b>' + (s.doneB ? ' (+' + s.doneB + ' tier B)' : '') + '</div><div class="small muted">Tier B queued after A: ' + s.nB + ' \u00b7 not planned (tier C): <b data-testid="not-planned-' + c + '">' + s.nC + '</b> units</div>' +
      '<div class="bar" style="margin:6px 0"><i style="width:' + Math.round(100 * s.share) + '%"></i></div>' +
      '<div class="small">Marks covered <b>' + s.covered.toFixed(1) + '</b> · remaining <b>' + s.remaining.toFixed(1) + '</b></div>' +
      (nx != null ? '<div class="small muted">Next unit: ' + esc(cc.byU[nx].title) + '</div>' : '') +
      '<div class="mods">' + s.mods.map(m => '<div><div class="lab">' + ROMAN[m.m] + ' · ' + m.nd + '/' + m.n + '</div><div class="bar"><i style="width:' + (m.total ? Math.round(100 * m.done / m.total) : 0) + '%"></i></div></div>').join('') + '</div></div>';
  });
  return h;
}

function lineChart(points, ymax, lines) {
  const W = 358, H = 170, L = 26, R = 8, T = 10, B = 24;
  const x = i => L + (points.length <= 1 ? (W - L - R) / 2 : i * (W - L - R) / (points.length - 1));
  const y = v => T + (H - T - B) * (1 - v / ymax);
  let s = '<svg class="chart" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Weekly self-test scores">';
  for (let v = 0; v <= ymax; v += 5) s += '<line x1="' + L + '" x2="' + (W - R) + '" y1="' + y(v) + '" y2="' + y(v) + '" stroke="var(--line)"/><text x="' + (L - 4) + '" y="' + (y(v) + 3) + '" text-anchor="end">' + v + '</text>';
  (lines || []).forEach(l => { s += '<line x1="' + L + '" x2="' + (W - R) + '" y1="' + y(l.v) + '" y2="' + y(l.v) + '" stroke="' + l.c + '" stroke-dasharray="4 3"/><text x="' + (W - R) + '" y="' + (y(l.v) - 3) + '" text-anchor="end">' + l.t + '</text>'; });
  if (points.length > 1) s += '<polyline fill="none" stroke="var(--accent)" stroke-width="2" points="' + points.map((p, i) => x(i) + ',' + y(p.y)).join(' ') + '"/>';
  points.forEach((p, i) => { s += '<circle cx="' + x(i) + '" cy="' + y(p.y) + '" r="4" fill="var(--accent)"/><text x="' + x(i) + '" y="' + (H - 8) + '" text-anchor="middle">' + esc(p.x) + '</text>'; });
  return s + '</svg>';
}
function barChart(bars, ymax) {
  const W = 358, H = 170, L = 30, R = 8, T = 10, B = 24; const bw = 56;
  const y = v => T + (H - T - B) * (1 - v / ymax);
  let s = '<svg class="chart" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Mock totals">';
  for (let v = 0; v <= ymax; v += 25) s += '<line x1="' + L + '" x2="' + (W - R) + '" y1="' + y(v) + '" y2="' + y(v) + '" stroke="var(--line)"/><text x="' + (L - 4) + '" y="' + (y(v) + 3) + '" text-anchor="end">' + v + '</text>';
  bars.forEach((b, i) => {
    const cx = L + (W - L - R) * (i + 0.5) / bars.length;
    if (b.v != null) s += '<rect x="' + (cx - bw / 2) + '" y="' + y(b.v) + '" width="' + bw + '" height="' + (y(0) - y(b.v)) + '" rx="4" fill="var(--accent)"/><text x="' + cx + '" y="' + (y(b.v) - 3) + '" text-anchor="middle">' + b.v + '</text>';
    if (b.target) s += '<line x1="' + (cx - bw / 2 - 6) + '" x2="' + (cx + bw / 2 + 6) + '" y1="' + y(b.target) + '" y2="' + y(b.target) + '" stroke="var(--warn)" stroke-width="2"/>';
    s += '<text x="' + cx + '" y="' + (H - 8) + '" text-anchor="middle">' + esc(b.x) + '</text>';
  });
  return s + '</svg>';
}
function viewTests() {
  const T = SIM.tests;
  let h = '<h2>Tests</h2>';
  const done = T.filter(t => !t.none);
  const latest = done[done.length - 1];
  h += '<div class="card" data-testid="gonogo"><b>Go / no-go</b>';
  if (latest) h += '<div style="margin-top:4px"><span class="chip ' + (latest.score >= 14 ? 'done' : latest.score >= 10 ? 'half' : 'missed') + '">' + latest.score + ' of 20</span> <span class="small muted">' + short(latest.date) + ', ' + esc(cname(latest.course)) + '</span></div><div class="small" style="margin-top:6px">' + esc(verdictText(latest)) + '</div>';
  else h += '<div class="small muted">No self-test logged yet. The first is on Sunday ' + short(add(D.start, 6)) + '. 14 or more: go on. 10 to 13: go on, wrong topics in the next buffer day. Under 10: go on, next week’s Block B is re-practice.</div>';
  h += '</div>';
  h += '<div class="card"><b>Weekly self-test (out of 20)</b>';
  if (done.length) h += lineChart(done.map(t => ({ x: short(t.date), y: t.score })), 20, [{ v: 14, c: 'var(--good)', t: 'go 14' }, { v: 10, c: 'var(--warn)', t: '10' }]);
  else h += '<div class="small muted">The chart appears after the first score.</div>';
  if (T.length) h += '<table style="margin-top:8px"><tr><th>Sunday</th><th>Course</th><th class="r">Score</th><th>Wrong topics</th></tr>' + T.map(t => t.none ? '<tr><td>' + short(t.date) + '</td><td colspan="3" class="muted">no test</td></tr>' : '<tr><td>' + short(t.date) + '</td><td>' + esc(cshort(t.course)) + '</td><td class="r">' + t.score + '</td><td>' + esc(t.wrong) + '</td></tr>').join('') + '</table>';
  h += '</div>';
  const mt = [1, 2, 3].map(m => { const M = SIM.mocks[m]; const vals = [1, 2].map(s => M.sit[s]).filter(v => v != null); return { m, n: vals.length, total: vals.length ? vals.reduce((a, b) => a + b, 0) : null, partial: vals.length === 1 }; });
  h += '<div class="card"><b>Mocks (out of 100)</b>' + barChart(mt.map(x => ({ x: 'Mock ' + x.m, v: x.total, target: D.mocks[x.m].target })), 100) + '<div class="small muted">Orange line: target (Mock 1: 40, Mock 3: 55).</div>';
  h += '<table style="margin-top:8px"><tr><th>Mock</th><th class="r">Total</th><th>Target</th></tr>' + mt.map(x => { const tg = D.mocks[x.m].target; return '<tr><td>' + esc(D.mocks[x.m].name) + '</td><td class="r">' + (x.total == null ? '-' : x.total + (x.partial ? ' (1 sitting)' : '')) + '</td><td>' + (tg ? (x.total == null ? tg : (x.total >= tg ? 'met' : 'below ' + tg)) : 'none') + '</td></tr>'; }).join('') + '</table>';
  h += '<div class="small" style="margin-top:8px"><b>Marks lost, by course</b></div><table><tr><th>Course</th><th class="r">M1</th><th class="r">M2</th><th class="r">M3</th><th class="r">All</th></tr>' + ORDER.map(c => {
    const v = [1, 2, 3].map(m => SIM.mocks[m].lost[c]); const tot = v.reduce((a, b) => a + (b || 0), 0);
    return '<tr><td>' + esc(c) + '</td>' + v.map(x => '<td class="r">' + (x == null ? '-' : x) + '</td>').join('') + '<td class="r">' + tot + '</td></tr>';
  }).join('') + '</table>';
  const below = mt.some(x => x.total != null && D.mocks[x.m].target && x.total < D.mocks[x.m].target);
  if (below) h += '<div class="small" style="margin-top:6px">A mock is below target: error revision goes to ' + esc(SIM.weak.rank.slice(0, 2).map(cname).join(' and ')) + ' (most marks lost), not to new topics.</div>';
  return h + '</div>';
}
function viewSettings() {
  let plan = 0, all = 0;
  D.courses.forEach(c => c.units.forEach(u => { all += u.raw; if (u.tier === 'A') plan += u.min; }));
  let h = '<h2>Settings</h2><div class="card"><label for="exam">Exam date</label><input type="date" id="exam" data-testid="exam-date" value="' + esc(store.settings.exam) + '" min="' + D.start + '"><div class="small muted" style="margin-top:6px">Default ' + D.exam + '. If the real date is later, the extra days repeat the week 12 revision pattern. The plan is complete by Friday 2027-02-05.</div></div>';
  h += '<div class="card"><b>Progress file</b><div class="row" style="margin-top:8px"><button data-testid="export-btn" data-act="export" class="primary grow">Export JSON</button></div>' +
    '<label for="imp">Import JSON</label><input type="file" id="imp" accept="application/json,.json" data-testid="import-input"><div class="small muted" id="io-msg" data-testid="io-msg" style="margin-top:6px"></div></div>';
  h += '<div class="card"><b>Reset</b><div class="small muted">Deletes every done mark, score, timer and setting on this device.</div><div style="margin-top:8px"><button class="danger" data-act="reset" data-testid="reset-btn">Reset all progress</button></div></div>';
  h += '<div class="card small muted">The plan holds ' + (plan / 60).toFixed(1) + ' h of tier A units out of ' + (all / 60).toFixed(0) + ' h in the syllabus data. Tier B units are studied only if time is left. Tiers are in data/tiers.json and can be edited, then rebuilt.</div>';
  return h;
}

/* ------------------------------------------------------------ render */
const TABS = [
  ['today', 'Today', '<circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/>'],
  ['week', 'Week', '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 5v-2M15 5v-2"/>'],
  ['calendar', 'Calendar', '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M8 14h.01M12 14h.01M16 14h.01M8 17h.01M12 17h.01"/>'],
  ['progress', 'Progress', '<path d="M5 19V11M12 19V5M19 19v-6"/>'],
  ['tests', 'Tests', '<path d="M5 4h10l4 4v12H5z"/><path d="M9 13l2 2 4-4"/>'],
  ['settings', 'Settings', '<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1"/>']
];
function buildTabs() {
  document.getElementById('tabs').innerHTML = TABS.map(t => '<button role="tab" data-act="tab" data-tab="' + t[0] + '" data-testid="tab-' + t[0] + '"><svg viewBox="0 0 24 24">' + t[2] + '</svg><span>' + t[1] + '</span></button>').join('');
}
let typesetBusy = null;
function typeset() {
  const root = document.getElementById('app');
  if (!/\$|\\\(/.test(root.textContent)) return;
  if (!window.MathJax || !MathJax.typesetPromise) { setTimeout(typeset, 150); return; }
  typesetBusy = (typesetBusy || Promise.resolve()).then(() => MathJax.typesetPromise([root])).catch(() => { });
}
function render() {
  recompute();
  const app = document.getElementById('app');
  const v = { today: viewToday, week: viewWeek, calendar: viewCalendar, progress: viewProgress, tests: viewTests, settings: viewSettings }[STATE.tab];
  app.innerHTML = v();
  document.querySelectorAll('#tabs button').forEach(b => { b.classList.toggle('on', b.dataset.tab === STATE.tab); b.setAttribute('aria-selected', b.dataset.tab === STATE.tab); });
  typeset();
}
function pauseAll() {
  const now = Date.now();
  Object.keys(store.blocks).forEach(d => ['a', 'b'].forEach(s => { const r = store.blocks[d][s]; if (r && r.run) { r.t = (r.t || 0) + (now - r.run) / 1000; r.run = null; } }));
}
function downloadJSON() {
  const txt = JSON.stringify(store, null, 1);
  const blob = new Blob([txt], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob); a.download = 'study-plan-gate-v2-' + todayISO() + '.json';
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
}
document.addEventListener('click', e => {
  const el = e.target.closest('[data-act]');
  if (!el) return;
  const act = el.dataset.act, date = el.dataset.date, slot = el.dataset.slot;
  switch (act) {
    case 'tab': STATE.tab = el.dataset.tab; render(); window.scrollTo(0, 0); break;
    case 'timer': {
      const r = recW(date, slot);
      if (r.run) { r.t = (r.t || 0) + (Date.now() - r.run) / 1000; r.run = null; }
      else { pauseAll(); recW(date, slot).run = Date.now(); }
      save(); render(); break;
    }
    case 'done': {
      const r = recW(date, slot);
      if (r.run) { r.t = (r.t || 0) + (Date.now() - r.run) / 1000; r.run = null; }
      r.done = !r.done;
      if (r.done) { r.doneAt = Date.now(); const day = dayOf(date); if (day && day.restart && slot === 'b') r.restart = true; } else { delete r.doneAt; delete r.restart; }
      save(); render(); break;
    }
    case 'weekprev': STATE.weekAnchor = add(STATE.weekAnchor || SIM.eff, -7); render(); break;
    case 'weeknext': STATE.weekAnchor = add(STATE.weekAnchor || SIM.eff, 7); render(); break;
    case 'openday': STATE.calSel = date; STATE.tab = 'calendar'; render(); { const x = document.querySelector('[data-testid=day-detail]'); if (x) x.scrollIntoView(); } break;
    case 'calsel': STATE.calSel = date; render(); { const x = document.querySelector('[data-testid=day-detail]'); if (x) x.scrollIntoView({ block: 'start' }); } break;
    case 'export': downloadJSON(); break;
    case 'reset':
      if (window.confirm('Delete all progress, scores, timers and settings on this device?')) { store = blank(); save(); STATE.calSel = null; STATE.weekAnchor = null; render(); }
      break;
  }
});
function onField(e) {
  const el = e.target;
  if (!el.dataset || !el.dataset.field) return;
  const r = recW(el.dataset.date, el.dataset.slot);
  const f = el.dataset.field;
  const val = el.type === 'number' ? (el.value === '' ? null : +el.value) : el.value;
  if (f.indexOf('lost:') === 0) { r.lost = r.lost || {}; if (val == null) delete r.lost[f.slice(5)]; else r.lost[f.slice(5)] = val; }
  else if (val == null || val === '') delete r[f]; else r[f] = val;
  save();
}
document.addEventListener('input', onField);
document.addEventListener('change', e => {
  onField(e);
  const el = e.target;
  if (el.id === 'exam') {
    if (/^\d{4}-\d{2}-\d{2}$/.test(el.value) && el.value > add(D.start, 7)) { store.settings.exam = el.value; save(); STATE.calSel = null; render(); }
  } else if (el.id === 'imp' && el.files && el.files[0]) {
    const f = el.files[0], rd = new FileReader();
    rd.onload = () => {
      let msg;
      try {
        const o = JSON.parse(rd.result);
        if (!o || typeof o !== 'object' || typeof o.blocks !== 'object') throw new Error('not a progress file');
        store = norm(o); save(); STATE.calSel = null; STATE.weekAnchor = null; render();
        msg = 'Imported ' + Object.keys(store.blocks).length + ' days.';
      } catch (err) { msg = 'Import failed: ' + err.message; }
      const m = document.getElementById('io-msg'); if (m) m.textContent = msg;
      STATE.ioMsg = msg;
    };
    rd.readAsText(f);
  }
});
setInterval(() => {
  document.querySelectorAll('[data-timer]').forEach(el => { el.textContent = fmtTimer(elapsed(rec(el.dataset.date, el.dataset.slot))); });
}, 1000);

/* test hooks */
window.__setToday = function (iso) { override = iso || null; STATE.calSel = null; STATE.weekAnchor = null; render(); };
window.__exportJSON = () => JSON.stringify(store);
window.__sim = () => SIM;

buildTabs();
render();
})();
