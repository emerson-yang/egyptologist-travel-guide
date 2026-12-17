// Only check reports built locally from the trusted template.
const { chromium } = require('playwright');
const { pathToFileURL } = require('node:url');
const assert = require('node:assert/strict');

(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROME_PATH});
  try {
    for (const width of [390, 1440]) {
      const page = await browser.newPage({viewport:{width, height:900}, offline:true});
      page.setDefaultTimeout(5000);
      const errors = [];
      page.on('pageerror', e => errors.push(e.message));
      await page.goto(pathToFileURL(process.argv[2]).href);
      await page.evaluate(() => Promise.all(Array.from(document.images, im => {
        im.loading = 'eager';
        return im.decode();
      })));
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth &&
        [...document.querySelectorAll('a[href^="#"]')].every(a => document.getElementById(a.hash.slice(1)))));
      assert(await page.evaluate(() => {
        const canvas = document.querySelector('#canvas').getBoundingClientRect();
        const isArabic = document.documentElement.lang.toLowerCase().split('-')[0] === 'ar';
        return (!isArabic || getComputedStyle(document.body).direction === 'rtl') &&
          [...document.querySelectorAll('.hot')].every(a => {
            const box = a.getBoundingClientRect();
            const expected = canvas.left + canvas.width * parseFloat(a.style.left) / 100;
            return Math.abs(expected - box.left) < 2 && box.right <= canvas.right + 1;
          });
      }));
      const count = await page.locator('article').count();
      assert(count && count === await page.locator('.hot').count());
      const size = () => page.locator('#canvas').evaluate(e => e.offsetWidth);
      const initial = await size();
      await page.click('#plus');
      assert(await size() > initial);
      await page.click('#reset');
      assert.equal(await size(), initial);
      await page.locator('.hot').first().evaluate(a => a.click());
      await page.click('#next');
      assert.equal(await page.evaluate(() => location.hash.slice(1)),
        await page.locator('article').nth(1 % count).getAttribute('id'));
      await page.locator('summary').first().click();
      assert.equal(await page.locator('details[open]').count(), 1);
      if (await page.locator('#language option').count() > 1) {
        const reports = await page.evaluate(() => JSON.parse(document.getElementById('translations').textContent));
        const hash = await page.evaluate(() => location.hash);
        for (const [i, r] of reports.entries()) {
          await page.selectOption('#language', String(i));
          assert.equal(await page.title(), r.data.title);
          assert.equal(await page.locator('html').getAttribute('dir'), r.dir);
          assert.equal(await page.locator('article .pair p').first().textContent(), r.data.regions[0].text);
          assert.equal(await page.locator('details[open]').count(), 1);
          assert.equal(await page.evaluate(() => location.hash), hash);
          assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
        }
        await page.selectOption('#language', '0');
      }
      assert.deepEqual(errors, []);
      await page.close();
      const plain = await browser.newPage({viewport:{width, height:900}, offline:true, javaScriptEnabled:false});
      await plain.goto(pathToFileURL(process.argv[2]).href);
      assert.equal(await plain.locator('article').count(), count);
      assert(await plain.locator('article .pair p').first().isVisible());
      assert(await plain.evaluate(() => [...document.images].every(im => im.naturalWidth > 0)));
      await plain.close();
    }
  } finally { await browser.close(); }
})().catch(err => {console.error(err); process.exitCode = 1;});
