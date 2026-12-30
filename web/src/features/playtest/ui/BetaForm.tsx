import type { PlaytestModel } from '../model/usePlaytest';
import { FeedbackFields } from './FeedbackFields';
import { ReportActions } from './ReportActions';

export function BetaForm({ beta }: { beta: PlaytestModel }) {
  const count = Math.min(beta.rounds, 15);
  return (
    <>
      <div className="beta-progress">
        <label htmlFor="beta-progress">{count} of 15 suggested rounds</label>
        <progress id="beta-progress" max={15} value={count} />
      </div>
      <p className="test-summary" aria-live="polite">
        {beta.total!.answered} answered · {beta.total!.skipped} skipped · {beta.total!.continued} reveals continued
      </p>
      {beta.rounds >= 15 &&
        <p className="beta-complete" role="status">Thanks! You can share feedback now or keep exploring.</p>}
      <FeedbackFields beta={beta} />
      <p>Timing includes idle time and is capped at two minutes per event. Copy or download this anonymous
        summary and share it with the person who invited you only if you agree.</p>
      <ReportActions beta={beta} />
    </>
  );
}
