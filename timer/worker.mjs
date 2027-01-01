const api = 'https://api.github.com/repos/tdgher0/BEHOLDER/actions/workflows/daily.yml';
const receipt = 'https://raw.githubusercontent.com/tdgher0/BEHOLDER/main/exhibition/schedule.json';

export default {
  async scheduled(controller, env) {
    const tick = new Date(controller.scheduledTime).toISOString();
    const today = tick.slice(0, 10);
    const status = await fetch(receipt + '?day=' + today, { cache: 'no-store' });
    if (!status.ok) throw new Error('Receipt check failed: ' + status.status);
    if ((await status.json()).day === today) {
      console.log('Verified release already exists', today);
      return;
    }
    if (!env.GITHUB_TOKEN) throw new Error('Missing dispatch credential');
    const result = await fetch(api + '/dispatches', {
      method: 'POST',
      redirect: 'manual',
      headers: {
        Authorization: 'Bearer ' + env.GITHUB_TOKEN,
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
