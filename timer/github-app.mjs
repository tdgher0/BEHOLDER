const base = 'https://api.github.com';
const repo = 'tdgher0/BEHOLDER';

function encode(bytes) {
  return btoa(String.fromCharCode(...bytes)).replaceAll('+', '-')
    .replaceAll('/', '_').replace(/=+$/, '');
}

const utf8 = new TextEncoder();
const segment = value => encode(utf8.encode(JSON.stringify(value)));

async function jwt(credential) {
  if (!credential) throw new Error('Missing App credential');
  const { id, key } = JSON.parse(credential);
  const algorithm = { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' };
  const bytes = Uint8Array.from(atob(key), c => c.charCodeAt(0));
  const signer = await crypto.subtle.importKey('pkcs8', bytes, algorithm, false, ['sign']);
  const now = Math.floor(Date.now() / 1000);
  const header = segment({ alg: 'RS256', typ: 'JWT' });
  const claims = segment({ iat: now - 60, exp: now + 300, iss: String(id) });
  const body = header + '.' + claims;
  const signature = await crypto.subtle.sign(algorithm.name, signer, utf8.encode(body));
  return body + '.' + encode(new Uint8Array(signature));
}

export async function installationToken(credential) {
  const headers = {
    Authorization: 'Bearer ' + await jwt(credential),
    'User-Agent': 'BEHOLDER-timer',
    'Content-Type': 'application/json',
  };
  const options = { headers, redirect: 'manual' };
  const lookup = await fetch(base + '/repos/' + repo + '/installation', options);
  if (!lookup.ok) throw new Error('Installation lookup failed: ' + lookup.status);
  const installation = await lookup.json();
  if (installation.repository_selection !== 'selected') throw new Error('Check App scope');
  const result = await fetch(base + '/app/installations/' + installation.id + '/access_tokens', {
    ...options,
    method: 'POST',
    body: JSON.stringify({ repositories: ['BEHOLDER'], permissions: { actions: 'write' } }),
  });
  if (!result.ok) throw new Error('Token issuance failed: ' + result.status);
  return (await result.json()).token;
}
