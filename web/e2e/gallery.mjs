import {checkAnswer} from "./check-answer.mjs";
import {base,makePage,ready,close,count} from './smoke/setup.mjs';
import assert from 'node:assert/strict';
const sizes=[[1440,900],[1280,720],[1024,768],[768,1024],[390,844],[360,640],[320,568],[844,390],[568,320]];
const failures=[];
try{
 const {page}=await makePage();
 await page.goto(base+'/?collection=all');
 for(let i=0;i<count;i++){
  await ready(page);
  const source=page.locator('.caption .source');
  assert(await source.isVisible() && (await source.getAttribute('href')).startsWith('https://'));
  if(i===0){
  await page.locator('.image-matte').click();
  assert(await page.locator('.viewer').isVisible());
  await page.keyboard.press('Escape');
  await page.locator('.caption-info').click();
  assert(await page.locator('.info a').count() >= 1);
  await page.keyboard.press('Escape');
  }
  for(const step of ['question','reveal','story']){
   if(step==='reveal')await checkAnswer(page,i%2===0);
   if(step==='story')await page.locator('.story-links button').evaluate(b=>b.click());
   for(const [width,height] of sizes){
    await page.setViewportSize({width,height});
    const result=await page.evaluate(()=>{
     const rect=s=>document.querySelector(s).getBoundingClientRect();
     const img=rect('.image-matte img');
     return [document.documentElement.scrollHeight-innerHeight,document.documentElement.scrollWidth-innerWidth,
      Math.round(img.height),Math.round(rect('.panel').top-rect('main').top),document.querySelector('em').innerText];
    });
    if(result[0]>0||result[1]>0||result[2]<85||result[3]<-1)failures.push([step,width,...result]);
    if(i===0&&[1440,390].includes(width)&&process.env.SCREENSHOTS)
     await page.screenshot({path:process.env.SCREENSHOTS+'/'+width+step+'.png'});
   }
  }
  await page.locator('.reveal .primary').evaluate(b=>b.click());
 }
 console.log(failures.slice(0,18));
 assert.equal(failures.length,0);
 console.log('PASS',count*sizes.length*3,'gallery layouts');
}finally{await close()}
