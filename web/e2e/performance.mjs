/** Real loopback HTTP, actual production assets, Chromium network/CPU emulation.
 * No third-party requests, services or browser routing. Timings are lab data, not
 * a claim about Cloudflare or a physical phone. */
import {chromium} from 'playwright';
import fs from 'node:fs';
import assert from 'node:assert/strict';
import {manifest, base, server} from './performance/server.mjs';
import {measure} from './performance/trials.mjs';
const b=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||undefined,args:['--no-sandbox','--disable-dev-shm-usage'],timeout:20000});
const profiles=[{name:'good_mobile',mbps:10,rtt_ms:50,cpu:2},{name:'slow_mobile',mbps:1.6,rtt_ms:150,cpu:4}];
const trials=Number(process.env.PERF_TRIALS||3);assert(Number.isInteger(trials)&&trials>=1&&trials<=10);
const result={content_version:manifest.content_version,challenge_count:manifest.packs.reduce((n,x)=>n+x.count,0),kind:'Chromium emulated network/CPU over loopback HTTP; gzip text, immutable image cache; not a public-host or physical-device benchmark',trials,profiles:[]};
try{

 for (const profile of profiles) {
   result.profiles.push(await measure(b, base, profile, trials));
 }
 console.log(JSON.stringify(result,null,2));if(process.env.PERF_OUTPUT)fs.writeFileSync(process.env.PERF_OUTPUT,JSON.stringify(result,null,2)+'\n');
}finally{await b.close();await new Promise(r=>server.close(r))}
