import type { Challenge, Manifest } from '../domain/types';
import { ROOT } from './cache';
import { loadChallenge } from './packs';

export type ReadyRound = { challenge: Challenge; src: string; decoded: HTMLImageElement };
export const imageURL = (challenge: Challenge) => ROOT + challenge.image.path;

async function preloadURL(url: string) {
  for (let attempt = 0; attempt < 2; attempt++) {
    const image = new Image();
    const src = url + (attempt ? '?retry=1' : '');
    image.src = src;
    let timer: ReturnType<typeof setTimeout> | undefined;
    try {
      const timeout = new Promise<never>((_, reject) => {
        timer = setTimeout(() => reject(new Error('Image timeout')), 8000);
      });
      await Promise.race([image.decode(), timeout]);
      return { src, decoded: image };
    } catch {
      image.removeAttribute('src');
    } finally {
      if (timer !== undefined) clearTimeout(timer);
    }
  }
}

/** Hints overlap image and pack loading; verified packs still control display. */
export async function loadRound(manifest: Manifest, id: string): Promise<ReadyRound | undefined> {
  const pack = manifest.packs.find(item => item.ids.includes(id));
  if (!pack) throw new Error('Missing challenge');
  const hint = pack.image_hashes?.[pack.ids.indexOf(id)];
  const early = hint ? preloadURL(ROOT + 'media/' + hint + '.webp') : undefined;
  const challenge = await loadChallenge(manifest, id);
  if (hint && (challenge.image.sha256 !== hint || challenge.image.path !== `media/${hint}.webp`)) {
    throw new Error('Manifest image index mismatch');
  }
  const loaded = await (early ?? preloadURL(imageURL(challenge)));
  return loaded ? { challenge, ...loaded } : undefined;
}
