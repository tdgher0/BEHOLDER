import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import {gzipSync} from 'node:zlib';
const dist=path.resolve('dist'), manifest=JSON.parse(fs.readFileSync(path.join(dist,'content/manifest.json'),'utf8'));
const mime={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.json':'application/json','.webp':'image/webp'};
const bodies=new Map();
const server=http.createServer((req,res)=>{
 const url=new URL(req.url,'http://localhost');const f=path.resolve(dist,url.pathname==='/'?'index.html':url.pathname.slice(1));
 if(!f.startsWith(dist+path.sep)||!fs.existsSync(f)||!fs.statSync(f).isFile()){res.writeHead(404);return res.end()}
 const ext=path.extname(f),gzip=ext!=='.webp'&&/gzip/.test(req.headers['accept-encoding']||'');
 const key=f+':'+gzip;
 if(!bodies.has(key)){const raw=fs.readFileSync(f);bodies.set(key,gzip?gzipSync(raw):raw)}
 const body=bodies.get(key);const immutable=/\/(assets|content\/(packs|media))\//.test(url.pathname);
 res.writeHead(200,{'Content-Type':mime[ext]||'application/octet-stream','Content-Length':body.length,'Cache-Control':immutable?'public, max-age=31536000, immutable':'no-cache',...(gzip?{'Content-Encoding':'gzip','Vary':'Accept-Encoding'}:{})});res.end(body);
});
await new Promise((resolve,reject)=>{server.on('error',reject);server.listen(0,'127.0.0.1',resolve)});
const base='http://127.0.0.1:'+server.address().port;

export { manifest, base, server };
