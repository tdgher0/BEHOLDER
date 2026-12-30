import type { Reveal } from '../../../domain/types';

export function StoryFacts({ reveal }: { reveal: Reveal }) {
  return (
    <>
      <dl className="story-facts">
        {reveal.creator && <><dt>Creator / origin</dt><dd>{reveal.creator}</dd></>}
        {reveal.date && <><dt>Date</dt><dd>{reveal.date}</dd></>}
        {reveal.method && <><dt>Method</dt><dd>{reveal.method}</dd></>}
      </dl>
      <div className="source-list">
        {reveal.sources.map(source =>
          <a href={source.url} key={source.url} target="_blank" rel="noreferrer">
            {source.title} ↗
          </a>)}
      </div>
    </>
  );
}
