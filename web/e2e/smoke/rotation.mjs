import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

export async function rotation({ makePage, base, ready, manifest, dist }) {
  // Simulate a refreshed/rotating snapshot with two real verified records.
  const {page:rolling}=await makePage();
  const [one,two]=JSON.parse(fs.readFileSync(path.join(dist,'content',manifest.packs[0].path),'utf8'));
  function snapshot(records,n){const body=JSON.stringify(records)+'\n';const file='packs/rotation-'+n+'.json';return {body,file,meta:{schema_version:1,content_version:'test-'+n,generated_at:manifest.generated_at,removed_ids:[],packs:[{path:file,count:records.length,checksum:createHash('sha256').update(body).digest('hex'),ids:records.map(x=>x.id),image_hashes:records.map(x=>x.image.sha256)}]}}}
  const a=snapshot([one],1),z=snapshot([one,two],2);let phase=a;
  await rolling.route('**/content/manifest.json',route=>route.fulfill({status:200,contentType:'application/json',body:JSON.stringify(phase.meta)}));
  await rolling.route('**/content/packs/rotation-*.json',route=>route.fulfill({status:200,contentType:'application/json',body:route.request().url().endsWith(a.file)?a.body:z.body}));
  await rolling.goto(base);await ready(rolling);assert.match(await rolling.locator('.image-matte img').getAttribute('src'),new RegExp(one.image.sha256));
  await rolling.locator('.option').first().click();await rolling.locator('.reveal').waitFor();await rolling.getByRole('button',{name:'Next discovery'}).click();
  await rolling.getByRole('button',{name:'Check for new discoveries'}).waitFor();phase=z;
  await rolling.getByRole('button',{name:'Check for new discoveries'}).click();await ready(rolling);assert.match(await rolling.locator('.image-matte img').getAttribute('src'),new RegExp(two.image.sha256));
  assert.match(await rolling.locator('.counter').innerText(),/1 discovered/);
  await rolling.getByRole('button',{name:'Skip image'}).click();await rolling.getByRole('button',{name:'Check for new discoveries'}).waitFor();
  await rolling.reload();await rolling.getByRole('button',{name:'Check for new discoveries'}).waitFor();assert.match(await rolling.locator('.counter').innerText(),/1 discovered/);
  await rolling.close();console.log('PASS refreshed collection delivers only unseen IDs; skip persisted after reload');
}
