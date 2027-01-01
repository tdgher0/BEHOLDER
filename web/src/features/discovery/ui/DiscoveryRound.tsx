import type { Discovery } from '../model/useDiscovery';
import { Observation } from './Observation';
import { Question } from './Question';
import { StoryReveal } from './StoryReveal';
import { GameStatus } from './GameStatus';

export function DiscoveryRound({ game }: { game: Discovery }) {
  const { view, navigation, actions } = game;
  if (view.stage !== 'play' || !view.round) return <GameStatus view={view} navigation={navigation} />;
  return (
    <>
      <Observation key={view.challenge!.id} round={view.round} solved={view.selected !== undefined}
        failed={view.failed} onError={actions.imageError} />

      <article className="panel">
        {view.selected !== undefined ?
          <StoryReveal key={view.round.challenge.id} view={view} busy={navigation.busy} onNext={actions.continueRound} /> :
          <>
            <Question view={view} onAnswer={actions.answer} />
            <div className="below">
              <small>Choose one answer</small>
              <button aria-label="Skip artwork" onClick={actions.skip} disabled={navigation.busy}>
                Skip artwork <span>→</span>
              </button>
            </div>
          </>}
      </article>
    </>
  );
}
