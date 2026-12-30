let connection: Promise<IDBDatabase> | undefined;

export function database() {
  return connection ??= new Promise<IDBDatabase>((resolve, reject) => {
    try {
      const request = indexedDB.open('unseen-gallery-v1', 1);
      request.onupgradeneeded = () => request.result.createObjectStore('progress');
      request.onsuccess = () => resolve(request.result);
      request.onerror = () => reject(request.error);
      request.onblocked = () => reject(new Error('Storage blocked'));
    } catch (error) {
      reject(error);
    }
  });
}
