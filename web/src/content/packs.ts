import type { Challenge, Manifest, Pack } from '../domain/types';
import { isChallenge } from '../domain/validate';
import { cached, decode, hash, remember, retrieve } from './cache';

const packs = new Map<string, Promise<Challenge[]>>();

async function verifiedBytes(pack: Pack) {
  let bytes = await retrieve(pack.path);
  if (await hash(bytes) !== pack.checksum) {
    const previous = await cached(pack.path);
    if (!previous) throw new Error('Pack checksum mismatch');
    bytes = await previous.arrayBuffer();
    if (await hash(bytes) !== pack.checksum) throw new Error('Pack checksum mismatch');
  }
  return bytes;
}

async function readPack(pack: Pack): Promise<Challenge[]> {
  const bytes = await verifiedBytes(pack);
  const rows: unknown = decode(bytes);
  const ids = new Set(pack.ids);
  if (!Array.isArray(rows) || rows.length !== pack.count ||
    !rows.every(isChallenge) || rows.some(row => !ids.has(row.id)) ||
    new Set(rows.map(row => row.id)).size !== rows.length) {
    throw new Error('Invalid pack');
  }
  await remember(pack.path, bytes);
  return rows;
}

export async function loadChallenge(manifest: Manifest, id: string): Promise<Challenge> {
  const pack = manifest.packs.find(item => item.ids.includes(id));
  if (!pack) throw new Error('Missing challenge');
  if (!packs.has(pack.path)) {
    if (packs.size >= 6) packs.delete(packs.keys().next().value!);
    packs.set(pack.path, readPack(pack).catch(error => {
      packs.delete(pack.path);
      throw error;
    }));
  }
  const challenge = (await packs.get(pack.path)!).find(row => row.id === id);
  if (!challenge) throw new Error('Missing record');
  return challenge;
}
