import assert from 'node:assert/strict';
import test from 'node:test';
import worker from './worker.mjs';

const scheduledTime = Date.UTC(2027, 0, 1, 12);
const tick = new Date(scheduledTime).toISOString();

test('only dispatch when the UTC receipt is missing', async t => {
  const calls = [];
  let receipt = {};
  t.mock.method(globalThis, 'fetch', async (url, options) => {
    if (url.startsWith('https://raw.githubusercontent.com/')) {
      assert.equal(options.headers, undefined);
      return Response.json(receipt);
    }
    calls.push(url);
    assert.equal(options.headers.Authorization, 'Bearer sample');
    assert.deepEqual(JSON.parse(options.body), { ref: 'main', inputs: { tick } });
    return new Response(null, { status: 204 });
  });
  await assert.rejects(worker.scheduled({ scheduledTime }, {}), /credential/);
  await worker.scheduled({ scheduledTime }, { GITHUB_TOKEN: 'sample' });
  receipt = { day: '2027-01-01' };
  await worker.scheduled({ scheduledTime }, {});
  assert.deepEqual(calls, [
    'https://api.github.com/repos/tdgher0/BEHOLDER/actions/workflows/daily.yml/dispatches',
  ]);
});
