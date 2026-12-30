import { useEffect } from 'react';
import type { RoundState } from './useRoundState';

export function useHotkeys(view: RoundState, answer: (id: string) => void) {
  useEffect(() => {
    function handle(event: KeyboardEvent) {
      if (document.querySelector("dialog[open]") || event.altKey || event.ctrlKey || event.metaKey || event.repeat) return;
      const target = event.target;
      if (target instanceof Element && target.closest(
        'input, textarea, select, summary, a, button:not(.option), [contenteditable="true"]'
      )) return;
      if (view.stage !== 'play' || view.selected || !/^[1-4]$/.test(event.key)) return;
      const option = view.choices[Number(event.key) - 1];
      if (option) { event.preventDefault(); answer(option.id); }
    }
    window.addEventListener('keydown', handle);
    return () => window.removeEventListener('keydown', handle);
  }, [view, answer]);
}
