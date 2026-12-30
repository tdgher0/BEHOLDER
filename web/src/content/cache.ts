export const ROOT = new URL(import.meta.env.BASE_URL + 'content/',document.baseURI).pathname;
const CACHE = 'unseen-gallery-v1';

async function cache() {
  try { return await caches.open(CACHE); }
  catch { return undefined; }
}

export async function cached(path: string) {
  return (await cache())?.match(ROOT + path);
}

export async function retrieve(path: string, fresh = false): Promise<ArrayBuffer> {
  const abort = new AbortController();
  const timeout = setTimeout(() => abort.abort(), 10000);
  try {
    const response = await fetch(ROOT + path, {
      cache: fresh ? 'no-cache' : 'force-cache',
      signal: abort.signal,
    });
    if (!response.ok) throw new Error('Unavailable content');
    return await response.arrayBuffer();
  } catch (error) {
    const hit = await cached(path);
    if (hit) return hit.arrayBuffer();
    throw error;
  } finally {
    clearTimeout(timeout);
  }
}

export async function remember(path: string, bytes: ArrayBuffer) {
  try {
    const storage = await cache();
    if (!storage) return;
    await storage.put(ROOT + path, new Response(bytes));
    const keys = await storage.keys();
    for (const key of keys.slice(0, Math.max(0, keys.length - 60))) {
      if (!key.url.endsWith('/manifest.json')) await storage.delete(key);
    }
  } catch { /* Private-mode storage can be unavailable. */ }
}

export const decode = (bytes: ArrayBuffer) => JSON.parse(new TextDecoder().decode(bytes));

export async function hash(bytes: ArrayBuffer) {
  const digest = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(digest)).map(x => x.toString(16).padStart(2, '0')).join('');
}
