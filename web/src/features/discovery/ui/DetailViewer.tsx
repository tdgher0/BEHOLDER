import { useState } from 'react';
import type { MouseEvent, ReactNode, RefObject } from 'react';

type Props = {
  viewer: RefObject<HTMLDialogElement | null>;
  src: string;
  alt: string;
  source: ReactNode;
};

export function DetailViewer({ viewer, src, alt, source }: Props) {
  const [origin, setOrigin] = useState<string>();

  function zoom(event: MouseEvent<HTMLButtonElement>) {
    if (origin) return setOrigin(undefined);
    const box = event.currentTarget.getBoundingClientRect();
    const x = (event.clientX - box.left) / box.width;
    const y = (event.clientY - box.top) / box.height;
    setOrigin(event.detail ? `${x * 100}% ${y * 100}%` : 'center');
  }

  return (
    <dialog ref={viewer} className="viewer" aria-label="Enlarged artwork"
      onClose={() => setOrigin(undefined)}>
      <button className="magnifier" onClick={zoom} aria-pressed={!!origin}
        aria-label={origin ? 'Zoom out' : 'Zoom into painting'}>
        <img className="full-art" src={src} alt={alt}
          style={{ transformOrigin: origin }} />
        <span>{origin ? 'Tap to zoom out' : 'Tap a detail to zoom'}</span>
      </button>
      {source}
      <button className="circle" onClick={() => viewer.current?.close()}
        aria-label="Close artwork">×</button>
    </dialog>
  );
}
