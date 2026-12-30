import type { Manifest } from '../domain/types';
import { loadRound, type ReadyRound } from './images';

type QueueState = {
  manifest: Manifest; ids: string[]; ready: ReadyRound[];
  skipped: Set<string>; limit: number;
};

export async function fillQueue(state: QueueState, current: () => boolean, notify: () => void) {
  while (current() && state.ready.length < state.limit && state.ids.length) {
    const id = state.ids.shift()!;
    try {
      const round = await loadRound(state.manifest, id);
      if (!current()) return;
      if (round) {
        state.ready.push(round);
        performance.mark('unseen-prefetch:' + id);
      } else state.skipped.add(id);
    } catch {
      if (current()) state.skipped.add(id);
    }
    notify();
  }
}
