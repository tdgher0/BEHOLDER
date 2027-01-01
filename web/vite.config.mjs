import {defineConfig} from 'vite';
import react from '@vitejs/plugin-react';
import {readFileSync,readdirSync,lstatSync} from 'node:fs';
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
    } else if(!st.isFile() || !(/^content\/(?:packs\/[a-f0-9]{24}\.json|media\/[a-f0-9]{64}\.webp)$/.test(rel)||['_headers','content/manifest.json','eye.svg','touch.png','robots.txt','sitemap.xml'].includes(rel))) {
      throw new Error('Unexpected public asset: '+rel);
    }
  }
}
checkPublic(selected);
const manifest = JSON.parse(readFileSync(path.join(selected, 'content/manifest.json'), 'utf8'));
const count = manifest.packs.reduce((total, pack) => total + pack.count, 0);
export default defineConfig({
  define: { __WORK_COUNT__: count, __CYCLE__: manifest.cycle ?? 0 },
  base: "./",
  plugins: [react(), {
    name: 'gallery-preview',
    generateBundle() {
      const tour = readFileSync(new URL('./src/tour.ts', import.meta.url), 'utf8');
      const packs = manifest.packs.filter(pack => pack.ids.some(id => tour.includes(id)));
      const index = JSON.stringify({ ...manifest, packs });
      this.emitFile({ type: 'asset', fileName: 'content/tour.json', source: index });
      const source = readFileSync(new URL('../docs/gallery.jpg', import.meta.url));
      this.emitFile({ type: 'asset', fileName: 'gallery.jpg', source });
    },
  }],
  publicDir: selected,
});
