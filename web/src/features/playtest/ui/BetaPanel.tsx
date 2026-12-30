import type { Challenge } from '../../../domain/types';
import type { PlaytestModel } from '../model/usePlaytest';
import { BetaForm } from './BetaForm';

export function BetaPanel({ beta, challenge }: { beta: PlaytestModel; challenge?: Challenge }) {
  return (
    <details ref={beta.panel} className="playtest">
      <summary>Local playtest</summary>
      {!beta.session ?
        <>
          <p>Help test BEHOLDER: play at least 15 rounds at your own pace. Participation is optional.
            Measurements and feedback stay in memory until you close or reload the page.
            Nothing is sent or saved automatically.</p>
          <button className="primary beta-start" onClick={() => beta.start(challenge)}>
            Start playtest <span>→</span>
          </button>
        </> : <BetaForm beta={beta} />}
    </details>
  );
}
