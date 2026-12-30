import { useRef } from 'react';
import { Queue } from '../../../content/queue';
import { loadManifest } from '../../../content/manifest';
import type { Manifest } from '../../../domain/types';

export function useRoundQueue() {
  const queue = useRef<Queue | null>(null);
  const presented = useRef(new Set<string>());

  function reset(manifest: Manifest, seen: string[]) {
    presented.current.clear();
    const network = (navigator as Navigator & {
      connection?: { saveData?: boolean; effectiveType?: string };
    }).connection;
    const limit = network?.saveData || network?.effectiveType?.includes('2g') ? 1 : 3;
    queue.current = new Queue(manifest, new Set(seen), limit);
  }

  async function take(seen: string[]) {
    const active = queue.current;
    if (!active) throw new Error('Missing queue');
    let round = await active.next();
    if (round) {
      presented.current.add(round.challenge.id);
      return { round, failed: false };
    }
    const manifest = await loadManifest(true);
    const skips = new Set(active.skipped);
    active.reset(manifest, new Set([...seen, ...presented.current, ...skips]));
    round = await active.next();
    if (round) presented.current.add(round.challenge.id);
    return { round, failed: !!(skips.size || active.skipped.size) };
  }

  return { reset, take };
}

export type RoundQueue = ReturnType<typeof useRoundQueue>;
