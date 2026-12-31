import type { Challenge, Manifest, Progress } from './types';

export function shuffle<T>(items: readonly T[], random = Math.random): T[] {
  const result = [...items];
  for (let i = result.length - 1; i > 0; i--) {
    const j = Math.floor(random() * (i + 1));
    [result[i], result[j]] = [result[j], result[i]];
  }
  return result;
}

export function unseen(manifest: Manifest, seen: Set<string>, excluded = new Set<string>()) {
  const removed = new Set(manifest.removed_ids);
  const ids = new Set(manifest.packs.flatMap(pack => pack.ids));
  const available = (manifest.itinerary ?? [...ids]).filter(id =>
    ids.has(id) && !seen.has(id) && !excluded.has(id) && !removed.has(id));
  return manifest.itinerary ? available : shuffle(available);
}

export const optionsFor = (challenge: Challenge) => shuffle(challenge.options);

export function recordAnswer(progress: Progress, challenge: Challenge, id: string): Progress {
  if (progress.seen.includes(challenge.id) || !challenge.options.some(o => o.id === id)) {
    return progress;
  }
  return {
    seen: [...progress.seen, challenge.id],
    answered: progress.answered + 1,
    correct: progress.correct + Number(id === challenge.correct_option_id),
  };
}

export function recordSkip(progress: Progress, id: string): Progress {
  if (progress.seen.includes(id)) return progress;
  return { ...progress, seen: [...progress.seen, id] };
}

export { isChallenge } from './validate.ts';
