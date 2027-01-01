import { useState } from 'react';
import { notes } from '../../../tour';
import type { RoundState } from '../model/useRoundState';


export function StoryReveal({ view, busy, onNext }: {
  view: RoundState; busy: boolean; onNext: () => void;
}) {
  const challenge = view.challenge!;
  const correct = view.selected === challenge.correct_option_id;
  const { reveal } = challenge;
  const note = notes[challenge.id];
  const detail = reveal.detail ?? note?.detail;
  const [reading, setReading] = useState(false);
  const index = reading ? reveal.detail_index ?? 0 : 0;
  const source = note?.source ?? reveal.sources[index].url;
  return (
    <section className="reveal"  ref={view.revealRef} aria-live="polite">
      <div id="result" role="status" className={'feedback ' + (correct ? 'positive' : 'negative')}>
        {correct ? '✓ Correct' : '✕ Incorrect'}
      </div>
      <h2>
        {!correct && <span>Correct answer · </span>}
        {challenge.options.find(o => o.id === challenge.correct_option_id)?.text}
      </h2>
      <p id="explanation">{reading ? detail : reveal.story}</p>
      <div className="story-links">
        {detail && <button aria-pressed={reading} onClick={() => setReading(!reading)}>
          {reading ? '← The answer' : 'Read more →'}
        </button>}
        <a href={source} target="_blank" rel="noreferrer">Story source ↗</a>
      </div>
      <button aria-describedby="result explanation" aria-label="Next artwork" ref={view.nextRef} className="primary" onClick={onNext} disabled={busy}>
        {busy ? 'Loading…' : 'Next artwork'} <span aria-hidden="true">→</span>
      </button>
    </section>
  );
}
