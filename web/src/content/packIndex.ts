import type { Manifest, Pack } from '../domain/types';

type Location = { pack: Pack; position: number };
const indexes = new WeakMap<Manifest, Map<string, Location>>();

export function locate(manifest: Manifest, id: string): Location {
  let index = indexes.get(manifest);
  if (!index) {
    const entries = new Map<string, Location>();
    for (const pack of manifest.packs) {
      pack.ids.forEach((key, position) => entries.set(key, { pack, position }));
    }
    indexes.set(manifest, entries);
    index = entries;
  }
  const location = index.get(id);
  if (!location) throw new Error('Missing challenge');
  return location;
}
