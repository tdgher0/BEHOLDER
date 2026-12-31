import assert from 'node:assert/strict';
import fs from 'node:fs';
import {dist,manifest} from './smoke/setup.mjs';

const answers = new Map();
for (const pack of manifest.packs) {
  const rows = JSON.parse(fs.readFileSync(dist + '/content/' + pack.path));
  for (const row of rows) {
    const answer = row.options.find(o => o.id === row.correct_option_id);
    answers.set(row.question, answer.text);
  }
}

export async function checkAnswer(page, correct) {
  const question = await page.locator('h1').textContent();
  const answer = answers.get(question);
  assert(answer, question);
  const options = page.locator('.option');
  const labels = await options.locator('span:nth-child(2)').allTextContents();
  const index = labels.findIndex(label => (label === answer) === correct);
  assert(index >= 0);
  await options.nth(index).evaluate(b => b.click());
  const result = page.locator('.feedback');
  assert.equal(await result.textContent(), correct ? '✓ Correct' : '✕ Incorrect');
  const color = await result.evaluate(el => getComputedStyle(el).color);
  assert.equal(color, correct ? 'rgb(117, 230, 170)' : 'rgb(255, 150, 150)');
  assert((await page.locator('.reveal h2').textContent()).endsWith(answer));
  assert(await page.locator('.reveal p').isVisible());
}
