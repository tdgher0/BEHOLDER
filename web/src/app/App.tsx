import { Header } from '../components/Header';

import { useDiscovery } from '../features/discovery/model/useDiscovery';
import { DiscoveryRound } from '../features/discovery/ui/DiscoveryRound';
import { BetaPanel } from '../features/playtest/ui/BetaPanel';

export function App() {
  const game = useDiscovery();
  const { beta, view, progress } = game;
  const betaLabel = beta.session ? `Beta: ${Math.min(beta.rounds, 15)}/15` : 'Beta feedback';

  return (
    <div className="shell">
      <Header discovered={progress.answered} betaLabel={betaLabel} onBeta={beta.open} />
      <main id="main">
        <DiscoveryRound game={game} />
      </main>

      <BetaPanel beta={beta} challenge={view.selected === undefined ? view.challenge : undefined} />
    </div>
  );
}
