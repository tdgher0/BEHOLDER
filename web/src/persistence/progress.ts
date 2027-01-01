import { guided } from '../tour';
import type { Progress } from '../domain/types';
import { database } from './database';

export const emptyProgress = (): Progress => ({ seen: [], answered: 0, correct: 0 });


declare const __CYCLE__: number;
const mode = guided ? 'hidden-stories-1' : 'current';
const progressKey = __CYCLE__ ? mode + "-" + __CYCLE__ : mode;
let fallback = emptyProgress();

export async function loadProgress(): Promise<Progress> {
  try {
    const db = await database();
    return await new Promise((resolve, reject) => {
      const request = db.transaction('progress', 'readonly').objectStore('progress').get(progressKey);
      request.onsuccess = () => {
        const value = request.result;
        if (value && Array.isArray(value.seen) &&
            Number.isInteger(value.answered) && Number.isInteger(value.correct)) {
          fallback = value;
        }
        resolve(fallback);
      };
      request.onerror = () => reject(request.error);
    });
  } catch { return fallback; }
}

export async function saveProgress(progress: Progress) {
  fallback = progress;
  try {
    const db = await database();
    await new Promise<void>((resolve, reject) => {
      const transaction = db.transaction('progress', 'readwrite');
      transaction.objectStore('progress').put(progress, progressKey);
      transaction.oncomplete = () => resolve();
      transaction.onerror = () => reject(transaction.error);
      transaction.onabort = () => reject(transaction.error);
    });
  } catch { /* Progress remains available in memory. */ }
}
