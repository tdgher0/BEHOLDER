import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

export async function exhaustion({ makePage, base, ready, manifest, dist, count }) {
  const works=manifest.packs.flatMap(p=>JSON.parse(fs.readFileSync(path.join(dist,'content',p.path),'utf8')));
  assert(works.every(w=>w.category==='art' && w.reveal.artist && w.reveal.work));
  assert.equal(fs.readdirSync(path.join(dist,'content/media')).length,count);
  const {page:cycle}=await makePage({width:390,height:844},false,true);await cycle.goto(base);await ready(cycle);const seen=new Set();
  for(let i=0;i<count;i++){
    const src=await cycle.locator('.image-matte img').getAttribute('src');assert(!seen.has(src),'Repeat before exhaustion');seen.add(src);
    await cycle.locator('.option').first().click();await cycle.locator('.reveal').waitFor();await cycle.getByRole('button',{name:'Next discovery'}).click();
    if(i+1<count){await cycle.waitForFunction(old=>document.querySelector('.image-matte img')?.getAttribute('src')!==old,src);await ready(cycle)}
  }
  await cycle.getByRole('button',{name:'Shuffle again'}).waitFor({timeout:15000});assert.equal(seen.size,count);await cycle.getByRole('button',{name:'Shuffle again'}).click();await ready(cycle);await cycle.close();console.log('PASS all '+count+' unique rounds, explicit exhaustion, restart, memory storage fallback');
}
