// node exporta_casal.js sonho|broa pasta [parte] -> por desenho: C, I, F, Vz, Gr lado a lado, 6 px por pixel da arte (a gosma trabalha em 2 px)
const abre=require('./pagina.js'),fs=require('fs');const[,,quem,pasta,parte='0/1',so]=process.argv;const[pi,pn]=parte.split('/').map(Number);const T=[124,98];
(async()=>{fs.mkdirSync(pasta,{recursive:true});const{b,p,png}=await abre(['motor.js','bicho.js','elenco.js','miolo.js','arma.js','anima.js','poses.js','roubo.js','pixel.js','casal.js']);
const l=await p.evaluate(q=>{const A=anima(CASAL[q].C),l=[];for(const n in A)A[n].forEach((d,i)=>l.push({n,i,d:d.d}));return l},quem);
if(pi===0)fs.writeFileSync(pasta+'/lista.json',JSON.stringify({w:T[0],h:T[1],esc:1,l}));
for(let k=0;k<l.length;k++){if(k%pn!==pi)continue;const{n,i}=l[k];if(so&&!so.split(',').includes(n+'_'+i))continue;await png(`(a)=>{const[W,H]=a.T,E=CASAL[a.quem],A=(globalThis._A??=anima(E.C)),d=A[a.n][a.i],Q=new Grade(W,H,W/2,H-3,UM,5),r=E.f(Q,d.p,d.x),w=W*6,h=H*6,c=new OffscreenCanvas(w*5,h),x=c.getContext('2d');
  const dura=(m,li)=>{const o=Q.le(m.getContext('2d'),[-1e6,-1e6,1e6,1e6]),G=new Uint32Array(W*H);o.n.forEach((v,k)=>{if(v>=li*Q.s*Q.s)G[k]=0xffffffff});const t=new OffscreenCanvas(W,H);t.getContext('2d').putImageData(new ImageData(new Uint8ClampedArray(G.buffer),W,H),0,0);return t};
  x.imageSmoothingEnabled=false;x.drawImage(Q.saida(),0,0,w,h);x.drawImage(dura(r.F,.42),2*w,0,w,h);x.drawImage(dura(r.Vz,.5),3*w,0,w,h);x.imageSmoothingEnabled=true;x.drawImage(r.I,w,0,w,h);x.drawImage(r.Gr,4*w,0,w,h);return c}`,{T,quem,n,i},`${pasta}/${n}_${i}.png`)}
await b.close();console.log(quem,l.length)})()
