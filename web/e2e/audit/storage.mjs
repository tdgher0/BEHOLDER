import assert from 'node:assert/strict';
export async function inspectStorage(p) {
  const storage=await p.evaluate(async()=>{
   const dbs=await indexedDB.databases(),cachesList=await caches.keys();
   const db=await new Promise((resolve,reject)=>{const r=indexedDB.open('unseen-v1',1);r.onsuccess=()=>resolve(r.result);r.onerror=()=>reject(r.error)});
   const progress=await new Promise((resolve,reject)=>{const r=db.transaction('progress','readonly').objectStore('progress').get('current');r.onsuccess=()=>resolve(r.result);r.onerror=()=>reject(r.error)});
   db.close();
   const keys=[];for(const name of cachesList){for(const req of await (await caches.open(name)).keys())keys.push(new URL(req.url).pathname)}
   return {localStorageKeys:Object.keys(localStorage),sessionStorageKeys:Object.keys(sessionStorage),databaseNames:dbs.map(d=>d.name),progressFields:Object.keys(progress).sort(),cacheNames:cachesList,cachePaths:keys};
  });
  assert.deepEqual(storage.localStorageKeys,[]);assert.deepEqual(storage.sessionStorageKeys,[]);
  assert.deepEqual(storage.databaseNames,['unseen-v1']);assert.deepEqual(storage.progressFields,['answered','correct','seen']);
  assert(storage.cachePaths.every(k=>/^\/content\/(manifest\.json|packs\/[\w-]+\.json)$/.test(k)));
  return storage;
}
