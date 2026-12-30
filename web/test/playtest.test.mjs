import {test} from 'node:test';
import assert from 'node:assert/strict';
import {newPlaytest,measure,summarize} from '../src/playtest.ts';
test('opt-in session starts empty and measures answers and reveal continuation',()=>{let s=newPlaytest();s=measure(s,'nature','answer',2000,true);s=measure(s,'nature','continue',3000);s=measure(s,'earth','skip',1000);assert.deepEqual(summarize(s).total,{answered:1,correct:1,skipped:1,continued:1,decisionMs:3000,revealMs:3000})});
test('bounded timings and fixed categories with no player identifiers',()=>{let s=measure(newPlaytest(),'person@example.com','answer',500000);s=measure(s,'other','continue',-4);assert.equal(s.byCategory.other.decisionMs,120000);assert.equal(s.byCategory.other.revealMs,0);assert.equal(summarize(s).total.correct,0);assert(!JSON.stringify(s).includes('@'));assert.deepEqual(measure(s,'other','continue',42),s);assert.equal(summarize(newPlaytest()).total.answered,0)});

import {betaReport,newFeedback} from '../src/playtest.ts';
test('beta fixed choice report contains no identifiers or free text and stays optional',()=>{
 const s=measure(newPlaytest(),'nature','answer',42,true);
 const b=betaReport(s,newFeedback());
 assert.equal(b.version,2);assert.equal(b.total.answered,1);
 assert.deepEqual(b.feedback,{wouldPlayMore:'not-answered',biggestIssue:'not-answered'});
 assert.deepEqual(betaReport(s,{wouldPlayMore:'yes',biggestIssue:'loading'}).feedback,{wouldPlayMore:'yes',biggestIssue:'loading'});
 const invalid=betaReport(s,{wouldPlayMore:'person@example.org',biggestIssue:'private text'});
 assert(!JSON.stringify(invalid).includes('@'));assert(!JSON.stringify(invalid).includes('private text'));
});

test('legacy capitalized category names use their canonical bucket', () => {
  const session = measure(newPlaytest(), ' Nature ', 'answer', 42, true);
  assert.equal(session.byCategory.nature.answered, 1);
  assert.equal(session.byCategory.other, undefined);
});
