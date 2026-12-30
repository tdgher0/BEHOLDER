import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
export async function behaviour(p, output, report) {
  const downloadWait=p.waitForEvent('download');await p.getByRole('button',{name:'Download report'}).click();const download=await downloadWait;
  const downloadFailure=await download.failure();if(!downloadFailure)assert.deepEqual(JSON.parse(fs.readFileSync(await download.path(),'utf8')),report);
  fs.writeFileSync(path.join(output,'synthetic-playtest.json'),JSON.stringify(report,null,2)+'\n');
  await p.locator('.playtest').screenshot({path:path.join(output,'screenshots','beta-feedback.png')});
  const betaHeight=await p.getByRole('button',{name:'Beta: 15/15'}).evaluate(el=>el.getBoundingClientRect().height);
  const select=p.getByLabel('Would you voluntarily play another 10 rounds?');
  await select.focus();await select.press('1');await p.waitForTimeout(150);
  const keyboardIssue=await p.locator('.reveal').count()>0;assert.equal(keyboardIssue,false);assert(betaHeight>=44);
  await p.reload();await p.locator('.option:not(:disabled)').first().waitFor();assert.equal(await p.getByRole('textbox',{name:'Local playtest report'}).count(),0);
  return { downloadFailure, betaHeight, keyboardIssue };
}
