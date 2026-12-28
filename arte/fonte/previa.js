// node previa.js TMP quadros i/n   |   node previa.js TMP tempos t1,t2,... saida   (le mod/ por rota local)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const[T,modo,arg,sai]=process.argv.slice(2),A=path.join(__dirname,'..');
(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERRO',e.message));p.on('console',m=>console.log('[pag]',m.text()));
await p.route('http://mod.local/**',r=>{const u=decodeURIComponent(new URL(r.request().url()).pathname);if(u=='/')return r.fulfill({contentType:'text/html',body:'<html></html>'});const f=u.startsWith('/tmp/')?T+u.slice(4):A+u;if(!fs.existsSync(f)){console.log('FALTA',f);return r.abort()}r.fulfill({body:fs.readFileSync(f)})});
await p.goto('http://mod.local/');await p.addScriptTag({content:['motor.js','previa_pag.js'].map(f=>fs.readFileSync(path.join(__dirname,f),'utf8')).join('\n')});await p.evaluate('carrega()');
const pega=async(e,f,q='image/png')=>{const s=await p.evaluate(`(async()=>{const c=${e};const u=new Uint8Array(await(await c.convertToBlob({type:'${q}',quality:.97})).arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)})()`);fs.writeFileSync(f,Buffer.from(s,'base64'))};
if(modo=='tempos'){for(const t of arg.split(','))await pega(`noTempo(${t})`,`${sai}_${t}.png`)}
else{const[i,n]=arg.split('/').map(Number),D=await p.evaluate('DUR'),Q=Math.round(D*24);fs.mkdirSync(T+'/pv',{recursive:true});if(!i)console.log('dur',D,'quadros',Q);for(let k=i;k<Q;k+=n)await pega(`quadroPrevia(${k})[0]`,`${T}/pv/${String(k).padStart(4,'0')}.jpg`,'image/jpeg')}
await b.close()})()
