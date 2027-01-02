// Phone screenshots (390 px) with the real web fonts: node shots_phone.js [outdir]. The cloud database is blocked at DNS level.
const {chromium} = require('playwright-core'), path = require('path'), fs = require('fs');
const OUT = process.argv[2] || path.join(__dirname, 'build', 'phone-shots'); fs.mkdirSync(OUT, {recursive: true});
(async () => {
  const b = await chromium.launch({executablePath: process.env.CHROME || ['/usr/bin/google-chrome-stable', '/opt/pw-browsers/chromium'].find(f => fs.existsSync(f)),
    args: ['--no-sandbox', '--host-resolver-rules=MAP *.firebaseio.com 127.0.0.1', ...(process.env.HTTPS_PROXY ? ['--proxy-server=' + process.env.HTTPS_PROXY, '--proxy-bypass-list=*.firebaseio.com'] : [])]});
  await Promise.all(['light', 'dark'].map(async scheme => {
    const c = await b.newContext({viewport: {width: 390, height: 844}, deviceScaleFactor: 2, isMobile: true, hasTouch: true, colorScheme: scheme});
    const p = await c.newPage(); await p.goto(process.argv[3] || 'file://' + path.join(__dirname, 'reader', 'index.html')); await p.waitForSelector('.mod');
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(1200);
    const fonts = await p.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/"/g, '')));
    const wide = [];
    for (let s = 1; s <= 4; s++) {
      const u = p.locator(`#w5d4-${s}`); if (!(await u.isVisible())) await p.locator('.mod .mh').first().click();
      if (!(await u.evaluate(e => e.classList.contains('open')))) await u.locator('.uh').click();
      for (let t = 0; t < 5; t++) {
        const tu = u.locator(`.tunit[data-t="${t}"]`); if (!(await tu.evaluate(e => e.classList.contains('open')))) await tu.locator('.th').click();
        await p.waitForTimeout(450);
        const w = await tu.evaluate(e => [...e.querySelectorAll('*')].filter(x => { const r = x.getBoundingClientRect(); return r.width && r.right > 391 && !x.closest('.tblwrap,.ex,mjx-container,svg') && !(x.parentElement && x.parentElement.closest('.ua span')); }).slice(0, 3).map(x => x.className + ' ' + Math.round(x.getBoundingClientRect().right)));
        if (w.length) wide.push(`s${s} t${t}: ${w.join(', ')}`);
        const small = await tu.evaluate(e => [...e.querySelectorAll('input,textarea,select')].filter(x => parseFloat(getComputedStyle(x).fontSize) < 16).length); if (small) wide.push(`s${s} t${t}: ${small} fields under 16px`);
        await tu.evaluate(e => window.scrollTo(0, e.getBoundingClientRect().top + scrollY - 60)); await p.waitForTimeout(250);
        if (t < 3 && (scheme === 'light' || t === 1)) await p.screenshot({path: path.join(OUT, `${scheme}-${s}-${t}.png`)});
      }
    }
    console.log(scheme, 'fonts:', [...new Set(fonts)].join(', '), '| problems:', wide.length ? wide.join('; ') : 'none');
  }));
  await b.close();
})().catch(e => { console.error(e.message); process.exit(1); });
