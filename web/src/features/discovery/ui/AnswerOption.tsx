import type { Option } from '../../../domain/types';

type Props = {
  option: Option; index: number; selected?: string;
  correct: string; onAnswer: (id: string) => void;
};

export function AnswerOption({ option, index, selected, correct, onAnswer }: Props) {
  const revealed = selected !== undefined;
  const state = !revealed ? '' : option.id === correct ? 'right'
    : option.id === selected ? 'wrong' : 'dim';
  return (
    <button className={'option ' + state} disabled={revealed} onClick={() => onAnswer(option.id)}>
      <span className="letter" aria-hidden="true">{index + 1}</span>
      <span>{option.text}</span>
      <span className="mark" aria-hidden="true">
        {state === 'right' ? '✓' : state === 'wrong' ? '×' : '→'}
      </span>
      {state === 'right' && <span className="sr-only">Correct answer</span>}
      {state === 'wrong' && <span className="sr-only">Your answer is incorrect</span>}
    </button>
  );
}
