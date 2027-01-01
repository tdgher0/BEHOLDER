import assert from 'node:assert/strict';
import { chromium, firefox, webkit } from 'playwright';
import { base, server } from './performance/server.mjs';

async function audit(page) {
  const issues = await page.evaluate(async () => {
    const runOnly = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'];
    const result = await window.axe.run({ runOnly });
    return result.violations.map(v => [v.id, v.nodes.map(n => n.target)]);
  });
  assert.deepEqual(issues, []);
}

async function test(engine) {
  const executablePath = engine === chromium ? process.env.CHROMIUM_PATH : undefined;
  const browser = await engine.launch({ executablePath });
  try {
    const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
    await page.route('**/tour.json', route => route.abort());
    await page.goto(base);
    await page.locator('[role=alert] button:enabled').waitFor();
    await page.unroute('**/tour.json');
    await page.evaluate(() => window.dispatchEvent(new Event('online')));
    await page.locator('.option').first().waitFor();
    await page.addScriptTag({ path: 'node_modules/axe-core/axe.min.js' });
    await audit(page);
    await page.locator('.image-matte').focus();
    await page.keyboard.press('Enter');
    await page.locator('.viewer').waitFor();
    await page.keyboard.press('Escape');
    await page.locator('.option').first().focus();
    await page.keyboard.press('Enter');
    await page.locator('.reveal').waitFor();
    await audit(page);
    await page.waitForFunction(() => document.activeElement.matches('.reveal .primary'));
    await page.keyboard.press('Enter');
    await page.locator('.option').first().waitFor();
    console.log('PASS keyboard and automated accessibility', engine.name());
  } finally {
    await browser.close();
  }
}

try {
  for (const engine of [chromium, firefox, webkit]) await test(engine);
} finally {
  server.close();
}
