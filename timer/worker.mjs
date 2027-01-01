import { installationToken } from './github-app.mjs';

const api = 'https://api.github.com/repos/tdgher0/BEHOLDER/actions/workflows/daily.yml';
const receipt = 'https://raw.githubusercontent.com/tdgher0/BEHOLDER/main/exhibition/schedule.json';

export default {
  async scheduled(controller, env) {
    const tick = new Date(controller.scheduledTime).toISOString();
    const today = tick.slice(0, 10);
    const status = await fetch(receipt + '?day=' + today, { cache: 'no-store' });
    if (!status.ok) throw new Error('Receipt check failed: ' + status.status);
    const stamp = await status.json();
    if (stamp.day === today && stamp.run !== '53137078188') {
      console.log('Verified release already exists', today);
      return;
    }
    const token = await installationToken(env.APP_CREDENTIAL);
    const result = await fetch(api + '/dispatches', {
      method: 'POST',
      redirect: 'manual',
      headers: {
        Authorization: 'Bearer ' + token,
        Accept: 'application/vnd.github+json',
        'Content-Type': 'application/json',
        'User-Agent': 'BEHOLDER-timer',
      },
      body: JSON.stringify({ ref: 'main', inputs: { tick } }),
    });
    if (!result.ok) throw new Error('GitHub dispatch failed: ' + result.status);
    console.log('Requested daily check', today, result.status);
  },
};
