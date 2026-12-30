/** Anonymous, opt-in measurement. Never persisted or sent automatically. */
export type Bucket = {
  answered: number; correct: number; skipped: number;
  continued: number; decisionMs: number; revealMs: number;
};
export type Playtest = { version: 1; byCategory: Record<string, Bucket> };
export type Event = 'answer' | 'skip' | 'continue';
const categories = new Set(['nature', 'space', 'earth', 'art', 'history',
  'invention', 'science', 'culture', 'architecture']);
const empty = (): Bucket => ({
  answered: 0, correct: 0, skipped: 0, continued: 0, decisionMs: 0, revealMs: 0,
});
export const newPlaytest = (): Playtest => ({ version: 1, byCategory: {} });
const ms = (n: number) => Number.isFinite(n) ? Math.min(120000, Math.max(0, Math.round(n))) : 0;

export function measure(s: Playtest, category: string, event: Event, elapsed: number, correct = false): Playtest {
  const normalized = category.trim().toLowerCase();
  const key = categories.has(normalized) ? normalized : 'other';
  const bucket = { ...(s.byCategory[key] ?? empty()) };
  if (event === 'answer') {
    bucket.answered++; bucket.correct += Number(correct); bucket.decisionMs += ms(elapsed);
  } else if (event === 'skip') {
    bucket.skipped++; bucket.decisionMs += ms(elapsed);
  } else {
    if (bucket.continued >= bucket.answered) return s;
    bucket.continued++; bucket.revealMs += ms(elapsed);
  }
  return { ...s, byCategory: { ...s.byCategory, [key]: bucket } };
}

export function summarize(s: Playtest) {
  const total = Object.values(s.byCategory).reduce((sum, bucket) => {
    for (const key of Object.keys(sum) as (keyof Bucket)[]) sum[key] += bucket[key];
    return sum;
  }, empty());
  return {
    version: 1,
    scope: 'opt-in session; capped wall-clock durations, not active-attention measurements',
    total, byCategory: s.byCategory,
  };
}
