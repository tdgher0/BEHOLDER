import type { Challenge } from './types';

export function isChallenge(value: unknown): value is Challenge {
  if (typeof value !== 'object' || !value) return false;
  const record = value as Challenge;
  return record.schema_version === 1 &&
    record.status === 'approved' &&
    typeof record.id === 'string' &&
    typeof record.question === 'string' &&
    Array.isArray(record.options) &&
    record.options.length === 4 &&
    new Set(record.options.map(option => option.id)).size === 4 &&
    record.options.every(option => typeof option.text === 'string') &&
    record.options.some(option => option.id === record.correct_option_id) &&
    typeof record.image?.path === 'string' &&
    /^media\/[a-f0-9]{64}\.webp$/.test(record.image.path) &&
    typeof record.reveal?.story === 'string' &&
    Array.isArray(record.reveal.sources);
}
