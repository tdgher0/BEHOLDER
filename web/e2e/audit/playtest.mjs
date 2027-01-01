import assert from 'node:assert/strict';
export async function playtest(p, base) {
  const ready=async()=>{await p.locator('.option:not(:disabled)').first().waitFor();assert.equal(await p.locator('.option:not(:disabled)').count(),4)};
  await p.goto(base);await ready();
  await p.getByRole('button',{name:'Beta feedback'}).click();
  assert.equal(await p.getByRole('textbox',{name:'Local playtest report'}).count(),0);
  await p.getByRole('button',{name:'Start playtest'}).click();
  for(let i=0;i<15;i++){
   const previous=await p.locator('.image-matte img').getAttribute('src');
   if(i%5===4){await p.getByRole('button',{name:'Skip artwork'}).click()}
   else {await p.locator('.option').first().click();await p.locator('.reveal').waitFor();await p.getByRole('button',{name:'Next artwork'}).click()}
   await p.waitForFunction(previous=>document.querySelector('.image-matte img')?.getAttribute('src')!==previous,previous);
   await ready();
  }
  await p.getByRole('button',{name:'Beta: 15/15'}).click();
  await p.getByLabel('Would you voluntarily play another 10 rounds?').selectOption('yes');
  await p.getByLabel('What was the biggest issue, if any?').selectOption('no-issues');
  const report=JSON.parse(await p.getByRole('textbox',{name:'Local playtest report'}).inputValue());
  assert.deepEqual(Object.keys(report).sort(),['byCategory','feedback','scope','total','version']);
  assert.equal(report.total.answered,12);assert.equal(report.total.skipped,3);assert.equal(report.total.continued,12);
  assert.deepEqual(report.feedback,{wouldPlayMore:'yes',biggestIssue:'no-issues'});
  return report;
}
