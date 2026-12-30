import { useRef, useState } from 'react';
import type { Challenge } from '../../../domain/types';
import { useMeasurement } from './useMeasurement';
import { betaReport, newFeedback } from './feedback';
import { summarize } from './metrics';

export function usePlaytest() {
  const measurement = useMeasurement();
  const [feedback, setFeedback] = useState(newFeedback);
  const panel = useRef<HTMLDetailsElement>(null);
  const total = measurement.session ? summarize(measurement.session).total : undefined;
  const rounds = total ? total.answered + total.skipped : 0;
  const report = measurement.session
    ? JSON.stringify(betaReport(measurement.session, feedback), null, 2) : '';

  function start(challenge?: Challenge) {
    setFeedback(newFeedback());
    measurement.start(challenge);
    if (panel.current) panel.current.open = false;
  }

  function stop() {
    setFeedback(newFeedback());
    measurement.stop();
  }

  function open() {
    if (!panel.current) return;
    panel.current.open = true;
    panel.current.scrollIntoView({ block: 'start', behavior: 'instant' });
    panel.current.querySelector('summary')?.focus({ preventScroll: true });
  }

  return { ...measurement, start, stop, open, panel, feedback, setFeedback, total, rounds, report };
}

export type PlaytestModel = ReturnType<typeof usePlaytest>;
