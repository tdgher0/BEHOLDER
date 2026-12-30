import type { RoundState } from '../model/useRoundState';


export function StoryReveal({ view, busy, onNext }: {
  view: RoundState; busy: boolean; onNext: () => void;
}) {
  const challenge = view.challenge!;
  const correct = view.selected === challenge.correct_option_id;
  const { reveal } = challenge;
  return (
    <section className="reveal" ref={view.revealRef} aria-live="polite">
      <div className={'feedback ' + (correct ? 'positive' : 'neutral')}>
        {correct ? '✓ You found it.' : 'The answer'}
      </div>
      <h2>{challenge.options.find(o=>o.id===challenge.correct_option_id)?.text}</h2>
      <p>{reveal.story}</p>
      <a href={reveal.sources[0].url} target="_blank" rel="noreferrer">Explore the source ↗</a>
      <button aria-label="Next discovery" ref={view.nextRef} className="primary" onClick={onNext} disabled={busy}>
        {busy ? 'Loading…' : 'Next artwork'} <span aria-hidden="true">→</span>
      </button>
    </section>
  );
}
