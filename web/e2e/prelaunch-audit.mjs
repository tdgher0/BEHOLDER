// Read-only audit of the exact dist build. All reports are synthetic browser QA.
import { chromium } from 'playwright';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { server, base, output } from './audit/server.mjs';
import { playtest } from './audit/playtest.mjs';
import { inspectStorage } from './audit/storage.mjs';
import { behaviour } from './audit/behaviour.mjs';

let browser;
try{
 browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||undefined,args:['--no-sandbox','--disable-dev-shm-usage'],downloadsPath:output});
 const c=await browser.newContext({viewport:{width:360,height:800},acceptDownloads:true}),p=await c.newPage();
 const attempted=[],errors=[];
 p.on('request',r=>{if(/^https?:/.test(r.url()))attempted.push({method:r.method(),url:r.url()})});
 p.on('pageerror',e=>errors.push(String(e)));

 const report=await playtest(p, base);
 const storage=await inspectStorage(p);
 const { downloadFailure, betaHeight, keyboardIssue }=await behaviour(p, output, report);
 assert.equal(errors.length,0);
 const external=attempted.filter(r=>!r.url.startsWith(base+'/')),nonGet=attempted.filter(r=>r.method!=='GET');
 assert.equal(external.length,0);assert.equal(nonGet.length,0);
 const result={synthetic:true,download_failure:downloadFailure,measured:report.total,network_requests:attempted.length,external_requests:external.length,non_get_requests:nonGet.length,page_errors:errors.length,storage:{...storage,cachePaths:storage.cachePaths.length},beta_button_height_px:betaHeight,number_shortcut_answered_while_select_focused:keyboardIssue};
 fs.writeFileSync(path.join(output,'privacy-audit.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result,null,2));
 await c.close();
}finally{await browser?.close();await new Promise(r=>server.close(r))}
