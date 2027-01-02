import assert from 'node:assert/strict';
import { makePage, ready, base, close, screenshot } from './smoke/setup.mjs';

const sizes = [[1440,900],[1024,768],[390,844],[360,640],[320,568],[568,320]];
try {
  const { page, external } = await makePage();
  await page.goto(base);
  const works = new Set();
  for (let i = 0; i < 12; i++) {
    await ready(page);
    const work = await page.locator('.caption em').innerText();
    works.add(work);
    if (!i) {
      assert.equal(work, 'Heart of the Andes');
      await page.locator('.image-matte').click();
      await page.getByLabel('Zoom into painting').click();
      assert(await page.getByLabel('Zoom out').isVisible());
      assert(await page.locator('.viewer .source').isVisible());
      await page.getByLabel('Close artwork').click();
    }
    for (const state of ['question', 'answer', 'story']) {
      if (state === 'answer') await page.locator('.option').first().click();
      if (state === 'story') await page.getByText('Read more').click();
      for (const [width, height] of sizes) {
        await page.setViewportSize({width, height});
        await page.evaluate(() => new Promise(resolve => requestAnimationFrame(resolve)));
        const fits = await page.evaluate(() => {
          const bounds = s => document.querySelector(s).getBoundingClientRect();
          return document.documentElement.scrollHeight <= innerHeight &&
            document.documentElement.scrollWidth <= innerWidth &&
            bounds('.panel').top >= bounds('main').top - 1 &&
            bounds('.image-matte img').height >= 85;
        });
        assert(fits, [work, state, width].join(' '));
        if (width === 390 && state === 'question') await screenshot(page, 'work-' + i);
        if (!i && width === 1440) await screenshot(page, 'opening-' + state);
      }
    }
    await page.locator('.reveal .primary').click();
  }
  await page.getByText('End of the tour').waitFor();
  assert.equal(works.size, 12);
  await page.getByText('Explore the collection').click();
  await ready(page);
  assert.equal(external.length, 0);
  console.log('PASS 12 guided works, 216 layouts, collection switch');
} finally {
  await close();
}
