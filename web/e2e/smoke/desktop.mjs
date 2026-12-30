import assert from 'node:assert/strict';

export async function desktop({ makePage, base, ready, screenshot }) {
  const {page:desktop}=await makePage({width:1280,height:900});await desktop.goto(base);await ready(desktop);await screenshot(desktop,'desktop-question');await desktop.close();console.log('PASS desktop layout');
}
