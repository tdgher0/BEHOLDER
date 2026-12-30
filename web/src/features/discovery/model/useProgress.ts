import { useRef, useState } from 'react';
import type { Progress } from '../../../domain/types';
import { emptyProgress, saveProgress } from '../../../persistence/progress';

export function useProgress() {
  const [progress, setProgress] = useState(emptyProgress);
  const current = useRef(progress);

  function update(value: Progress, persist = true) {
    current.current = value;
    setProgress(value);
    if (persist) void saveProgress(value);
  }

  return { progress, current, update };
}

export type ProgressModel = ReturnType<typeof useProgress>;
