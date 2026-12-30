import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
const dist=path.resolve('dist'), output=path.resolve(process.env.AUDIT_OUTPUT||'../.cache/prelaunch');
fs.mkdirSync(output,{recursive:true});
const headers={
 'Content-Security-Policy':"default-src 'self'; img-src 'self' data:; script-src 'self'; style-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'",
 'X-Content-Type-Options':'nosniff','Referrer-Policy':'strict-origin-when-cross-origin','X-Frame-Options':'DENY'
};
const types={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.json':'application/json','.webp':'image/webp'};
const server=http.createServer((req,res)=>{
 const u=new URL(req.url,'http://localhost'),file=path.resolve(dist,u.pathname==='/'?'index.html':u.pathname.slice(1));
 if(req.method!=='GET'||!file.startsWith(dist+path.sep)||!fs.existsSync(file)||!fs.statSync(file).isFile()){res.writeHead(404);return res.end()}
 res.writeHead(200,{...headers,'Content-Type':types[path.extname(file)]||'application/octet-stream'});res.end(fs.readFileSync(file));
});
await new Promise((ok,err)=>{server.on('error',err);server.listen(0,'127.0.0.1',ok)});
const base='http://127.0.0.1:'+server.address().port;

export { server, base, output };
