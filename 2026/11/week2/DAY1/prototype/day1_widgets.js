/* ══════════════════════════════════════════════════════════════════
   Week 2 · Day 1 — study tools added to the SSC-V7 engine
   drill (timed, endless) · divcheck · primetest · euclid · sorter ·
   keylab · elim (3×3 elimination, LU, det) · subspaces · spaced plan
   The runtime calls DAY1_WIDGETS(api) while it builds its WIDGETS table.
   ══════════════════════════════════════════════════════════════════ */
window.DAY1_WIDGETS = function (api) {
  const $ = api.$, $$ = api.$$;
  const rnd = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  const pick = a => a[Math.floor(Math.random() * a.length)];
  const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a; };
  const lcm = (a, b) => a / gcd(a, b) * b;
  const fmt = n => String(n);
  const best = key => (api.state.quiz || {})[key] || 0;
  const typeset = el => { if (window.SM && SM.typeset) SM.typeset(el); };

  /* ---------- question generators for the timed drill ---------- */
  const GEN = {
    divis() {
      const d = pick([2, 3, 4, 5, 6, 8, 9, 11, 12, 25]);
      let n = rnd(1000, 99999);
      if (Math.random() < .5) n = n - (n % d) + (n % d === 0 ? 0 : d);   // about half are divisible
      const yes = n % d === 0;
      return { q: `Is <b>${n}</b> divisible by <b>${d}</b>?`, choices: ['yes', 'no'], a: yes ? 'yes' : 'no',
        why: `${n} = ${d} × ${Math.floor(n / d)} + ${n % d}` };
    },
    mult() {
      const t = pick(['99', '999', '11', '101', '25', '125', 'sq5', 'near']);
      if (t === '99' || t === '999') { const x = rnd(120, 9999), m = +t; return { q: `${x} × ${m} = ?`, a: x * m, why: `${x}${t === '99' ? '00' : '000'} − ${x}` }; }
      if (t === '11' || t === '101') { const x = rnd(120, 9999), m = +t; return { q: `${x} × ${m} = ?`, a: x * m, why: `${x}${t === '11' ? '0' : '00'} + ${x}` }; }
      if (t === '25') { const x = rnd(12, 999) * 4 + rnd(0, 3); return { q: `${x} × 25 = ?`, a: x * 25, why: `${x}00 ÷ 4` }; }
      if (t === '125') { const x = rnd(12, 999) * 8; return { q: `${x} × 125 = ?`, a: x * 125, why: `${x}000 ÷ 8` }; }
      if (t === 'sq5') { const A = rnd(1, 19); return { q: `${A}5² = ?`, a: (A * 10 + 5) ** 2, why: `${A}×${A + 1} = ${A * (A + 1)}, then write 25` }; }
      const base = pick([100, 1000]), y = rnd(1, 9) * pick([1, -1]), x = base + y;
      return { q: `${x}² = ?`, a: x * x, why: `(${x}+${-y})(${x}−${-y}) + ${y * y} = ${(x - y) * (x + y)} + ${y * y}` };
    },
    rem() {
      const t = pick(['div', 'succ', 'count']);
      if (t === 'div') { const d = rnd(13, 97), q = rnd(20, 400), r = rnd(1, d - 1); return { q: `Divisor ${d}, quotient ${q}, remainder ${r}. Dividend = ?`, a: d * q + r, why: `${d}×${q} + ${r}` }; }
      if (t === 'succ') { const d1 = pick([4, 5, 7, 9, 10]), d2 = pick([3, 6, 8, 11]), r1 = rnd(1, d1 - 1), r2 = rnd(1, d2 - 1);
        return { q: `A number divided by ${d1} then by ${d2} leaves ${r1} and ${r2}. Remainder when divided by ${d1 * d2}?`, a: d1 * r2 + r1, why: `d₁r₂ + r₁ = ${d1}×${r2} + ${r1}` }; }
      const n = rnd(150, 999), d = pick([7, 12, 13, 15, 17, 35]); return { q: `How many numbers from 1 to ${n} are divisible by ${d}?`, a: Math.floor(n / d), why: `${n} = ${Math.floor(n / d)}×${d} + ${n % d}` };
    },
    hcf() {
      const t = pick(['h', 'l', 'prod', 'h', 'l']);
      const g = pick([2, 3, 4, 5, 6, 7, 8, 9, 12, 14, 15]); let p = rnd(2, 13), q = rnd(2, 13); while (gcd(p, q) !== 1 || p === q) q = rnd(2, 13);
      const a = g * p, b = g * q;
      if (t === 'h') return { q: `HCF of ${a} and ${b} = ?`, a: gcd(a, b), why: `${a} = ${g}×${p}, ${b} = ${g}×${q}` };
      if (t === 'l') return { q: `LCM of ${a} and ${b} = ?`, a: lcm(a, b), why: `HCF ${gcd(a, b)}; ${a}×${b}/${gcd(a, b)}` };
      return { q: `HCF = ${g}, LCM = ${lcm(a, b)}, one number = ${a}. Other number = ?`, a: b, why: `HCF×LCM/first = ${g}×${lcm(a, b)}/${a}` };
    },
    hcfword() {
      const t = pick(['least', 'great', 'same']);
      if (t === 'least') { const xs = pick([[12, 16, 18], [36, 48, 64], [9, 10, 15], [16, 18, 20], [6, 9, 15], [8, 12, 20]]), r = rnd(1, Math.min(...xs) - 1);
        const L = xs.reduce(lcm); return { q: `Least number which leaves remainder ${r} when divided by ${xs.join(', ')}?`, a: L + r, why: `LCM ${L} + ${r}` }; }
      if (t === 'great') { const g = pick([12, 17, 23, 29, 31]), r = rnd(1, 9); const xs = [rnd(3, 30), rnd(31, 60)].map(m => g * m + r);
        return { q: `Greatest number that divides ${xs[0]} and ${xs[1]} leaving remainder ${r} in each case?`, a: gcd(xs[0] - r, xs[1] - r), why: `HCF(${xs[0] - r}, ${xs[1] - r})` }; }
      const xs = pick([[36, 48, 64], [9, 10, 15], [12, 15, 20]]), k = rnd(2, Math.min(...xs) - 1); const L = xs.reduce(lcm);
      return { q: `Least number which, divided by ${xs.join(', ')}, leaves remainders ${xs.map(x => x - k).join(', ')}?`, a: L - k, why: `each divisor − remainder = ${k}; LCM ${L} − ${k}` };
    },
    mixed() { return GEN[pick(['divis', 'mult', 'rem', 'hcf', 'hcfword'])](); }
  };

  /* ---------- timed drill: answer as many as you can in the time ---------- */
  function drill(box, d, key) {
    const secs = d.secs || 60;
    const u = api.shell(box, 'Speed drill · ' + secs + ' s', d.title,
      `<div class="dr"><div class="dr-top"><span class="dr-t">${secs}s</span><span class="dr-s">score 0</span><span class="dr-b">best ${best(key)}</span></div>
       <div class="dr-q">Press <b>Start</b>. Answer fast; Enter submits. A wrong answer shows the short-cut.</div>
       <div class="dr-in"></div><div class="dr-fb"></div></div>`,
      `<button class="btn primary" data-a="go">Start</button><span class="msg">${d.brief || 'Fresh random questions every round.'}</span>`);
    let cur = null, score = 0, tries = 0, left = 0, timer = null;
    const q = $('.dr-q', u.b), inp = $('.dr-in', u.b), fb = $('.dr-fb', u.b);
    const next = () => {
      cur = GEN[d.gen]();
      q.innerHTML = cur.q;
      if (cur.choices) inp.innerHTML = cur.choices.map(c => `<button class="btn dr-c" data-c="${c}">${c}</button>`).join('');
      else { inp.innerHTML = '<input class="dr-ans" inputmode="numeric" autocomplete="off" aria-label="answer"><button class="btn" data-c="?">Enter</button>'; $('input', inp).focus(); }
    };
    const answer = v => {
      if (!cur || !timer) return;
      tries++;
      const ok = String(v).trim().replace(/[ ,]/g, '') === String(cur.a);
      if (ok) { score++; fb.innerHTML = '<b class="good">✓</b>'; }
      else fb.innerHTML = `<b class="badc">✗ ${cur.a}</b> <span class="mini">${cur.why}</span>`;
      $('.dr-s', u.b).textContent = 'score ' + score;
      next();
    };
    const stop = () => {
      clearInterval(timer); timer = null; inp.innerHTML = '';
      const acc = tries ? Math.round(100 * score / tries) : 0;
      q.innerHTML = `Time. <b>${score}</b> right of ${tries} (${acc}%).`;
      if (score > best(key)) { api.record(key, score); $('.dr-b', u.b).textContent = 'best ' + score; fb.innerHTML = '<b class="good">New best.</b> Beat it tomorrow.'; }
      $('[data-a="go"]', u.f).textContent = 'Again';
    };
    inp.addEventListener('click', e => { const b = e.target.closest('[data-c]'); if (!b) return; answer(b.dataset.c === '?' ? $('input', inp).value : b.dataset.c); });
    inp.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.matches('input')) { e.preventDefault(); answer(e.target.value); } });
    u.f.addEventListener('click', e => {
      if (!e.target.closest('[data-a="go"]')) return;
      clearInterval(timer); score = 0; tries = 0; left = secs; fb.innerHTML = '';
      $('.dr-s', u.b).textContent = 'score 0'; $('.dr-t', u.b).textContent = left + 's';
      timer = setInterval(() => { left--; $('.dr-t', u.b).textContent = left + 's'; if (left <= 0) stop(); }, 1000);
      next();
    });
  }

  /* ---------- divisibility checker: every rule, worked on the number ---------- */
  function divcheck(box, d, key) {
    const u = api.shell(box, 'Divisibility checker', d.title || 'Type any number',
      `<div class="tool-in"><input class="tl-n" inputmode="numeric" value="${d.start || 738969}" aria-label="number"><button class="btn primary" data-a="go">Test</button></div><div class="tl-out"></div>`, false);
    const run = () => {
      const s = $('.tl-n', u.b).value.replace(/\D/g, ''); if (!s) return;
      const n = BigInt(s), dg = s.split('').map(Number), sum = dg.reduce((a, b) => a + b, 0);
      const last = k => s.slice(-k).replace(/^0+(?=\d)/, '');
      const odd = dg.slice().reverse().filter((_, i) => i % 2 === 0).reduce((a, b) => a + b, 0);
      const even = dg.slice().reverse().filter((_, i) => i % 2 === 1).reduce((a, b) => a + b, 0);
      let r7 = s, steps7 = [];
      while (r7.length > 2 && steps7.length < 6) { const head = BigInt(r7.slice(0, -1)), u7 = BigInt(r7.slice(-1)); const nx = head - 2n * u7; steps7.push(`${head} − 2×${u7} = ${nx}`); r7 = (nx < 0n ? -nx : nx).toString(); }
      const rows = [
        [2, `unit digit ${dg[dg.length - 1]}`],
        [3, `digit sum ${sum}`],
        [4, `last two digits ${last(2)}`],
        [5, `unit digit ${dg[dg.length - 1]}`],
        [6, `even and digit sum ${sum}`],
        [7, steps7.length ? steps7.join(' → ') : `${s} itself`],
        [8, `last three digits ${last(3)}`],
        [9, `digit sum ${sum}`],
        [10, `unit digit ${dg[dg.length - 1]}`],
        [11, `odd places (from the right) ${odd}, even places ${even}, difference ${odd - even}`],
        [12, 'divisible by 3 and by 4'],
        [25, `last two digits ${last(2)}`],
        [125, `last three digits ${last(3)}`]
      ];
      $('.tl-out', u.b).innerHTML = '<div class="tl-grid">' + rows.map(([k, w]) => {
        const ok = n % BigInt(k) === 0n;
        return `<div class="tl-row ${ok ? 'ok' : 'no'}"><b>÷${k}</b><span>${w}</span><i>${ok ? 'yes' : 'no, rem ' + (n % BigInt(k))}</i></div>`;
      }).join('') + '</div>';
    };
    u.b.addEventListener('click', e => { if (e.target.closest('[data-a="go"]')) run(); });
    u.b.addEventListener('keydown', e => { if (e.key === 'Enter') run(); });
    run();
  }

  /* ---------- prime test by the √n rule ---------- */
  function primetest(box, d) {
    const u = api.shell(box, 'Prime test', d.title || 'Is it prime?',
      `<div class="tool-in"><input class="tl-n" inputmode="numeric" value="${d.start || 571}" aria-label="number"><button class="btn primary" data-a="go">Test</button></div><div class="tl-out"></div>`, false);
    const run = () => {
      const n = parseInt($('.tl-n', u.b).value, 10); const out = $('.tl-out', u.b);
      if (!(n > 1) || n > 1e9) { out.innerHTML = '<p class="mini">Enter a whole number from 2 to 1 000 000 000.</p>'; return; }
      let k = 1; while (k * k <= n) k++;
      const ps = []; for (let p = 2; p < k; p++) { let isP = true; for (let q = 2; q * q <= p; q++) if (p % q === 0) { isP = false; break; } if (isP) ps.push(p); }
      const hit = ps.find(p => n % p === 0);
      out.innerHTML = `<ol class="tl-steps"><li>Least \\(k\\) with \\(k^2>${n}\\): \\(k=${k}\\) because \\(${k - 1}^2=${(k - 1) ** 2}\\le ${n}<${k * k}=${k}^2\\).</li>
        <li>Primes below ${k}: ${ps.slice(0, 40).join(', ')}${ps.length > 40 ? ', … (' + ps.length + ' primes)' : ''}.</li>
        <li>${hit ? `${n} = ${hit} × ${n / hit}, so <b>${n} is not prime</b>.` : `None divides ${n}, so <b>${n} is prime</b>.`}</li></ol>`;
      typeset(out);
    };
    u.b.addEventListener('click', e => { if (e.target.closest('[data-a="go"]')) run(); });
    u.b.addEventListener('keydown', e => { if (e.key === 'Enter') run(); });
    run();
  }

  /* ---------- Euclid's division ladder ---------- */
  function euclid(box, d) {
    const u = api.shell(box, 'Division method, step by step', d.title || 'HCF by repeated division',
      `<div class="tool-in"><input class="tl-a" inputmode="numeric" value="${(d.start || [3556, 3444])[0]}" aria-label="first number"><input class="tl-b" inputmode="numeric" value="${(d.start || [3556, 3444])[1]}" aria-label="second number"><input class="tl-c" inputmode="numeric" placeholder="third (optional)" value="${(d.start || [])[2] || ''}" aria-label="third number"><button class="btn primary" data-a="go">Show steps</button></div><div class="tl-out"></div>`, false);
    const ladder = (a, b) => { if (a < b) [a, b] = [b, a]; const rows = []; while (b) { rows.push(`${a} = ${b} × ${Math.floor(a / b)} + <b>${a % b}</b>`); [a, b] = [b, a % b]; } return { g: a, rows }; };
    const run = () => {
      const a = parseInt($('.tl-a', u.b).value, 10), b = parseInt($('.tl-b', u.b).value, 10), c = parseInt($('.tl-c', u.b).value, 10);
      const out = $('.tl-out', u.b);
      if (!(a > 0 && b > 0) || a > 1e12 || b > 1e12) { out.innerHTML = '<p class="mini">Enter two positive whole numbers.</p>'; return; }
      const s1 = ladder(a, b); let html = `<div class="tl-lad"><div class="mini">HCF(${a}, ${b}): divide, then divide the divisor by the remainder until the remainder is 0.</div>${s1.rows.map(r => `<div>${r}</div>`).join('')}<div>HCF = last divisor = <b>${s1.g}</b></div></div>`;
      let g = s1.g, L = lcm(a, b);
      if (c > 0) { const s2 = ladder(s1.g, c); g = s2.g; L = lcm(L, c); html += `<div class="tl-lad"><div class="mini">Then HCF(${s1.g}, ${c}):</div>${s2.rows.map(r => `<div>${r}</div>`).join('')}<div>HCF of all three = <b>${g}</b></div></div>`; }
      html += `<p class="tl-sum">HCF = <b>${g}</b> · LCM = <b>${L}</b>${c > 0 ? '' : ` · check: HCF × LCM = ${g * L} = ${a} × ${b}`}</p>`;
      out.innerHTML = html;
    };
    u.b.addEventListener('click', e => { if (e.target.closest('[data-a="go"]')) run(); });
    u.b.addEventListener('keydown', e => { if (e.key === 'Enter') run(); });
    run();
  }

  /* ---------- sorter: put each item in its category (interleaved recognition) ---------- */
  function sorter(box, d, key) {
    const items = api.shuffle(d.items.map((x, i) => ({ t: x[0], c: x[1], i })), api.hash(key));
    const u = api.shell(box, 'Sort · ' + items.length + ' items', d.title,
      `<p class="mini" style="margin:0 0 .5rem">${d.brief || 'Choose the category for each item, then check.'}</p><div class="so">` +
      items.map(x => `<div class="so-row" data-i="${x.i}"><div class="so-t">${x.t}</div><div class="so-c">${d.cats.map((c, j) => `<button class="so-b" data-j="${j}">${c}</button>`).join('')}</div><div class="so-w" hidden></div></div>`).join('') + '</div>',
      '<button class="btn primary" data-a="check">Check</button><button class="btn" data-a="reset">Reset</button><span class="msg"></span>');
    const choice = {};
    u.b.addEventListener('click', e => { const b = e.target.closest('.so-b'); if (!b) return; const row = b.closest('.so-row');
      if (row.classList.contains('ok')) return;
      $$('.so-b', row).forEach(x => x.classList.toggle('sel', x === b)); choice[row.dataset.i] = +b.dataset.j; row.classList.remove('no'); });
    u.f.addEventListener('click', e => { const a = e.target.closest('[data-a]'); if (!a) return;
      if (a.dataset.a === 'reset') { for (const k in choice) delete choice[k]; $$('.so-row', u.b).forEach(r => { r.classList.remove('ok', 'no'); $$('.so-b', r).forEach(x => x.classList.remove('sel')); $('.so-w', r).hidden = true; }); $('.msg', u.f).textContent = ''; return; }
      let n = 0; $$('.so-row', u.b).forEach(r => { const it = d.items[+r.dataset.i], c = choice[r.dataset.i]; if (c === undefined) return;
        const ok = c === it[1]; r.classList.toggle('ok', ok); r.classList.toggle('no', !ok); if (ok) n++;
        const w = $('.so-w', r); if (it[2]) { w.innerHTML = (ok ? '' : `<b>${d.cats[it[1]]}</b> — `) + it[2]; w.hidden = false; } });
      $('.msg', u.f).innerHTML = `<b class="${n === d.items.length ? 'good' : ''}">${n}/${d.items.length}</b> correct`;
      if (n > best(key)) api.record(key, n); typeset(u.b); });
  }

  /* ---------- key lab: test attribute sets against the rows ---------- */
  function keylab(box, d, key) {
    const cols = d.cols, rows = d.rows.map(r => r.slice());
    const u = api.shell(box, 'Key lab', d.title,
      `<p class="mini" style="margin:0 0 .5rem">Tick attributes to form a set \\(K\\). The lab checks the rows: no two rows may agree on all of \\(K\\). Then add the extra row and test again — a key must hold for <i>every</i> possible row, not only today's.</p>
       <div class="kl-cols">${cols.map((c, j) => `<label><input type="checkbox" data-j="${j}"> ${c}</label>`).join('')}</div>
       <div class="kl-verdict"></div><div class="kl-tab"></div><p class="kl-note mini" hidden></p>`,
      `<button class="btn" data-a="add">Add row: ${d.extra.join(' · ')}</button>`);
    let added = false;
    const isSuper = set => { if (!set.length) return false; const seen = new Set(); for (const r of rows) { const k = set.map(j => r[j]).join('\u0001'); if (seen.has(k)) return false; seen.add(k); } return true; };
    const paint = () => {
      const set = $$('.kl-cols input', u.b).filter(x => x.checked).map(x => +x.dataset.j);
      const sup = isSuper(set);
      const minimal = sup && set.every(j => !isSuper(set.filter(x => x !== j)));
      const name = set.length ? '{' + set.map(j => cols[j]).join(', ') + '}' : '{ }';
      $('.kl-verdict', u.b).innerHTML = !set.length ? '<span class="mini">Tick at least one attribute.</span>' :
        `<b>${name}</b>: ${sup ? '<span class="good">superkey on these rows</span>' : '<span class="badc">not a superkey — two rows agree</span>'}${sup ? (minimal ? ' · <span class="good">minimal → candidate key</span>' : ' · not minimal (drop an attribute and it still works)') : ''}`;
      const dup = new Map(); rows.forEach((r, i) => { const k = set.map(j => r[j]).join('\u0001'); dup.set(k, (dup.get(k) || []).concat(i)); });
      const bad = new Set(); if (set.length) dup.forEach(v => { if (v.length > 1) v.forEach(i => bad.add(i)); });
      $('.kl-tab', u.b).innerHTML = `<table class="kl"><tr>${cols.map((c, j) => `<th class="${set.includes(j) ? 'on' : ''}">${c}</th>`).join('')}</tr>` +
        rows.map((r, i) => `<tr class="${bad.has(i) ? 'clash' : ''}${added && i === rows.length - 1 ? ' new' : ''}">${r.map((v, j) => `<td class="${set.includes(j) ? 'on' : ''}">${v}</td>`).join('')}</tr>`).join('') + '</table>';
      typeset($('.kl-verdict', u.b));
    };
    u.b.addEventListener('change', paint);
    u.f.addEventListener('click', e => { const a = e.target.closest('[data-a="add"]'); if (!a) return;
      if (!added) { rows.push(d.extra.slice()); added = true; a.textContent = 'Remove the extra row'; const nt = $('.kl-note', u.b); nt.innerHTML = d.extraNote || ''; nt.hidden = !d.extraNote; }
      else { rows.pop(); added = false; a.textContent = 'Add row: ' + d.extra.join(' · '); $('.kl-note', u.b).hidden = true; }
      paint(); if (!(api.state.quiz || {})[key]) api.record(key, 1); });
    paint(); typeset(u.b);
  }

  /* ---------- exact fractions for elimination ---------- */
  const F = (n, d = 1) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d) || 1; return { n: n / g, d: d / g }; };
  const fsub = (a, b) => F(a.n * b.d - b.n * a.d, a.d * b.d), fmul = (a, b) => F(a.n * b.n, a.d * b.d), fdiv = (a, b) => F(a.n * b.d, a.d * b.n);
  const ftex = a => a.d === 1 ? String(a.n) : (a.n < 0 ? '-' : '') + `\\tfrac{${Math.abs(a.n)}}{${a.d}}`;
  const mtex = M => '\\begin{bmatrix}' + M.map(r => r.map(ftex).join(' & ')).join('\\\\') + '\\end{bmatrix}';

  /* ---------- elimination stepper: A → U, multipliers into L, det = product of pivots ---------- */
  function elim(box, d, key) {
    const start = d.start || [[2, 1, 0], [1, 2, 1], [0, 1, 2]];
    const u = api.shell(box, 'Elimination · A = LU', d.title || 'Your own 3 × 3 matrix',
      `<div class="el-in">${start.map((r, i) => r.map((v, j) => `<input data-i="${i}" data-j="${j}" value="${v}" inputmode="numeric" aria-label="a${i + 1}${j + 1}">`).join('')).join('')}</div>
       <div class="tl-out el-out"></div>`,
      '<button class="btn primary" data-a="go">Eliminate</button><button class="btn" data-a="step">Next step</button><span class="msg">Whole numbers only; no row exchanges are made.</span>');
    let steps = [], shown = 0;
    const build = () => {
      const A = [0, 1, 2].map(i => [0, 1, 2].map(j => F(parseInt($(`input[data-i="${i}"][data-j="${j}"]`, u.b).value, 10) || 0)));
      const U = A.map(r => r.slice()), Lm = [[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)]];
      steps = [`\\(A=${mtex(A)}\\)`];
      for (let k = 0; k < 3; k++) {
        if (U[k][k].n === 0) { steps.push(`Pivot ${k + 1} is zero. Elimination needs a row exchange here (\\(PA=LU\\)), so this stepper stops. ${k < 2 ? '' : 'A is singular: det A = 0.'}`); return; }
        for (let i = k + 1; i < 3; i++) {
          const l = fdiv(U[i][k], U[k][k]); if (l.n === 0) { steps.push(`\\(\\ell_{${i + 1}${k + 1}}=0\\): entry \\((${i + 1},${k + 1})\\) is already zero.`); continue; }
          Lm[i][k] = l; for (let j = 0; j < 3; j++) U[i][j] = fsub(U[i][j], fmul(l, U[k][j]));
          steps.push(`Row ${i + 1} − \\(${ftex(l)}\\) × row ${k + 1} \\(\\;(\\ell_{${i + 1}${k + 1}}=${ftex(l)})\\): \\(${mtex(U)}\\)`);
        }
      }
      const det = fmul(fmul(U[0][0], U[1][1]), U[2][2]);
      steps.push(`\\(L=${mtex(Lm)},\\quad U=${mtex(U)}\\)`);
      steps.push(`Pivots \\(${ftex(U[0][0])},\\ ${ftex(U[1][1])},\\ ${ftex(U[2][2])}\\), so \\(\\det A = ${ftex(U[0][0])}\\cdot${ftex(U[1][1])}\\cdot${ftex(U[2][2])} = ${ftex(det)}\\)${det.n === 0 ? ' — A is not invertible.' : '.'}`);
    };
    const paint = () => { const out = $('.el-out', u.b); out.innerHTML = '<ol class="tl-steps">' + steps.slice(0, shown).map(s => `<li>${s}</li>`).join('') + '</ol>'; typeset(out); };
    u.f.addEventListener('click', e => { const a = e.target.closest('[data-a]'); if (!a) return;
      if (a.dataset.a === 'go') { build(); shown = steps.length; }
      else { if (!steps.length || shown >= steps.length) { build(); shown = 1; } else shown++; }
      paint(); if (!(api.state.quiz || {})[key]) api.record(key, 1); });
    u.b.addEventListener('input', () => { steps = []; shown = 0; });
  }

  /* ---------- four subspaces: m, n, r → dimensions ---------- */
  function subspaces(box, d, key) {
    const u = api.shell(box, 'Four subspaces', d.title || 'Dimensions from m, n, r',
      `<div class="tool-in"><label>m <input class="ss-m" inputmode="numeric" value="3"></label><label>n <input class="ss-n" inputmode="numeric" value="4"></label><label>r <input class="ss-r" inputmode="numeric" value="2"></label></div><div class="tl-out ss-out"></div>`, false);
    const run = () => {
      const m = +$('.ss-m', u.b).value, n = +$('.ss-n', u.b).value, r = +$('.ss-r', u.b).value, out = $('.ss-out', u.b);
      if (!(m > 0 && n > 0 && r >= 0) || r > Math.min(m, n)) { out.innerHTML = `<p class="badc">The rank cannot be more than min(m, n) = ${Math.min(m, n) || '?'}.</p>`; return; }
      out.innerHTML = `<div class="ss-grid">
        <div><b>row space</b> \\(C(A^T)\\subset\\mathbb R^{${n}}\\)<span>dim ${r}</span></div>
        <div><b>column space</b> \\(C(A)\\subset\\mathbb R^{${m}}\\)<span>dim ${r}</span></div>
        <div><b>nullspace</b> \\(N(A)\\subset\\mathbb R^{${n}}\\)<span>dim ${n - r}</span></div>
        <div><b>left nullspace</b> \\(N(A^T)\\subset\\mathbb R^{${m}}\\)<span>dim ${m - r}</span></div></div>
        <p class="mini">\\(${r}+${n - r}=${n}=n\\) and \\(${r}+${m - r}=${m}=m\\). ${n - r} free variable${n - r === 1 ? '' : 's'}; ${m - r} zero row${m - r === 1 ? '' : 's'} in \\(R\\).
        ${r === n ? 'Full column rank: \\(Ax=b\\) has 0 or 1 solution.' : ''} ${r === m ? 'Full row rank: \\(Ax=b\\) always has a solution.' : ''}</p>`;
      typeset(out);
    };
    u.b.addEventListener('input', run); run();
  }

  /* ---------- spacing plan: review Day 2, Day 4, Day 8 ---------- */
  function spaced(box, d, key) {
    const st = api.state; st.spaced = st.spaced || {};
    const rec = st.spaced[key] || (st.spaced[key] = { start: new Date().toISOString().slice(0, 10), done: {} });
    const gaps = d.gaps || [1, 3, 7];
    const day = k => { const t = new Date(rec.start + 'T00:00:00'); t.setDate(t.getDate() + k); return t; };
    const today = new Date(); today.setHours(0, 0, 0, 0);
    const u = api.shell(box, 'Spacing plan', d.title,
      `<p class="mini" style="margin:0 0 .5rem">Started ${rec.start}. Each review: do the flashcards and the end-of-section test from memory first, then re-read only what you missed.</p>
       <table class="sp"><tr><th>topic</th>${gaps.map(g => `<th>${day(g).toLocaleDateString(undefined, { weekday: 'short', day: 'numeric', month: 'short' })}<small>+${g} day${g > 1 ? 's' : ''}</small></th>`).join('')}</tr>` +
      d.topics.map((t, i) => `<tr><td>${t}</td>${gaps.map(g => { const id = i + '_' + g, due = day(g) <= today; return `<td><label class="${rec.done[id] ? 'done' : due ? 'due' : ''}"><input type="checkbox" data-id="${id}" ${rec.done[id] ? 'checked' : ''}> ${rec.done[id] ? 'done' : due ? 'due' : 'later'}</label></td>`; }).join('')}</tr>`).join('') + '</table>', false);
    u.b.addEventListener('change', e => { const c = e.target.closest('input[data-id]'); if (!c) return; rec.done[c.dataset.id] = c.checked;
      const lab = c.parentElement; lab.className = c.checked ? 'done' : ''; lab.lastChild.textContent = c.checked ? ' done' : ' open';
      api.persist(); const n = Object.values(rec.done).filter(Boolean).length; if (n > best(key)) api.record(key, n); });
  }

  return { drill, divcheck, primetest, euclid, sorter, keylab, elim, subspaces, spaced };
};

/* MathJax for prose: typeset any new content that carries \( … \) or \[ … \].
   The derivation player (.dv) renders its own maths, so it is skipped. */
(function () {
  let queue = new Set(), t = null;
  const flush = () => {
    t = null; let els = [...queue].filter(e => e.isConnected); queue = new Set();
    els = els.filter(e => !els.some(o => o !== e && o.contains(e)));   // no nested containers
    if (!els.length) return;
    const go = () => { if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise(els).catch(() => {}); };
    if (window.__mjReady) go(); else (window.__mjQueue = window.__mjQueue || []).push(go);
  };
  const want = n => n.nodeType === 1 && !n.closest('.dv, mjx-container, .ex, script, style, textarea') && /\\\(|\\\[/.test(n.textContent);
  new MutationObserver(ms => {
    ms.forEach(m => m.addedNodes.forEach(n => { const e = n.nodeType === 1 ? n : n.parentElement; if (e && want(e)) queue.add(e); }));
    if (queue.size && !t) t = setTimeout(flush, 40);
  }).observe(document.documentElement, { childList: true, subtree: true });
})();
