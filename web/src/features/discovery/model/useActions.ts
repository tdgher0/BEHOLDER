import { recordAnswer, recordSkip } from '../../../domain/game';
import type { PlaytestModel } from '../../playtest/model/usePlaytest';
import type { RoundState } from './useRoundState';
import type { ProgressModel } from './useProgress';
import type { Navigation } from './useNavigation';

export function useActions(view: RoundState, progress: ProgressModel,
  navigation: Navigation, beta: PlaytestModel) {
  const { challenge } = view;

  function answer(id: string) {
    if (view.locked.current || !challenge || view.stage !== 'play' || navigation.moving.current) return;
    view.locked.current = true;
    beta.note(challenge, 'answer', id);
    view.setSelected(id);
    progress.update(recordAnswer(progress.current.current, challenge, id));
    requestAnimationFrame(() => {
      view.nextRef.current?.focus({ preventScroll: true });

    });
  }

  function skip() {
    if (!challenge || view.locked.current || navigation.moving.current) return;
    beta.note(challenge, 'skip');
    progress.update(recordSkip(progress.current.current, challenge.id));
    void navigation.next();
  }

  function continueRound() {
    if (challenge && !navigation.moving.current) {
      beta.note(challenge, 'continue');
      void navigation.next();
    }
  }

  function imageError() {
    if (!view.failed) view.setFailed(1);
    else void navigation.next();
  }

  return { answer, skip, continueRound, imageError };
}
