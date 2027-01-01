import { useReconnect } from '../model/useReconnect';
import { guided } from '../../../tour';
import type { Discovery } from '../model/useDiscovery';

export function GameStatus({ view, navigation }: Pick<Discovery, 'view' | 'navigation'>) {
  useReconnect({ view, navigation });
  if (view.stage === 'loading') return (
    <section className="skeleton" aria-label="Loading next story" aria-busy="true">
      <div /><p>Finding something unexpected…</p>
    </section>
  );
  if (view.stage === 'error') return (
    <section className="message" role="alert">
      <div className="eyebrow">A brief pause</div>
      <h1>Something is still unseen.</h1>
      <p>We couldn’t load a usable image or content pack. Your progress is safe.</p>
      <button className="primary" onClick={() => void navigation.init()} disabled={navigation.busy}>
        Try again <span>↻</span>
      </button>
    </section>
  );
  if (guided && view.stage === 'exhausted') return (
    <section className="message">
      <div className="eyebrow">Hidden Stories</div>
      <h1>End of the tour</h1>
      <a className="primary" href="?collection=all">Explore the collection →</a>
      <button className="text-btn cycle-reset" onClick={() => void navigation.init(true)}>
        Replay the tour
      </button>
    </section>
  );
  if (view.stage === 'exhausted') return (
    <section className="message">
      <div className="eyebrow">Cycle complete</div>
      <h1>You’ve seen every story.</h1>
      <p>Check for fresh discoveries without replaying the stories you’ve already seen.</p>
      <button className="primary" onClick={() => void navigation.next()} disabled={navigation.busy}>
        Check for new discoveries <span>↻</span>
      </button>
      <button className="text-btn cycle-reset" onClick={() => void navigation.init(true)}
        disabled={navigation.busy}>Shuffle again</button>
    </section>
  );
  return null;
}
