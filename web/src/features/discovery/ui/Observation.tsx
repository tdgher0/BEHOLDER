import { useRef } from 'react';
import type { ReadyRound } from '../../../content/images';
import { imageURL } from '../../../content/images';
import { CreditLinks } from './ImageCredits';

export function Observation({ round, failed, onError, solved }: {
  round: ReadyRound; solved: boolean; failed: number; onError: () => void;
}) {
  const viewer = useRef<HTMLDialogElement>(null);
  const info = useRef<HTMLDialogElement>(null);
  const { challenge } = round;
  const { image, reveal } = challenge;
  const pending = !solved && challenge.tags[0]==='painting';
  const kind = pending ? challenge.tags[1] : '';
  const title = kind==='title' ? 'Name this painting' : reveal.work;
  const maker = kind==='artist' ? 'Artist to identify' : reveal.artist;
  const alt = pending ? title : image.alt;
  const src = failed ? imageURL(challenge) + '?retry=2' : round.src;
  const source = <a className="source" href={image.source_page_url} target="_blank"
    rel="noreferrer" onClick={e=>e.stopPropagation()}>Image source ↗</a>;
  return <section className="image-panel" aria-label="Artwork">
    <button className="image-matte" aria-label="Enlarge artwork" onClick={()=>viewer.current?.showModal()}>
      <img src={src} alt={alt} onError={onError} />
      <span className="expand circle"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.6">
        <path d="M4 10V4h6m4 0h6v6m0 4v6h-6m-4 0H4v-6"/></svg></span>
    </button>
    <div className="caption"><button className="caption-info" onClick={()=>info.current?.showModal()} aria-label="Artwork details and sources">
      <span><em>{title}</em>{maker} · {reveal.date}</span><i>ⓘ</i></button>{source}</div>
    <dialog ref={viewer} className="viewer" aria-label="Enlarged artwork"
      onClick={()=>viewer.current?.close()}>
      {source}<img className="full-art" src={src} alt={alt}/><button className="circle" aria-label="Close artwork">×</button>
    </dialog>
    <dialog ref={info} className="info" aria-label="Artwork details">
      <button className="circle" aria-label="Close details" onClick={()=>info.current?.close()}>×</button>
      <h2>{title}</h2>
      {pending ? <p>{maker} · {reveal.date}. Answer to reveal the full credits.</p> : <><p>{reveal.artist} · {reveal.date}</p>
      <p>{reveal.method}</p><p>{reveal.culture || image.alt}</p>
      <CreditLinks image={image}/> · {image.changes}
      <p>{reveal.sources.map((s,i)=><a key={i} href={s.url} target="_blank" rel="noreferrer">Source {i+1} ↗ </a>)}</p></>}
      {source}
    </dialog>
  </section>;
}
