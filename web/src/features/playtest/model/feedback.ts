import { summarize, type Playtest } from './metrics.ts';

export const moreAnswers = ['not-answered', 'yes', 'unsure', 'no'] as const;
export const issueAnswers = [
  'not-answered', 'no-issues', 'loading', 'layout', 'unclear', 'repetitive', 'other',
] as const;
export type BetaFeedback = {
  wouldPlayMore: typeof moreAnswers[number];
  biggestIssue: typeof issueAnswers[number];
};
export const newFeedback = (): BetaFeedback => ({
  wouldPlayMore: 'not-answered',
  biggestIssue: 'not-answered',
});

export function betaReport(session: Playtest, feedback: BetaFeedback) {
  return {
    ...summarize(session), version: 2,
    feedback: {
      wouldPlayMore: moreAnswers.includes(feedback.wouldPlayMore)
        ? feedback.wouldPlayMore : 'not-answered',
      biggestIssue: issueAnswers.includes(feedback.biggestIssue)
        ? feedback.biggestIssue : 'not-answered',
    },
  };
}
