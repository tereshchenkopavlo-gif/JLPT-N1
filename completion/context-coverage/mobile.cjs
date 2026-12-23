const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const {pathToFileURL} = require('node:url');
(async () => {
  const browser = await chromium.launch();
  try {
    for (const width of [360, 390, 412]) {
      const page = await browser.newPage({viewport: {width, height: 800}, isMobile: true, hasTouch: true});
      const errors = [];
      page.on('pageerror', error => errors.push(error.message));
      await page.goto(pathToFileURL(process.argv[2]).href);
      const tab = page.locator('[data-view=session]');
      assert.equal(await tab.textContent(), '学習・復習');
      await tab.click();
      assert(await tab.evaluate(el => el.classList.contains('active') && el.scrollWidth <= el.clientWidth));
      assert(await page.locator('#view-session').evaluate(el => el.classList.contains('active')));
      await page.locator('[data-view=home]').click();
      assert(await page.locator('#btnStartSession').isVisible());
      assert.equal(await page.locator('#btnStartSession').textContent(), '学習・復習を始める');
      await page.locator('#btnStartSession').click();
      await page.locator('#teachBody').waitFor({state: 'visible', timeout: 10000});
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      assert.deepEqual(errors, []);
      console.log(width, 'passed');
      await page.close();
    }
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
