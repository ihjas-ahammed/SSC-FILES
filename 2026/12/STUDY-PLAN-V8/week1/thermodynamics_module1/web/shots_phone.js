// Phone screenshots with the real web fonts: a reading top, a check, the practice flow and the image viewer.
// Run: NODE_PATH=~/.cache/review-html/node_modules node shots_phone.js [url] [outdir] [light|dark]
const {chromium} = require('playwright-core');
const path = require('path');
const fs = require('fs');
const URL = process.argv[2] || 'file://' + path.join(__dirname, 'reader', 'index.html');
const OUT = process.argv[3] || path.join(__dirname, 'build', 'phone-real');
const SCHEME = process.argv[4] || 'light';
fs.mkdirSync(OUT, {recursive: true});
(async () => {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome-stable',
    args: ['--no-sandbox', '--host-resolver-rules=MAP *.firebaseio.com 127.0.0.1']});
  const ctx = await browser.newContext({viewport: {width: 390, height: 844}, deviceScaleFactor: 2, isMobile: true, hasTouch: true, colorScheme: SCHEME});
  const page = await ctx.newPage();
  await page.goto(URL, {waitUntil: 'networkidle'});
  await page.evaluate(() => document.fonts.ready);
  const fonts = await page.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family));
  console.log('fonts loaded:', [...new Set(fonts)].join(', '));
  const shot = async (n) => { await page.waitForTimeout(350); await page.screenshot({path: path.join(OUT, `${SCHEME}-${n}.png`)}); };
  if (!(await page.locator('#thermo-1 .uh').isVisible())) await page.click('#part-0 .mh');
  await page.click('#thermo-1 .uh'); await shot('1-reading-top');
  const t1 = page.locator('#thermo-1 .tunit[data-t="1"]'); await t1.locator('.th').click();
  await page.locator('#thermo-1 .tunit[data-t="1"] .cue').first().scrollIntoViewIfNeeded(); await page.mouse.wheel(0, -60); await shot('2-cue');
  await page.locator('#thermo-1 .tunit[data-t="1"] .wg.check').first().scrollIntoViewIfNeeded(); await shot('3-check');
  await page.locator('#thermo-1 .tunit[data-t="1"] .cue .cimg').first().click(); await shot('4-image-viewer');
  await page.keyboard.press('Escape'); await page.mouse.click(10, 10).catch(() => {});
  const last = (await page.locator('#thermo-1 .tunit').count()) - 1;
  await page.locator(`#thermo-1 .tunit[data-t="${last}"] .th`).click();
  await page.locator(`#thermo-1 .tunit[data-t="${last}"] .frp`).first().scrollIntoViewIfNeeded(); await shot('5-practice');
  await page.locator(`#thermo-1 .tunit[data-t="${last}"] .evalbar`).scrollIntoViewIfNeeded(); await shot('6-evaluate');
  await browser.close();
})();
