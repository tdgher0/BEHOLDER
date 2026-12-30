import type { PlaytestModel } from '../model/usePlaytest';
import type { BetaFeedback } from '../model/feedback';

export function FeedbackFields({ beta }: { beta: PlaytestModel }) {
  return (
    <>
      <label className="beta-label" htmlFor="beta-more">
        Would you voluntarily play another 10 rounds?
      </label>
      <select id="beta-more" value={beta.feedback.wouldPlayMore}
        onChange={e => beta.setFeedback(f => ({ ...f,
          wouldPlayMore: e.target.value as BetaFeedback['wouldPlayMore'] }))}>
        <option value="not-answered">Prefer not to answer</option>
        <option value="yes">Yes</option>
        <option value="unsure">Not sure</option>
        <option value="no">No</option>
      </select>
      <label className="beta-label" htmlFor="beta-issue">What was the biggest issue, if any?</label>
      <select id="beta-issue" value={beta.feedback.biggestIssue}
        onChange={e => beta.setFeedback(f => ({ ...f,
          biggestIssue: e.target.value as BetaFeedback['biggestIssue'] }))}>
        <option value="not-answered">Prefer not to answer</option>
        <option value="no-issues">No issues</option>
        <option value="loading">Slow loading or broken image</option>
        <option value="layout">Layout or accessibility</option>
        <option value="unclear">Unclear question or reveal</option>
        <option value="repetitive">Repetitive content</option>
        <option value="other">Something else</option>
      </select>
    </>
  );
}
