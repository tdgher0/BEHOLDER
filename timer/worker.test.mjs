import assert from 'node:assert/strict';
import { generateKeyPairSync } from 'node:crypto';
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
    if (url.endsWith('/installation')) {
      assert.match(options.headers.Authorization, /^Bearer ey/);
      return Response.json({ id: 123, repository_selection: 'selected' });
    }
    if (url.endsWith('/123/access_tokens')) {
      assert.deepEqual(JSON.parse(options.body).repositories, ['BEHOLDER']);
      return Response.json({ token: 'sample' });
    }
    calls.push(url);
    assert.equal(options.headers.Authorization, 'Bearer sample');
    assert.deepEqual(JSON.parse(options.body), { ref: 'main', inputs: { tick } });
    return new Response(null, { status: 204 });
  });
  await assert.rejects(worker.scheduled({ scheduledTime }, {}), /credential/);
  const pair = generateKeyPairSync('rsa', { modulusLength: 2048 });
  const key = pair.privateKey.export({ type: 'pkcs8', format: 'der' }).toString('base64');
  const APP_CREDENTIAL = JSON.stringify({ id: 123, key });
  await worker.scheduled({ scheduledTime }, { APP_CREDENTIAL });
  receipt = { day: '2027-01-01' };
  await worker.scheduled({ scheduledTime }, {});
  assert.deepEqual(calls, [
    'https://api.github.com/repos/tdgher0/BEHOLDER/actions/workflows/daily.yml/dispatches',
  ]);
});
