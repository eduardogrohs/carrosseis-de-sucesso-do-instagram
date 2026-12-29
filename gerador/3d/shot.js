const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
(async()=>{const srv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));const e=path.extname(f);fs.readFile(f,(x,d)=>{if(x){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':{'.html':'text/html','.js':'text/javascript'}[e]||'application/octet-stream'});r.end(d)})}).listen(0);
const port=srv.address().port,[,,mode,...a]=process.argv;const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const times=mode=='test'?a.map(Number):null,W=mode=='test'?1:4,FPS=30;fs.mkdirSync('fr',{recursive:true});const t0=Date.now();
await Promise.all([...Array(W).keys()].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log(m.text()));
await p.goto(`http://localhost:${port}/scene.html`);await p.waitForFunction('window.ready',{timeout:60000});
if(times)for(const t of times){await p.evaluate(t=>draw(t),t);await p.screenshot({path:`t_${t}.jpg`,type:'jpeg',quality:85})}
else for(let i=w;i<26*FPS;i+=W){const f=`fr/${String(i).padStart(4,'0')}.jpg`;if(fs.existsSync(f))continue;await p.evaluate(t=>draw(t),i/FPS);await p.screenshot({path:f,type:'jpeg',quality:95})}}));
console.log('ms',Date.now()-t0);await b.close();srv.close()})()
