import assert from 'node:assert/strict';

export async function mobile({ makePage, base, ready, screenshot }) {
  const {page,external}=await makePage();
  await page.goto(base);await ready(page);
  const first=await page.locator('.image-matte img').getAttribute('src');assert(await page.locator('.image-matte img').evaluate(i=>i.complete&&i.naturalWidth>0));
  await screenshot(page,'mobile-question');
  await page.keyboard.press('1');await page.locator('.reveal').waitFor();assert.equal(await page.locator('.option').count(),0);assert(await page.locator('.reveal h2').innerText());
  assert.match(await page.locator('.counter').innerText(),/1 discovered/);await screenshot(page,'mobile-reveal');
  await page.getByRole('button',{name:'Next discovery'}).click();await page.waitForFunction(old=>document.querySelector('.image-matte img')?.getAttribute('src')!==old,first);
  assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await page.reload();await ready(page);assert.match(await page.locator('.counter').innerText(),/1 discovered/);assert.notEqual(await page.locator('.image-matte img').getAttribute('src'),first);
  let old=await page.locator('.image-matte img').getAttribute('src');await page.getByRole('button',{name:'Skip image'}).click();await page.waitForFunction(old=>document.querySelector('.image-matte img')?.getAttribute('src')!==old,old);assert.match(await page.locator('.counter').innerText(),/1 discovered/);assert.equal(external.length,0);await page.close();
  console.log('PASS mobile answer/reveal/lock/next/reload/skip/viewport/no external requests');
}
