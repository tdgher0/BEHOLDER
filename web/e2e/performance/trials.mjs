import assert from 'node:assert/strict';
const median=a=>[...a].sort((a,b)=>a-b)[Math.floor(a.length/2)];
export async function measure(b, base, profile, trials) {
  const cold=[],next=[];
   for(let i=0;i<trials;i++){
    const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true});
    const p=await c.newPage();const external=[];p.on('request',r=>{if(!r.url().startsWith(base+'/'))external.push(r.url())});
    const cdp=await c.newCDPSession(p);await cdp.send('Network.enable');
    await cdp.send('Network.emulateNetworkConditions',{offline:false,latency:profile.rtt_ms,downloadThroughput:profile.mbps*1e6/8,uploadThroughput:profile.mbps*1e6/8,connectionType:'cellular4g'});
    await cdp.send('Emulation.setCPUThrottlingRate',{rate:profile.cpu});
    await p.goto(base,{waitUntil:'commit'});
    // Measure in the renderer, including two animation frames after the first
    // round's controls and decoded visible image become ready.
    const first=await p.evaluate(async()=>{const deadline=performance.now()+30000;return new Promise((resolve,reject)=>{const poll=()=>{const img=document.querySelector('.image-matte img');if(img?.complete&&img.naturalWidth>0&&document.querySelectorAll('.option:not(:disabled)').length===4){requestAnimationFrame(()=>requestAnimationFrame(()=>resolve(performance.now())))}else if(performance.now()>deadline)reject(new Error('First round timeout'));else requestAnimationFrame(poll)};poll()})});cold.push(Math.round(first));
    for(let j=0;j<3;j++){
     await p.locator('.option').first().click();await p.locator('.reveal').waitFor();
     // Wait for an actual queued, decoded item, not just any old network
     // response. The app maintains marks only for its current ready queue.
     await p.waitForFunction(()=>performance.getEntriesByType('mark').some(e=>e.name.startsWith('unseen-prefetch:')),{}, {timeout:20000});
     const ms=await p.evaluate(async()=>{const current=document.querySelector('.image-matte img').src;const btn=document.querySelector('.reveal button.primary');const start=performance.now();btn.click();return new Promise((resolve,reject)=>{const poll=()=>{const img=document.querySelector('.image-matte img');if(img?.src!==current&&img?.complete&&img.naturalWidth>0&&document.querySelectorAll('.option:not(:disabled)').length===4){requestAnimationFrame(()=>requestAnimationFrame(()=>resolve(performance.now()-start)))}else if(performance.now()-start>20000)reject(new Error('Next timeout'));else requestAnimationFrame(poll)};poll()})});next.push(Math.round(ms));
    }
    assert.equal(external.length,0,'External gameplay requests');await c.close();console.log(profile.name,'trial',i+1,'first',cold.at(-1),'ms; Next',next.slice(-3).join(', '),'ms');
   }
   return {...profile,first_ms:cold,first_median_ms:median(cold),first_max_ms:Math.max(...cold),next_ms:next,next_median_ms:median(next),next_max_ms:Math.max(...next),first_under_2000:cold.filter(t=>t<2000).length,next_under_100:next.filter(t=>t<100).length};
}
