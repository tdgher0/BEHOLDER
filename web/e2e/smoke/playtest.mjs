import assert from 'node:assert/strict';
import fs from 'node:fs';

export async function playtest({ makePage, base, ready }) {
  // Opt-in metrics do not affect progress or make a network request.
  const {page:trial,external:trialExternal}=await makePage();await trial.goto(base);await ready(trial);
  await trial.getByRole('button',{name:'Beta feedback'}).click();assert.equal(await trial.getByRole('textbox',{name:'Local playtest report'}).count(),0);
  await trial.getByRole('button',{name:'Start playtest'}).click();
  await trial.locator('.option').first().click();await trial.locator('.reveal').waitFor();
  await trial.getByRole('button',{name:'Next discovery'}).click();await ready(trial);
  await trial.getByRole('button',{name:'Skip image'}).click();await ready(trial);
  await trial.getByRole('button',{name:'Beta: 2/15'}).click();
  await trial.getByLabel('Would you voluntarily play another 10 rounds?').selectOption('yes');
  await trial.getByLabel('What was the biggest issue, if any?').selectOption('no-issues');
  const report=JSON.parse(await trial.getByRole('textbox',{name:'Local playtest report'}).inputValue());assert.equal(report.version,2);assert.equal(report.total.answered,1);assert.equal(report.total.continued,1);assert.equal(report.total.skipped,1);assert.deepEqual(report.feedback,{wouldPlayMore:'yes',biggestIssue:'no-issues'});
  const downloadPromise=trial.waitForEvent('download');await trial.getByRole('button',{name:'Download report'}).click();const download=await downloadPromise;
  assert.equal(download.suggestedFilename(),'beholder-playtest.json');assert.deepEqual(JSON.parse(fs.readFileSync(await download.path(),'utf8')),report);

  await trial.getByRole('button',{name:'End and clear'}).click();assert.equal(await trial.getByRole('textbox',{name:'Local playtest report'}).count(),0);
  await trial.getByRole('button',{name:'Start playtest'}).click();await trial.getByRole('button',{name:'Beta: 0/15'}).click();assert.equal(JSON.parse(await trial.getByRole('textbox',{name:'Local playtest report'}).inputValue()).feedback.wouldPlayMore,'not-answered');await trial.reload();await ready(trial);assert.equal(await trial.getByRole('textbox',{name:'Local playtest report'}).count(),0);assert.equal(trialExternal.length,0);await trial.close();console.log('PASS opt-in session playtest counts, reset, no persistence or external requests');
}
