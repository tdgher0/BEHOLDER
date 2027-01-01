import { useLayoutEffect } from 'react';
import type { Discovery } from './useDiscovery';

export function useReconnect({ view, navigation }: Pick<Discovery, 'view' | 'navigation'>) {
  useLayoutEffect(() => {
    if (view.stage !== 'error' || navigation.busy) return;
    const recover = () => void navigation.init();
    window.addEventListener('online', recover);
    return () => window.removeEventListener('online', recover);
  }, [view.stage, navigation]);
}
