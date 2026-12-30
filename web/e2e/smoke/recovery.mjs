import assert from 'node:assert/strict';

export async function recovery({ makePage, base, ready }) {
  const {page:retry}=await makePage({width:360,height:800},false,false,'retry');await retry.goto(base);await ready(retry);assert.match(await retry.locator('.image-matte img').getAttribute('src'),/\?retry=1$/);assert(await retry.locator('.image-matte img').evaluate(i=>i.complete&&i.naturalWidth>0));await retry.close();console.log('PASS successful retry uses exact decoded URL');
  const {page:legacy}=await makePage({width:360,height:800},false,false,'legacy');await legacy.goto(base);await ready(legacy);await legacy.close();console.log('PASS legacy manifest without image hints');
  const {page:broken}=await makePage({width:360,height:800},true);await broken.goto(base);await broken.getByRole('button',{name:'Try again'}).waitFor({timeout:30000});await broken.close();console.log('PASS unavailable images recoverable error state');
}
