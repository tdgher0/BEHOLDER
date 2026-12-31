export type Source = {
  url: string;
  title: string;
  retrieved_at: string;
  revision?: string | null;
};

export type Option = { id: string; text: string };

export type ImageCredit = {
  path: string; width: number; height: number;
  alt: string; sha256: string; phash: string;
  source_file_url: string; source_page_url: string;
  creator: string | null; license: string;
  license_url: string; attribution: string; changes: string;
};

export type Reveal = {
  detail_index?: number;
  detail?: string;
  culture?: string; work: string; artist: string; title: string; story: string;
  creator: string | null; date: string | null;
  method: string | null; sources: Source[];
};

export type Challenge = {
  schema_version: 1; id: string; entity_id?: string | null;
  image: ImageCredit; question: string; options: Option[];
  correct_option_id: string; reveal: Reveal;
  category: string; tags: string[]; difficulty?: number | null;
  curiosity_score: number; status: 'approved'; verified_at: string;
};

export type Pack = {
  path: string; count: number; ids: string[];
  image_hashes?: string[]; checksum: string;
};

export type Manifest = {
  schema_version: 1; content_version: string; generated_at: string;
  itinerary?: string[];
  packs: Pack[]; removed_ids: string[];
};

export type Progress = { seen: string[]; answered: number; correct: number };
