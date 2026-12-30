import { useRef, useState } from 'react';
import type { ReadyRound } from '../../../content/images';
import { optionsFor } from '../../../domain/game';
import type { Option } from '../../../domain/types';

export type Stage = 'loading' | 'play' | 'exhausted' | 'error';

export function useRoundState() {
  const [stage, setStage] = useState<Stage>('loading');
  const [round, setRound] = useState<ReadyRound>();
  const [choices, setChoices] = useState<Option[]>([]);
  const [selected, setSelected] = useState<string>();
  const [failed, setFailed] = useState(0);
  const locked = useRef(false);
  const questionRef = useRef<HTMLHeadingElement>(null);
  const revealRef = useRef<HTMLElement>(null);
  const nextRef = useRef<HTMLButtonElement>(null);

  function show(next: ReadyRound) {
    locked.current = false;
    setSelected(undefined);
    setRound(next);
    setChoices(optionsFor(next.challenge));
    setStage('play');
    setFailed(0);
  }

  return { stage, setStage, round, challenge: round?.challenge, choices, selected, setSelected,
    failed, setFailed, locked, show, questionRef, revealRef, nextRef };
}

export type RoundState = ReturnType<typeof useRoundState>;
