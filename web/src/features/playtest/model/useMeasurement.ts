import { useRef, useState } from 'react';
import type { Challenge } from '../../../domain/types';
import { measure, newPlaytest, type Event, type Playtest } from './metrics';

type Timing = { key: string; phase: 'question' | 'reveal'; at: number };

export function useMeasurement() {
  const [session, setSession] = useState<Playtest>();
  const current = useRef<Playtest | undefined>(undefined);
  const timing = useRef<Timing | undefined>(undefined);

  function beginRound(challenge?: Challenge) {
    timing.current = current.current && challenge
      ? { key: challenge.id, phase: 'question', at: performance.now() } : undefined;
  }

  function start(challenge?: Challenge) {
    current.current = newPlaytest();
    setSession(current.current);
    beginRound(challenge);
  }

  function stop() {
    current.current = undefined;
    timing.current = undefined;
    setSession(undefined);
  }

  function note(challenge: Challenge, event: Event, id?: string) {
    const session = current.current, mark = timing.current;
    if (!session || !mark || mark.key !== challenge.id ||
      mark.phase !== (event === 'continue' ? 'reveal' : 'question')) return;
    const next = measure(session, challenge.category, event,
      performance.now() - mark.at, id === challenge.correct_option_id);
    current.current = next;
    setSession(next);
    timing.current = event === 'answer'
      ? { key: challenge.id, phase: 'reveal', at: performance.now() } : undefined;
  }

  return { session, start, stop, beginRound, note };
}
