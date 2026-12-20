// Phone layout probe: opens every reading and topic at 390 px and lists anything wider than the screen,
// the page's layout width, the zoom the browser had to apply, and the font size of form fields (iOS zooms
// into a field whose text is under 16 px). Run: NODE_PATH=~/.cache/review-html/node_modules node probe_phone.js [url]
const {chromium} = require('playwright-core');
const path = require('path');
const URL = process.argv[2] || 'file://' + path.join(__dirname, 'reader', 'index.html');
(async () => {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome-stable',
    args: ['--no-sandbox', '--host-resolver-rules=MAP *.firebaseio.com 127.0.0.1']});
  const ctx = await browser.newContext({viewport: {width: 390, height: 844}, deviceScaleFactor: 2, isMobile: true, hasTouch: true});
  const page = await ctx.newPage();
  await page.goto(URL, {waitUntil: 'load'});
  await page.waitForSelector('.mod');
  if (!(await page.locator('#thermo-1 .uh').isVisible())) await page.click('#part-0 .mh');
  const out = [];
  const n = await page.locator('.unit').count();
  for (let i = 1; i <= n; i++) {
    const sid = `thermo-${i}`;
    if (!(await page.locator(`#${sid}`).evaluate(e => e.classList.contains('open')))) { await page.click(`#${sid} .uh`); await page.waitForTimeout(200); }
    const nt = await page.locator(`#${sid} .tunit`).count();
    for (let t = 0; t < nt; t++) {
      const tu = page.locator(`#${sid} .tunit[data-t="${t}"]`);
      if (!(await tu.evaluate(e => e.classList.contains('open')))) { await tu.locator('.th').click(); await page.waitForTimeout(120); }
      const r = await page.evaluate(() => {
        const W = 390, bad = [];
        document.querySelectorAll('.unit.open .tunit.open *').forEach(e => {
          if (!e.getClientRects().length) return;
          const b = e.getBoundingClientRect();
          if (b.right <= W + 1 && b.left >= -1) return;
          for (let p = e.parentElement; p; p = p.parentElement) { const s = getComputedStyle(p); if (/auto|scroll|hidden/.test(s.overflowX) && p.getBoundingClientRect().right <= W + 1) return; }
          bad.push((e.className && e.className.baseVal === undefined ? e.className : e.tagName) + ' ' + Math.round(b.left) + '..' + Math.round(b.right));
        });
        return {sw: document.documentElement.scrollWidth, iw: window.innerWidth, vv: window.visualViewport.scale, bad: [...new Set(bad)].slice(0, 5)};
      });
      if (r.bad.length || r.sw > 392 || r.iw > 392) out.push(`${sid} t${t}: layout ${r.sw}/${r.iw}px scale ${r.vv} ${JSON.stringify(r.bad)}`);
    }
  }
  const fields = await page.evaluate(() => [...document.querySelectorAll('textarea,input,select')].filter(e => e.getClientRects().length)
    .map(e => e.tagName + ' ' + getComputedStyle(e).fontSize).filter(x => parseFloat(x.split(' ')[1]) < 16));
  console.log(out.length ? out.join('\n') : 'no element wider than the screen');
  console.log('fields under 16px:', [...new Set(fields)].join(', ') || 'none');
  await browser.close();
})();
