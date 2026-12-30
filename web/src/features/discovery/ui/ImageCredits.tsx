import type { ImageCredit } from '../../../domain/types';

export function CreditLinks({ image }: { image: ImageCredit }) {
  return (
    <>
      <a href={image.source_page_url} target="_blank" rel="noreferrer">{image.attribution}</a>
      {' · '}
      <a href={image.license_url} target="_blank" rel="noreferrer">{image.license}</a>
    </>
  );
}

export function ImageCredits({ image }: { image: ImageCredit }) {
  return (
    <details>
      <summary>Image credits</summary>
      <p>
        <CreditLinks image={image} /> · {image.changes}
      </p>
    </details>
  );
}
