import { guided, itinerary } from '../tour';
import manifest from '../../gallery/content/manifest.json';

type Props = { discovered: number; betaLabel: string; onBeta: () => void };
export function Header({ discovered, betaLabel, onBeta }: Props) {
  const count = manifest.packs.reduce((n,p) => n+p.count,0);
  const total = guided ? itinerary.length : count;
  return <header className="header">
    <a className="brand" href={import.meta.env.BASE_URL} aria-label="BEHOLDER home">
      <svg viewBox="0 0 48 28" fill="none" stroke="currentColor" strokeWidth="1.6">
        <path d="M1 14 Q24 -11 47 14 Q24 39 1 14Z"/>
        <circle cx="24" cy="14" r="10"/><circle cx="24" cy="14" r="4" fill="currentColor"/>
      </svg>BEHOLDER</a>
    <span className="edition">{guided ? 'Hidden Stories' : 'The Collection'}</span>
    <a className="switch" href={guided ? '?collection=all' : './'}>
      {guided ? `All ${count} works` : 'Guided tour'}
    </a>
    <div className="counter" aria-live="polite">
      <span>{discovered} discovered</span>
      <progress value={discovered} max={total} aria-label="Collection progress"/> {total}
    </div>
    <button className="circle" aria-label={betaLabel} title={betaLabel} onClick={onBeta}>
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5">
        <path d="M4 4h16v12H9l-5 4zM8 9h8m-8 3h5"/></svg>
    </button>
  </header>;
}
