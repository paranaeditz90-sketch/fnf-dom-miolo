// Motor de desenho: curvas -> polilinhas densas -> contorno de espessura variavel, sombra em 2 tons, luz de borda.
// Tudo passa por pontos (nao por ctx.transform), para que a deformacao (squash, curva do corpo) dobre o desenho sem afinar o traco.
const TAU=Math.PI*2, rad=d=>d*Math.PI/180;
const lerp=(a,b,t)=>a+(b-a)*t, clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const smooth=(a,b,x)=>{const t=clamp((x-a)/(b-a));return t*t*(3-2*t)};
const V={add:(a,b)=>[a[0]+b[0],a[1]+b[1]],sub:(a,b)=>[a[0]-b[0],a[1]-b[1]],mul:(a,k)=>[a[0]*k,a[1]*k],len:a=>Math.hypot(a[0],a[1]),
  norm:a=>{const l=Math.hypot(a[0],a[1])||1;return[a[0]/l,a[1]/l]},rot:(a,g)=>{const c=Math.cos(g),s=Math.sin(g);return[a[0]*c-a[1]*s,a[0]*s+a[1]*c]},mix:(a,b,t)=>[lerp(a[0],b[0],t),lerp(a[1],b[1],t)]};
function rng(seed){let s=seed>>>0||1;return()=>{s=(s+0x6D2B79F5)>>>0;let t=s;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296}}
// curva por pontos: [x,y] liso, [x,y,1] canto, [x,y,0.5] meio duro. devolve pontos {0:x,1:y,k:peso do traco,c:canto}
function curva(P,fechada=true,passo=2.2,T=.36){
  const n=P.length,out=[],g=i=>fechada?P[(i+n)%n]:P[clamp(i,0,n-1)];
  const mao=(i,dir)=>{const p=g(i),a=g(i-1),c=g(i+1),h=1-(p[2]||0);let t=V.norm(V.sub(c,a));const q=dir>0?c:a,d=V.len(V.sub(q,p));
    if(!fechada&&(i===0||i===n-1))return V.add(p,V.mul(V.sub(q,p),.3));
    return V.add(p,V.mul(t,dir*d*T*h))};
  const m=fechada?n:n-1;
  for(let i=0;i<m;i++){const p=g(i),q=g(i+1),a=mao(i,1),b=mao(i+1,-1),L=V.len(V.sub(a,p))+V.len(V.sub(b,a))+V.len(V.sub(q,b)),N=Math.max(3,Math.ceil(L/passo));
    const kp=p[3]??1,kq=q[3]??1;
    for(let j=0;j<N;j++){const t=j/N,u=1-t,x=[u*u*u*p[0]+3*u*u*t*a[0]+3*u*t*t*b[0]+t*t*t*q[0],u*u*u*p[1]+3*u*u*t*a[1]+3*u*t*t*b[1]+t*t*t*q[1]];
      x.k=lerp(kp,kq,smooth(0,1,t));x.c=j===0&&p[2]===1;out.push(x)}}
  if(!fechada){const q=P[n-1],x=[q[0],q[1]];x.k=q[3]??1;out.push(x)}
  return out}
const area=p=>{let a=0;for(let i=0,n=p.length;i<n;i++){const q=p[(i+1)%n];a+=p[i][0]*q[1]-q[0]*p[i][1]}return a/2};
const map=(pts,f)=>pts.map(p=>{const q=f(p);q.k=p.k;q.c=p.c;q.s=p.s;return q});
function horario(p){return area(p)<0?p.slice().reverse():p}
// tubo: linha central + raios -> contorno fechado, com k=0 na base (emenda sem traco) se abre=true
function tubo(C,R,{abre=true,passo=2.5,fade=.22,pontaK=1}={}){
  const c=curva(C,false,passo),n=c.length,ac=[0];for(let i=1;i<n;i++)ac.push(ac[i-1]+V.len(V.sub(c[i],c[i-1])));
  const L=ac[n-1],r=s=>{const x=s*(R.length-1),i=Math.min(R.length-2,Math.floor(x)),t=x-i;return lerp(R[i],R[i+1],t*t*(3-2*t))};
  const e=[],d=[];let T;
  for(let i=0;i<n;i++){const a=c[Math.max(0,i-1)],b=c[Math.min(n-1,i+1)];T=V.norm(V.sub(b,a));const N=[-T[1],T[0]],s=ac[i]/L,q=r(s),k=abre?smooth(.02,fade,s):1;
    const x=V.add(c[i],V.mul(N,q)),y=V.add(c[i],V.mul(N,-q));x.k=y.k=k;x.s=y.s=s;e.push(x);d.push(y)}
  const cap=(p,q,g0,k)=>{const o=[];for(let j=1;j<9;j++){const g=g0-Math.PI*j/9,x=[p[0]+Math.cos(g)*q,p[1]+Math.sin(g)*q];x.k=k;o.push(x)}return o};
  const Tf=V.norm(V.sub(c[n-1],c[n-2])),Ti=V.norm(V.sub(c[1],c[0])),gf=Math.atan2(Tf[0],-Tf[1]),gi=Math.atan2(-Ti[0],Ti[1]);
  const o=[...e,...cap(c[n-1],r(1),gf,pontaK),...d.reverse(),...cap(c[0],r(0),gi,abre?0:1)];
  o.fim=c[n-1];o.dir=Math.atan2(Tf[1],Tf[0]);o.centro=c;return o}
const elipse=(x,y,a,b=a,g=0,n=44)=>{const o=[];for(let i=0;i<n;i++){const t=i/n*TAU,q=V.rot([Math.cos(t)*a,Math.sin(t)*b],g),p=[x+q[0],y+q[1]];p.k=1;o.push(p)}return o};
function trilha(ctx,pts,fechada=true){ctx.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)ctx.lineTo(pts[i][0],pts[i][1]);if(fechada)ctx.closePath()}
const p2d=(...l)=>{const p=new Path2D();for(const s of l)trilha(p,horario(s));return p};
const LUZ=V.norm([-.72,-.69]);                                            // luz quente vem da esquerda/alto
// traco de espessura variavel: uniao de quadrilateros + bolinhas numa so trilha (sem emendas no antisserrilhado)
function traco(pts,w,{fechada=true,var_=.26,fora=true,luz=LUZ,fio=3.1}={}){
  const P=new Path2D(),n=pts.length,poli=q=>{if(area(q)<0)q=q.reverse();trilha(P,q)};
  const sg=fechada?(area(pts)>0?1:-1):0,m=fechada?n:n-1,H=[];
  for(let i=0;i<n;i++){const a=fechada?pts[(i-1+n)%n]:pts[Math.max(0,i-1)],b=fechada?pts[(i+1)%n]:pts[Math.min(n-1,i+1)],T=V.norm(V.sub(b,a)),N=[T[1]*(sg||1),-T[0]*(sg||1)];
    H.push([N,w*(pts[i].k??1)*(1-(fechada?var_*(N[0]*luz[0]+N[1]*luz[1]):0))])}
  {const W=H.map(h=>h[1]),r=5;for(let i=0;i<n;i++){let a=0,k=0;for(let j=-r;j<=r;j++){const q=fechada?(i+j+n*8)%n:clamp(i+j,0,n-1),g=1-Math.abs(j)/(r+1);a+=W[q]*g;k+=g}H[i][1]=a/k}}     // peso do traco sem degraus
  const D=(p,a)=>{if(a>.03){P.moveTo(p[0]+a,p[1]);P.arc(p[0],p[1],a,0,TAU)}};
  for(let i=0;i<m;i++){const j=(i+1)%n,p=pts[i],q=pts[j],a=H[i][1],b=H[j][1];if(a<.03&&b<.03)continue;const T=V.norm(V.sub(q,p)),A=H[i][0],B=H[j][0];
    poli([V.add(p,V.mul(A,a)),V.add(q,V.mul(B,b)),V.add(q,V.mul(B,-b)),V.add(p,V.mul(A,-a))]);
    if(T[0]*A[0]*0+Math.abs(T[0]*A[0]+T[1]*A[1])>.1||p.c||(!fechada&&i===0))D(p,a);          // disco so onde a curva fecha muito: sem serrilhado nos trechos lisos
    if(p.c&&fechada){const u=V.norm(V.sub(p,pts[(i-1+n)%n])),v=T,n1=[u[1]*sg,-u[0]*sg],n2=[v[1]*sg,-v[0]*sg],bi=V.add(n1,n2),c=V.len(bi)/2;            // ponta viva nos cantos (tufo, orelha): meia-esquadria
      if(sg*(u[0]*v[1]-u[1]*v[0])>0&&c<.97){const d=V.norm(bi),t=Math.min(fio,1/Math.max(c,.05))*a;poli([p.slice(0,2),V.add(p,V.mul(n1,a)),V.add(p,V.mul(d,t)),V.add(p,V.mul(n2,a))])}}}
  if(!fechada){const a=H[n-1][1],p=pts[n-1];if(a>.03){P.moveTo(p[0]+a,p[1]);P.arc(p[0],p[1],a,0,TAU)}}
  return P}
const corda=(P,w0=.15,w1=.15)=>{const c=curva(P,false,1.6),n=c.length;c.forEach((p,i)=>{const t=i/(n-1);p.k*=Math.min(1,lerp(w0,1,smooth(0,.3,t)),lerp(w1,1,smooth(0,.3,1-t)))});return c}; // linha interna afinando nas pontas
// ---- camadas
class Quadro{
  constructor(w,h,ox,oy,esc){Object.assign(this,{w,h,ox,oy,esc});this.c=new OffscreenCanvas(Math.round(w*esc),Math.round(h*esc));this.x=this.prep(this.c)}
  prep(c){const x=c.getContext('2d');x.setTransform(this.esc,0,0,this.esc,this.ox*this.esc,this.oy*this.esc);x.lineJoin='round';x.lineCap='round';return x}
  camada(){const c=new OffscreenCanvas(this.c.width,this.c.height),x=this.prep(c);return x}
  junta(x,op='source-over',a=1){this.x.save();this.x.setTransform(1,0,0,1,0,0);this.x.globalCompositeOperation=op;this.x.globalAlpha=a;this.x.drawImage(x.canvas,0,0);this.x.restore()}
  // recorte da forma F menos a forma deslocada: meia-lua de sombra/luz. blur opcional suaviza a borda interna
  lua(x,F,dx,dy,cor,{blur=0,op='source-atop',a=1}={}){const l=this.camada();l.fillStyle=l.strokeStyle=cor;l.fill(F);l.lineWidth=1.8;l.stroke(F);l.globalCompositeOperation='destination-out';l.save();if(blur)l.filter=`blur(${blur*this.esc}px)`;l.translate(dx,dy);l.fillStyle='#000';l.fill(F);l.restore();
    x.save();x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation=op;x.globalAlpha=a;x.drawImage(l.canvas,0,0);x.restore()}
  // grupo: formas unidas (sem linha interna), sombreadas e contornadas por fora
  grupo(formas,{cor,sombra,tinta,w=5,sx=-5,sy=-6,rim,rimA=.9,rx=2.6,ry=2.2,pinta,linhas=[],cores,topo,blur=.6,wL=.4}={}){
    const x=this.camada(),U=p2d(...formas);
    formas.forEach((f,i)=>{x.fillStyle=(cores&&cores[i])||cor;x.fill(p2d(f));x.lineWidth=.7;x.strokeStyle=x.fillStyle;x.stroke(p2d(f))});
    if(sombra)this.lua(x,U,sx,sy,sombra,{blur});
    if(pinta){x.save();x.globalCompositeOperation='source-atop';pinta(x,U);x.restore()}
    if(rim)this.lua(x,U,rx,ry,rim,{a:rimA,blur:.35});
    x.fillStyle=tinta;for(const l of linhas)x.fill(traco(l,l.w??w*wL,{fechada:false}));
    if(topo){x.save();topo(x,U);x.restore()}
    x.globalCompositeOperation='destination-over';x.fillStyle=tinta;for(const f of formas)if(!f.semTinta)x.fill(traco(f,f.w??w));
    x.globalCompositeOperation='source-over';this.junta(x);return x}
}
// ---- animacao
function mistura(a,b,t){if(typeof a==='number'&&typeof b==='number')return lerp(a,b,t);if(Array.isArray(a)&&Array.isArray(b))return a.map((v,i)=>mistura(v,b[i],t));
  if(a&&b&&typeof a==='object'&&typeof b==='object'){const o={};for(const k of new Set([...Object.keys(a),...Object.keys(b)]))o[k]=k in a?(k in b?mistura(a[k],b[k],t):a[k]):b[k];return o}return t<.5?a:b}
function sobre(base,extra){if(!extra)return structuredClone(base);if(Array.isArray(extra)||typeof extra!=='object')return extra;const o=structuredClone(base??{});for(const k in extra)o[k]=typeof extra[k]==='object'&&!Array.isArray(extra[k])?sobre(o[k],extra[k]):extra[k];return o}
const facil={lin:t=>t,sai:t=>1-(1-t)**3,entra:t=>t**3,vai:t=>t*t*(3-2*t),passa:t=>{const c=1.9;return 1+(c+1)*(t-1)**3+c*(t-1)**2}};
