/** Browser acceptance harness. Uses exactly the built assets, never a server API.
 * Set UNSEEN_STATIC_TEST=1 for restricted environments; Playwright routes fulfill
 * same-origin requests from disk instead of opening a loopback port. */
import {chromium} from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import assert from 'node:assert/strict';
const dist=path.resolve('dist'), manifest=JSON.parse(fs.readFileSync(path.join(dist,'content/manifest.json'),'utf8'));
const count=manifest.packs.reduce((n,p)=>n+p.count,0);
const staticRoute=process.env.UNSEEN_STATIC_TEST==='1';
const mime={'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json','.webp':'image/webp'};
function getFile(url){let n=new URL(url,'http://localhost').pathname;let f=path.resolve(dist,n==='/'?'index.html':n.slice(1));if(!f.startsWith(dist+path.sep)||!fs.existsSync(f)||!fs.statSync(f).isFile())return null;return f}
let server,base='https://unseen.test';
if(!staticRoute){server=http.createServer((req,res)=>{const f=getFile(req.url);if(!f){res.writeHead(404);res.end();return}res.writeHead(200,{'Content-Type':mime[path.extname(f)]||'application/octet-stream'});res.end(fs.readFileSync(f))});await new Promise(r=>server.listen(0,'127.0.0.1',r));base='http://127.0.0.1:'+server.address().port}
const b=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||undefined,args:['--no-sandbox','--disable-dev-shm-usage']});
const screenshots=process.env.SCREENSHOTS;
async function makePage(viewport={width:360,height:800},failImages=false,disableStorage=false,mode="normal"){
 const page=await b.newPage({viewport});
 if(disableStorage)await page.addInitScript(()=>Object.defineProperty(window,'indexedDB',{get(){throw new Error('storage disabled')}}));
 const external=[];
 await page.route('**/*',async r=>{const url=new URL(r.request().url());if(url.origin!==base){external.push(url.origin);return r.abort()}if(failImages&&url.pathname.includes('/content/media/'))return r.abort();
  if(mode==='retry'&&url.pathname.includes('/content/media/')&&!url.search)return r.abort();
  if(mode==='legacy'&&url.pathname.endsWith('/manifest.json')){const m=structuredClone(manifest);m.packs.forEach(p=>delete p.image_hashes);return r.fulfill({status:200,contentType:'application/json',body:JSON.stringify(m)})}
  if(!staticRoute)return r.continue();const f=getFile(url.href);if(!f)return r.fulfill({status:404,body:'Missing'});
  await r.fulfill({status:200,contentType:mime[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});
 });
 return {page,external};
}
async function ready(page) {
  const options = page.locator('.option');
  await options.first().waitFor({ timeout: 15000 });
  assert.equal(await options.count(), 4);
  await page.locator('.image-matte img').evaluate(image => image.decode());
}
async function screenshot(page,name){if(screenshots){fs.mkdirSync(screenshots,{recursive:true});await page.screenshot({path:path.join(screenshots,name+'.png'),fullPage:true})}}

export { dist, manifest, count, base, makePage, ready, screenshot };
export async function close() {
  await b.close();
  if (server) server.close();
}
