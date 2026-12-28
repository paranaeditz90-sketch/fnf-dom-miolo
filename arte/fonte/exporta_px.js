// node exporta_px.js CLM pasta [parte] -> um PNG por desenho, na resolucao do pixel. Miolo: C, F (tracos do rosto) e Vz (vazio) lado a lado, na mesma grade
const abre=require('./pagina.js'),fs=require('fs');const[,,quem,pasta,parte='0/1']=process.argv;const[pi,pn]=parte.split('/').map(Number);
const T={CLM:[132,90],CCH:[132,90],CRI:[96,90],CUR:[180,96],CMI:[140,131]}[quem];
(async()=>{fs.mkdirSync(pasta,{recursive:true});const{b,p,png}=await abre(['motor.js','bicho.js','elenco.js','miolo.js','arma.js','anima.js','poses.js','roubo.js','pixel.js']);
const l=await p.evaluate(q=>{const A=anima(eval(q)),l=[];for(const n in A)A[n].forEach((d,i)=>l.push({n,i,d:d.d}));return l},quem);
if(pi===0)fs.writeFileSync(pasta+'/lista.json',JSON.stringify({w:T[0],h:T[1],esc:1,l}));
for(let k=0;k<l.length;k++){if(k%pn!==pi)continue;const{n,i}=l[k];await png(`(a)=>{const[W,H]=a.T,C=eval(a.quem),A=(globalThis._A??=anima(C)),d=A[a.n][a.i],M=a.quem==='CMI',Q=M?new Grade(W,H,W/2,H-3,UM,5):new Grade(W,H,W/2,H-3),r=desenha(Q,C,d.p,d.x);if(!M)return Q.saida();
  const c=new OffscreenCanvas(W*3,H),x=c.getContext('2d');x.drawImage(Q.saida(),0,0);[r.F,r.Vz].forEach((m,j)=>{const o=Q.le(m.getContext('2d'),[-1e6,-1e6,1e6,1e6]),G=new Uint32Array(W*H),li=(j?.5:.42)*Q.s*Q.s;o.n.forEach((v,k)=>{if(v>=li)G[k]=0xffffffff});const t=new OffscreenCanvas(W,H);t.getContext('2d').putImageData(new ImageData(new Uint8ClampedArray(G.buffer),W,H),0,0);x.drawImage(t,(j+1)*W,0)});return c}`,{T,quem,n,i},`${pasta}/${n}_${i}.png`)}
await b.close();console.log(quem,l.length)})()
