// node exporta.js CLM pasta  -> um PNG por desenho + lista.json. Miolo: camadas lado a lado (a gosma entra no Python)
const abre=require('./pagina.js'),fs=require('fs');const[,,quem,pasta,parte='0/1']=process.argv;const[pi,pn]=parte.split('/').map(Number);
const T={CLM:[840,620,.8],CCH:[640,620,.8],CRI:[640,620,.8],CUR:[1160,640,.8],CMI:[1120,1040,.75]}[quem],MG=quem==='CMI'?20:24;
(async()=>{fs.mkdirSync(pasta,{recursive:true});const{b,png}=await abre(['motor.js','bicho.js','elenco.js','miolo.js','arma.js','anima.js','poses.js','roubo.js','pixel.js']);
const l=await b.contexts()[0].pages()[0].evaluate(q=>{const A=anima(eval(q)),l=[];for(const n in A)A[n].forEach((d,i)=>l.push({n,i,d:d.d}));return l},quem);
if(pi===0)fs.writeFileSync(pasta+'/lista.json',JSON.stringify({w:T[0]*T[2],h:T[1]*T[2],esc:T[2],l}));
for(let k=0;k<l.length;k++){if(k%pn!==pi)continue;const{n,i}=l[k];await png(`(a)=>{const[W,H,S]=a.T,C=eval(a.quem),A=(globalThis._A??=anima(C)),d=A[a.n][a.i],Q=new Quadro(W,H,W/2,H-a.MG,S*2),r=desenha(Q,C,d.p,d.x),w=W*S,h=H*S;let t=[Q.c];
  if(a.quem==='CMI'){t=[Q.c,r.I,r.F,r.Vz,r.Gr];for(const v of['chaz','rilley','lm','urso'])t.push(...rouba(Q,r,v,a.k))}
  const c=new OffscreenCanvas(w*t.length,h),x=c.getContext('2d');x.imageSmoothingQuality='high';t.forEach((m,j)=>x.drawImage(m,j*w,0,w,h));return c}`,{T,quem,n,i,k,MG},`${pasta}/${n}_${i}.png`)}
await b.close();console.log(quem,l.length)})()
