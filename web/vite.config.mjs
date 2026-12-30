import {defineConfig} from 'vite';
import react from '@vitejs/plugin-react';
import {existsSync,readdirSync,lstatSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import path from 'node:path';

const selected=fileURLToPath(new URL('./gallery',import.meta.url));
function checkPublic(dir){
  for(const ent of readdirSync(dir,{withFileTypes:true})){
    const p=path.join(dir,ent.name);
    const rel=path.relative(selected,p).split(path.sep).join('/');
    const st=lstatSync(p);
    if(st.isSymbolicLink()) throw new Error('Unexpected symlink in public assets: '+rel);
    if(st.isDirectory()){
      if(!['content','content/packs','content/media'].includes(rel)) throw new Error('Unexpected public directory: '+rel);
      checkPublic(p);
    } else if(!st.isFile() || !(/^content\/(?:packs\/[a-f0-9]{24}\.json|media\/[a-f0-9]{64}\.webp)$/.test(rel)||['_headers','content/manifest.json'].includes(rel))) {
      throw new Error('Unexpected public asset: '+rel);
    }
  }
}
checkPublic(selected);
export default defineConfig({base:"./",plugins:[react()],publicDir:selected});
