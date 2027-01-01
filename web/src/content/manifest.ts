import { guided, itinerary } from "../tour";
import type { Manifest, Pack } from '../domain/types';
import { cached, decode, remember, retrieve } from './cache';

const isDigest = (value: unknown) => typeof value === 'string' && /^[a-f0-9]{64}$/.test(value);

function validPack(pack: Pack) {
  return /^packs\/[a-zA-Z0-9_-]+\.json$/.test(pack.path) &&
    Array.isArray(pack.ids) && pack.count === pack.ids.length &&
    isDigest(pack.checksum) &&
    (pack.image_hashes === undefined || (
      Array.isArray(pack.image_hashes) &&
      pack.image_hashes.length === pack.count &&
      pack.image_hashes.every(isDigest)));
}

function parseManifest(bytes: ArrayBuffer): Manifest {
  const manifest = decode(bytes) as Manifest;
  if (manifest.schema_version !== 1 || !Array.isArray(manifest.packs) ||
    !Array.isArray(manifest.removed_ids) || !manifest.packs.every(validPack)) {
    throw new Error('Invalid manifest');
  }
  return guided ? { ...manifest, itinerary } : manifest;
}

export async function loadManifest(_refresh = false): Promise<Manifest> {
  const path = guided && import.meta.env.PROD ? 'tour.json' : 'manifest.json';
  try {
    const bytes = await retrieve(path, true);
    const manifest = parseManifest(bytes);
    void remember(path, bytes);
    return manifest;
  } catch (error) {
    const previous = await cached(path);
    if (previous) return parseManifest(await previous.arrayBuffer());
    throw error;
  }
}
