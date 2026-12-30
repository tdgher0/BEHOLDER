// Tests a generated private review sheet without recording any actual approval.
// Run after pipeline review-sheet while at least one item is pending.
import {chromium} from 'playwright';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
const sheet=path.resolve(process.env.UNSEEN_REVIEW_SHEET||'../.unseen/review-sheet.html');
assert(fs.existsSync(sheet),'Generate a private review sheet first');
const b=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||undefined,args:['--no-sandbox','--disable-dev-shm-usage']});
try {
  const page=await b.newPage({acceptDownloads:true,viewport:{width:1050,height:900}});
  const outbound=[];
  page.on('request',r=>{if(/^https?:/.test(r.url()))outbound.push(r.url())});
  await page.goto(pathToFileURL(sheet).href);
  const cards=page.locator('article');assert(await cards.count()>0);
  assert.equal(await page.locator('input:checked').count(),0);
  assert(await page.locator('article img').first().evaluate(i=>i.complete&&i.naturalWidth>0));
  await page.getByRole('button',{name:'Prepare checked reviews as JSON'}).click();
  assert.match(await page.locator('#status').innerText(),/No images explicitly approved/);
  const first=cards.first();
  assert.match(await first.innerText(),/OCR:/);
  assert.match(await first.innerText(),/Duplicate triage:/);
  await first.locator('input').check();
  await page.getByRole('button',{name:'Prepare checked reviews as JSON'}).click();
  assert.match(await page.locator('#status').innerText(),/needs a description/);
  const alt='Synthetic browser test description, not an editorial approval.';
  await first.locator('textarea').fill(alt);
  await page.getByRole('button',{name:'Prepare checked reviews as JSON'}).click();
  const result=JSON.parse(await page.locator('#review-json').inputValue());
  assert.deepEqual(result.items,[{id:await first.getAttribute('data-id'),sha256:await first.getAttribute('data-sha'),alt}]);
  const link=await page.locator('#save').getAttribute('href');
  assert.deepEqual(JSON.parse(decodeURIComponent(link.split(',')[1])),result);
  assert.equal(outbound.length,0);
  console.log('PASS review sheet exact image, unchecked default, explicit selection, alt validation, exact JSON and save link, zero automatic network requests');
}finally{await b.close()}
