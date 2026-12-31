import { useRef, useState } from 'react';
import { loadManifest } from '../../../content/manifest';
import { loadProgress, saveProgress } from '../../../persistence/progress';
import type { PlaytestModel } from '../../playtest/model/usePlaytest';
import type { ProgressModel } from './useProgress';
import type { RoundState } from './useRoundState';
import type { RoundQueue } from './useRoundQueue';

export function useNavigation(view: RoundState, progress: ProgressModel,
  queue: RoundQueue, beta: PlaytestModel) {
  const moving = useRef(false);
  const [busy, setBusy] = useState(false);

  async function take() {
    try {
      const { round, failed } = await queue.take(progress.current.current.seen);
      if (round) { beta.beginRound(round.challenge); view.show(round); }
      else view.setStage(failed ? 'error' : 'exhausted');
    } catch { view.setStage('error'); }
  }

  async function run(action: () => Promise<void>) {
    if (moving.current) return;
    moving.current = true; setBusy(true);
    try { await action(); }
    catch { view.setStage('error'); }
    finally { moving.current = false; setBusy(false); }
  }

  const init = (reset = false) => run(async () => {
    view.setStage('loading');
    const [manifest, saved] = await Promise.all([loadManifest(true), loadProgress()]);
    const value = reset ? { seen: [], answered: 0, correct: 0 } : saved;
    progress.update(value, false);
    if (reset) await saveProgress(value);
    queue.reset(manifest, value.seen);
    await take();
  });

  const next = () => run(async () => {
    await take();
    requestAnimationFrame(() => {
      window.scrollTo({ top: 0, behavior: 'instant' });
      view.questionRef.current?.focus({ preventScroll: true });
    });
  });
  return { init, next, moving, busy };
}
export type Navigation = ReturnType<typeof useNavigation>;
