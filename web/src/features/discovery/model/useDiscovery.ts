import { useEffect } from 'react';
import { usePlaytest } from '../../playtest/model/usePlaytest';
import { useRoundState } from './useRoundState';
import { useProgress } from './useProgress';
import { useRoundQueue } from './useRoundQueue';
import { useNavigation } from './useNavigation';
import { useActions } from './useActions';
import { useHotkeys } from './useHotkeys';

export function useDiscovery() {
  const beta = usePlaytest();
  const view = useRoundState();
  const progress = useProgress();
  const queue = useRoundQueue();
  const navigation = useNavigation(view, progress, queue, beta);
  const actions = useActions(view, progress, navigation, beta);

  useEffect(() => { void navigation.init(); }, []);
  useHotkeys(view, actions.answer);

  return { view, progress: progress.progress, navigation, actions, beta };
}
export type Discovery = ReturnType<typeof useDiscovery>;
