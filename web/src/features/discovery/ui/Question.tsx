import { guided, itinerary } from '../../../tour';
import type { RoundState } from '../model/useRoundState';
import { AnswerOption } from './AnswerOption';

export function Question({ view, onAnswer }: {
  view: RoundState; onAnswer: (id: string) => void;
}) {
  const challenge = view.challenge!;
  return (
    <section className="question" aria-labelledby="question">
      <div className="eyebrow">{guided
        ? `Hidden Stories · ${itinerary.indexOf(challenge.id)+1} of ${itinerary.length}`
        : challenge.tags[1]==='missing' ? 'Complete the museum note' : 'Look closer'}</div>
      <h1 className={challenge.question.length>83 ? 'long' : ''} id="question" tabIndex={-1} ref={view.questionRef}>{challenge.question}</h1>
      <div className="options">
        {view.choices.map((option, index) =>
          <AnswerOption key={option.id} option={option} index={index}
            selected={view.selected} correct={challenge.correct_option_id}
            onAnswer={onAnswer} />)}
      </div>
    </section>
  );
}
