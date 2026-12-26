#!/usr/bin/env node
/* Validate a content JSON file before building.
 *
 * Usage:  node validate.js content.json
 *
 * Uses the exact answer-checking code from ../assets/template.html, so what
 * passes here behaves the same in the app. Exit code 1 if any ERROR.
 * Fix every ERROR. Read every WARN and fix it unless you have a reason.
 */
const fs = require('fs'), path = require('path');
const file = process.argv[2];
if (!file) { console.log('Usage: node validate.js content.json'); process.exit(2); }
const C = JSON.parse(fs.readFileSync(file, 'utf8'));
const tpl = fs.readFileSync(path.join(__dirname, '..', 'assets', 'template.html'), 'utf8');
const a = tpl.indexOf('// ═══ ANSWER CHECKING ═══'), b = tpl.indexOf('// ═══ SETUP + STATE ═══');
if (a < 0 || b < 0) { console.log('ERROR: template answer-checking block not found'); process.exit(1); }

const errors = [], warns = [];
const E = m => errors.push(m), W = m => warns.push(m);
['config', 'units', 'concepts'].forEach(k => { if (!C[k]) E(`missing top-level "${k}"`); });
if (errors.length) { errors.forEach(e => console.log('ERROR', e)); process.exit(1); }
['title', 'logo', 'key'].forEach(k => { if (!C.config[k]) E(`config.${k} is required`); });
if (C.config.key === 'nucleonRush.v2' && C.config.title !== 'Nucleon Rush') E('config.key must be unique per app (it names the saved progress)');

const Q = C.concepts;
// Bring the template's check(), keys() etc. into scope with Q defined.
eval(tpl.slice(a, b));

const units = C.units, uk = new Set(units.map(u => u.k));
if (units.length < 1) E('need at least one unit');
const bank = C.bank || {}, codes = new Set();
['S', 'P', 'E'].forEach(k => (bank[k] || []).forEach((_, i) => codes.add(k + (i + 1))));
const ids = new Set(), linked = new Set();
const disp = q => q.d || q.a[0];
const txt = ['q', 'h', 'x', 'k', 's'];

Q.forEach((q, i) => {
  const at = `concept #${i + 1} (${q.id || 'no id'})`;
  ['id', 't', 's', 'q', 'a', 'o', 'h', 'x'].forEach(f => { if (q[f] === undefined || q[f] === '') E(`${at}: missing "${f}"`); });
  if (!q.id || !Array.isArray(q.a) || !Array.isArray(q.o)) return;
  if (ids.has(q.id)) E(`${at}: duplicate id`); ids.add(q.id);
  if (!uk.has(q.t)) E(`${at}: t="${q.t}" is not a unit key`);
  if (!check(q, disp(q)).ok) E(`${at}: shown answer "${disp(q)}" is not accepted`);
  q.a.forEach(x => { if (!check(q, x).ok) E(`${at}: answer "${x}" is not accepted`); });
  q.o.forEach(o => { const r = check(q, o); if (r.ok) E(`${at}: distractor "${o}" would be marked correct${r.close ? ' (spelling match)' : ''}`); });
  if (q.o.length < 2) E(`${at}: needs 2-3 distractors in "o"`);
  const opts = [disp(q), ...q.o].map(s => String(s).toLowerCase());
  if (new Set(opts).size !== opts.length) E(`${at}: duplicate multiple-choice options`);
  if (q.n && (!Array.isArray(q.n) || q.n.length !== 2 || q.n[0] > q.n[1])) E(`${at}: n must be [min,max]`);
  if (q.n && isNaN(parseFloat(disp(q)))) W(`${at}: numeric range set but shown answer is not a number`);
  const words = disp(q).trim().split(/\s+/).length; if (words > 2) W(`${at}: answer "${disp(q)}" is ${words} words; aim for one`);
  if ([...String(q.s)].length > 6) W(`${at}: symbol "${q.s}" is long; keep it to 1-5 characters`);
  txt.forEach(f => { if (q[f] && /[<>]/.test(q[f])) W(`${at}: "${f}" contains < or >, which renders as HTML; use ‹ › or words`); });
  if (q.h && q.a.some(x => String(x).length > 3 && q.h.toLowerCase().includes(String(x).toLowerCase()))) W(`${at}: clue gives away the answer`);
  if (q.x && q.x.length < 60) W(`${at}: definition is very short; 1-3 full sentences work best`);
  if (q.x && q.x.length > 420) W(`${at}: definition is long (${q.x.length} chars); trim toward 1-3 sentences`);
  if (q.e) q.e.split(',').map(s => s.trim()).filter(Boolean).forEach(c => { if (codes.size && !codes.has(c)) E(`${at}: bank ref "${c}" does not exist`); linked.add(c); });
  else if (codes.size) W(`${at}: no question-bank refs in "e"`);
});

units.forEach(u => {
  const n = Q.filter(q => q.t === u.k).length;
  if (!n) { E(`unit ${u.k}: has no concepts`); return; }
  const lessons = Math.ceil(n / 6);
  if (n < 4) W(`unit ${u.k}: only ${n} concepts; aim for 8-22`);
  if (u.nuc && u.nuc.length !== lessons + 1) W(`unit ${u.k}: "nuc" has ${u.nuc.length} labels but needs ${lessons + 1} (${lessons} lessons + 1 review)`);
  if (!u.g) W(`unit ${u.k}: no goal "g"`);
});
// Theory, derivations and match sets (all optional).
const html = s => /[<>]/.test(String(s));
units.forEach(u => (u.theory || []).forEach((r, i) => {
  const at = `unit ${u.k} theory #${i + 1}`;
  if (!r.t) E(`${at}: missing title "t"`);
  if (!(r.img && r.img.length) && !r.html) E(`${at}: needs "img" (page images) or "html"`);
  (r.img || []).forEach((m, j) => {
    if (!m.src) E(`${at} image ${j + 1}: missing "src"`);
    else if (!/^(https?:|data:)/.test(m.src) && !fs.existsSync(path.join(path.dirname(path.resolve(file)), m.src))) E(`${at}: image not found: ${m.src}`);
    if (!(m.w > 0 && m.h > 0)) W(`${at} image ${j + 1}: give "w" and "h" so the page does not jump while images load`);
  });
  if (r.html) {
    for (const g of r.html.matchAll(/<img\b[^>]*?\bsrc="([^"]+)"[^>]*>/g)) {
      if (!/^(https?:|data:|\/)/.test(g[1]) && !fs.existsSync(path.join(path.dirname(path.resolve(file)), g[1]))) E(`${at}: image not found: ${g[1]}`);
      if (!/\bwidth="\d+"/.test(g[0]) || !/\bheight="\d+"/.test(g[0])) W(`${at}: <img src="${g[1]}"> needs width and height attributes`);
    }
    const tex = r.html.replace(/<[^>]*>/g, '');
    if ((tex.match(/(?<!\\)\\\(/g) || []).length !== (tex.match(/(?<!\\)\\\)/g) || []).length) E(`${at}: unbalanced \\( \\) math delimiters`);
    if ((tex.match(/(?<!\\)\\\[/g) || []).length !== (tex.match(/(?<!\\)\\\]/g) || []).length) W(`${at}: \\[ and \\] counts differ (check display math)`);
  }
}));
const wid = new Set();
(C.derive || []).forEach((d, i) => {
  const at = `derive #${i + 1} (${d.id || 'no id'})`;
  ['id', 'u', 't', 'goal', 'steps'].forEach(f => { if (!d[f]) E(`${at}: missing "${f}"`); });
  if (!d.id || !Array.isArray(d.steps)) return;
  if (wid.has(d.id)) E(`${at}: duplicate id`); wid.add(d.id);
  if (!uk.has(d.u)) E(`${at}: u="${d.u}" is not a unit key`);
  if (d.steps.length < 3) W(`${at}: only ${d.steps.length} steps; 4-7 works best (put in order needs 4+)`);
  if (d.steps.length > 9) W(`${at}: ${d.steps.length} steps is long for a phone; split it`);
  const lines = d.steps.map(s => String(s.a || '').trim().toLowerCase());
  if (new Set(lines).size !== lines.length) E(`${at}: two steps have the same line, so put in order is ambiguous`);
  if (!d.steps.some(s => s.o && s.o.length)) E(`${at}: no step has options "o"; at least most steps should`);
  d.steps.forEach((s, j) => {
    const st = `${at} step ${j + 1}`;
    if (!s.p) E(`${st}: missing prompt "p" (what to do next)`);
    if (!s.a) E(`${st}: missing line "a"`);
    if (s.o) {
      if (!Array.isArray(s.o) || s.o.length < 1 || s.o.length > 3) E(`${st}: "o" needs 1-3 wrong lines`);
      else if (s.o.some(o => String(o).trim().toLowerCase() === String(s.a).trim().toLowerCase())) E(`${st}: a wrong line equals the right one`);
      else if (new Set(s.o.map(o => String(o).trim().toLowerCase())).size !== s.o.length) E(`${st}: duplicate wrong lines`);
    }
    if (String(s.a || '').length > 110) W(`${st}: line is ${String(s.a).length} chars; keep lines under ~90 for phones`);
  });
});
(C.match || []).forEach((m, i) => {
  const at = `match #${i + 1} (${m.id || 'no id'})`;
  ['id', 'u', 'p'].forEach(f => { if (!m[f]) E(`${at}: missing "${f}"`); });
  if (!m.id || !Array.isArray(m.p)) return;
  if (wid.has('m:' + m.id)) E(`${at}: duplicate id`); wid.add('m:' + m.id);
  if (!uk.has(m.u)) E(`${at}: u="${m.u}" is not a unit key`);
  if (m.p.length < 3 || m.p.length > 6) E(`${at}: needs 3-6 pairs (has ${m.p.length})`);
  const L = m.p.map(p => String(p[0]).trim().toLowerCase()), R = m.p.map(p => String(p[1]).trim().toLowerCase());
  if (new Set(L).size !== L.length || new Set(R).size !== R.length) E(`${at}: duplicate items, so two pairings would be right`);
  m.p.forEach((p, j) => { if (!Array.isArray(p) || p.length !== 2 || !p[0] || !p[1]) E(`${at} pair ${j + 1}: must be ["left", "right"]`); else if (String(p[0]).length > 40 || String(p[1]).length > 48) W(`${at} pair ${j + 1}: long text; two columns on a phone are narrow`); });
});

const unlinked = [...codes].filter(c => !linked.has(c));
if (unlinked.length) W(`question-bank items with no linked concept: ${unlinked.join(', ')}`);
if (Q.length < 12) W(`only ${Q.length} concepts; arcade modes work best with 12+`);

warns.forEach(w => console.log('WARN ', w));
errors.forEach(e => console.log('ERROR', e));
const nth = units.reduce((s, u) => s + (u.theory || []).length, 0), extra = nth || (C.derive || []).length || (C.match || []).length ? `, ${nth} theory readings, ${(C.derive || []).length} derivations, ${(C.match || []).length} match sets` : '';
console.log(`\n${Q.length} concepts, ${units.length} units, ${codes.size} bank questions${extra}: ${errors.length} errors, ${warns.length} warnings`);
console.log(errors.length ? 'FAIL: fix the errors above, then run again.' : 'PASS');
process.exit(errors.length ? 1 : 0);
