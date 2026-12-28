// Motor de pixel art. Os mesmos esqueletos e a mesma linha do tempo dos desenhos, so que cada peca vira pixel de verdade:
// uma cor por pixel (sem meio-tom), contorno de 1 pixel, cabeca recortada dos sprites do dono, tudo andando de pixel em pixel.
const UP=7.25;                                                             // unidades do esqueleto por pixel: bate com a grade dos sprites originais
const cor32=h=>(parseInt(h.slice(5,7),16)<<16|parseInt(h.slice(3,5),16)<<8|parseInt(h.slice(1,3),16)|0xff000000)>>>0;
const caixa=ls=>{let a=1e9,b=1e9,c=-1e9,d=-1e9;for(const l of ls)for(const q of l){if(q[0]<a)a=q[0];if(q[0]>c)c=q[0];if(q[1]<b)b=q[1];if(q[1]>d)d=q[1]}return[a,b,c,d]};
class Grade extends Quadro{
  constructor(W,H,ox,oy,u=UP,s=5){super(W*u,H*u,ox*u,oy*u,s/u);Object.assign(this,{u,s,W,H,X0:ox,Y0:oy,px:true,P:new Uint32Array(W*H),alfa:1})}
  cel(q){return[Math.floor(q[0]/this.u+this.X0),Math.floor(q[1]/this.u+this.Y0)]}
  // le a camada em blocos: cobertura e cor mais votada
  le(x,box,pal,peso){const s=this.s,W=this.W,H=this.H,x0=clamp(Math.floor(box[0]/this.u+this.X0)-2,0,W),y0=clamp(Math.floor(box[1]/this.u+this.Y0)-2,0,H),x1=clamp(Math.ceil(box[2]/this.u+this.X0)+2,0,W),y1=clamp(Math.ceil(box[3]/this.u+this.Y0)+2,0,H),w=x1-x0,h=y1-y0;
    const o={x0,y0,w,h,n:new Uint8Array(Math.max(0,w*h)),c:new Uint32Array(Math.max(0,w*h))};if(w<=0||h<=0)return o;
    const d=new Uint32Array(x.getImageData(x0*s,y0*s,w*s,h*s).data.buffer),L=w*s,P=pal&&pal.map(c=>[c&255,c>>8&255,c>>16&255]),me=this._me??=new Map(),ch=pal?pal.join():'';let M=me.get(ch);if(!M)me.set(ch,M=new Map());
    const prox=c=>{let i=M.get(c);if(i!==undefined)return i;const r=c&255,g=c>>8&255,b=c>>16&255;let m=1e9;i=0;P.forEach((q,j)=>{const e=(q[0]-r)**2+(q[1]-g)**2*1.3+(q[2]-b)**2;if(e<m){m=e;i=j}});M.set(c,i);return i};
    const v=pal?new Float32Array(pal.length):null;
    for(let j=0;j<h;j++)for(let i=0;i<w;i++){let n=0;if(pal)v.fill(0);const mp=pal?null:new Map();
      for(let b=0;b<s;b++){let k=(j*s+b)*L+i*s;for(let a=0;a<s;a++,k++){const c=d[k];if((c>>>24)<128)continue;n++;if(pal)v[prox(c&0xffffff)]++;else{const q=(c&0xffffff);mp.set(q,(mp.get(q)||0)+1)}}}
      const t=j*w+i;o.n[t]=n;if(n){if(pal){let m=0,z=0;for(let q=0;q<v.length;q++){const e=v[q]*(peso?peso[q]??1:1);if(e>m){m=e;z=q}}o.c[t]=pal[z]}else{let m=0,z=0;for(const[q,e]of mp)if(e>m){m=e;z=q}o.c[t]=(z|0xff000000)>>>0}}}
    return o}
  bota(x,y,c){if(x<0||y<0||x>=this.W||y>=this.H)return;if(this.alfa<1){if(this.alfa<.34?(x&1||y&1):this.alfa<.72&&(x+y&1))return}this.P[y*this.W+x]=c}
  ve(x,y){return x<0||y<0||x>=this.W||y>=this.H?0:this.P[y*this.W+x]}
  corta(x){if(!this.recorte)return;x.save();x.globalCompositeOperation='destination-in';x.fillStyle='#000';x.fill(this.recorte);x.restore()}
  // linha de 1 pixel, sem cotovelo
  fio(l,kmin=.28){const o=[];for(const q of l){if((q.k??1)<kmin)continue;const c=this.cel(q),u=o.at(-1);if(!u||u[0]!==c[0]||u[1]!==c[1])o.push(c)}
    for(let i=1;i<o.length-1;i++){const a=o[i-1],b=o[i+1];if(Math.abs(a[0]-b[0])===1&&Math.abs(a[1]-b[1])===1)o.splice(i,1)}return o}
  grupo(formas,{cor,sombra,tinta,sx=-5,sy=-6,pinta,linhas=[],cores,topo,limiar=.5,extra=[],semContorno,peso}={}){if(pinta&&this.extras)extra=[...extra,...this.extras];
    const x=this.camada(),U=p2d(...formas);formas.forEach((f,i)=>{x.fillStyle=(cores&&cores[i])||cor;x.fill(p2d(f))});
    if(sombra)this.lua(x,U,sx,sy,sombra);
    if(pinta){x.save();x.globalCompositeOperation='source-atop';pinta(x,U);x.restore()}
    if(topo){x.save();topo(x,U);x.restore()}
    this.corta(x);const box=caixa(formas),pal=[...new Set([cor,sombra,...(cores||[]),tinta,...extra].filter(Boolean).map(cor32))],m=this.le(x,box,pal,peso),lim=limiar*this.s*this.s,T=cor32(tinta),{x0,y0,w,h}=m,dentro=(i,j)=>i>=0&&j>=0&&i<w&&j<h&&m.n[j*w+i]>=lim;
    if(!semContorno){const y=this.camada();y.fillStyle=tinta;for(const f of formas)if(!f.semTinta)y.fill(traco(f,this.u*1.02,{var_:0}));this.corta(y);const c=this.le(y,box,[T]);
      for(let j=0;j<h;j++)for(let i=0;i<w;i++)if(!dentro(i,j)&&c.n[j*w+i]>this.s*this.s*.3&&(dentro(i-1,j)||dentro(i+1,j)||dentro(i,j-1)||dentro(i,j+1)))this.bota(x0+i,y0+j,T)}
    for(let j=0;j<h;j++)for(let i=0;i<w;i++)if(dentro(i,j))this.bota(x0+i,y0+j,m.c[j*w+i]);
    for(const l of linhas){const f=this.fio(l);if(f.length>1)for(const[a,b]of f)if(dentro(a-x0,b-y0))this.bota(a,b,l.cor??T)}
    return m}
  junta(x,op,al=1){if(x.canvas){this.corta(x);const m=this.le(x,[-1e6,-1e6,1e6,1e6]),l=this.s*this.s*.5;for(let j=0;j<m.h;j++)for(let i=0;i<m.w;i++)if(m.n[j*m.w+i]>=l)this.bota(m.x0+i,m.y0+j,m.c[j*m.w+i])}}
  // carimba uma peca de sprite: M leva o ponto da peca para a tela (em pixels). Parada = copia exata; girada = RotSprite (8x sem borrar, depois amostra)
  carimba(T,M,tinta,raiz){const[a,b,c,d,e,f]=M,W=this.W;
    if(a===1&&d===1&&!b&&!c){const X=Math.round(e)+T.x,Y=Math.round(f)+T.y;for(let j=0;j<T.h;j++)for(let i=0;i<T.w;i++){const v=T.p[j*T.w+i];if(v)this.bota(X+i,Y+j,v)}if(tinta)this.fecha(X-1,Y-1,T.w+2,T.h+2,(i,j)=>{i-=X;j-=Y;return i>=0&&j>=0&&i<T.w&&j<T.h?T.p[j*T.w+i]:0},tinta,raiz&&((i,j)=>j-Y+T.y<raiz));return}
    const up=T.up??=[0,0,0].reduce(o=>epx(o),{w:T.w,h:T.h,p:T.p}),D=a*d-b*c,cs=[[0,0],[T.w,0],[0,T.h],[T.w,T.h]].map(([i,j])=>[a*(i+T.x)+c*(j+T.y)+e,b*(i+T.x)+d*(j+T.y)+f]),[x0,y0,x1,y1]=caixa([cs]).map((v,i)=>i<2?Math.floor(v)-1:Math.ceil(v)+1);
    const am=(x,y)=>{const u=x+.5-e,v=y+.5-f,i=Math.floor(((d*u-c*v)/D-T.x)*8),j=Math.floor(((a*v-b*u)/D-T.y)*8);return i>=0&&j>=0&&i<up.w&&j<up.h?up.p[j*up.w+i]:0};
    const w=x1-x0,h=y1-y0,g=new Uint32Array(w*h);for(let j=0;j<h;j++)for(let i=0;i<w;i++)g[j*w+i]=am(x0+i,y0+j);
    for(let j=0;j<h;j++)for(let i=0;i<w;i++)if(g[j*w+i])this.bota(x0+i,y0+j,g[j*w+i]);
    if(tinta)this.fecha(x0,y0,w,h,(i,j)=>{i-=x0;j-=y0;return i>=0&&j>=0&&i<w&&j<h?g[j*w+i]:0},tinta,raiz&&((i,j)=>(a*(j+.5-f)-b*(i+.5-e))/D<raiz))}
  fecha(x0,y0,w,h,le,T,nao){const v=(i,j)=>{const c=le(i,j);return c&&c!==T};for(let j=y0;j<y0+h;j++)for(let i=x0;i<x0+w;i++)if(!le(i,j)&&!(nao&&nao(i,j))&&(v(i-1,j)||v(i+1,j)||v(i,j-1)||v(i,j+1)))this.bota(i,j,T)}
  celulas(L,X,Y,inc=0){for(const[i,j,c]of L)this.bota(X+i,Y+j+Math.round(i*inc),c)}
  saida(k=1){const c=new OffscreenCanvas(this.W*k,this.H*k),x=c.getContext('2d'),t=new OffscreenCanvas(this.W,this.H);t.getContext('2d').putImageData(new ImageData(new Uint8ClampedArray(this.P.buffer.slice(0)),this.W,this.H),0,0);x.imageSmoothingEnabled=false;x.drawImage(t,0,0,this.W*k,this.H*k);return c}
}
function epx({w,h,p}){const o=new Uint32Array(w*h*4),g=(x,y)=>x<0||y<0||x>=w||y>=h?0:p[y*w+x];for(let y=0;y<h;y++)for(let x=0;x<w;x++){const E=g(x,y),B=g(x,y-1),D=g(x-1,y),F=g(x+1,y),H=g(x,y+1),k=y*2*w*2+x*2,l=k+w*2;o[k]=o[k+1]=o[l]=o[l+1]=E;if(B!==H&&D!==F){if(D===B)o[k]=D;if(B===F)o[k+1]=F;if(D===H)o[l]=D;if(H===F)o[l+1]=F}}return{w:w*2,h:h*2,p:o}}
const extrasDe=C=>Object.entries(C).filter(([k,v])=>!['rim','luz','linguaL'].includes(k)&&typeof v==='string'&&v.length===7).map(e=>e[1]);
const mm=(A,B)=>[A[0]*B[0]+A[2]*B[1],A[1]*B[0]+A[3]*B[1],A[0]*B[2]+A[2]*B[3],A[1]*B[2]+A[3]*B[3],A[0]*B[4]+A[2]*B[5]+A[4],A[1]*B[4]+A[3]*B[5]+A[5]],mv=(x,y)=>[1,0,0,1,x,y],mr=g=>{if(!g)return[1,0,0,1,0,0];const c=Math.cos(g),s=Math.sin(g);return[c,s,-s,c,0,0]},me=(x,y)=>[x,0,0,y,0,0],mp=(M,q)=>[M[0]*q[0]+M[2]*q[1]+M[4],M[1]*q[0]+M[3]*q[1]+M[5]];
const passoG=(v,p,z=p)=>Math.abs(v)<z?0:Math.round(v/p)*p;
// ---- cabecas: PELE vem do pele.json
const PELE=globalThis.PELE_JSON||{};for(const d of Object.values(PELE)){const f=q=>{q.p=Uint32Array.from(q.p)};for(const k of['cranio','orN','orL','olhoN','olhoL'])if(d[k])f(d[k]);if(d.rostos)Object.values(d.rostos).forEach(f)}
// encaixe: acha o deslocamento em que o sprite cobre melhor o cranio do esqueleto parado
function ancora(cfg,K){if(K.anc)return K.anc;const ES=(cfg.esc??1)/UP,FX=cfg.espelha?-1:1,W=120,H=120,c=new OffscreenCanvas(W,H),x=c.getContext('2d'),Z=(l)=>{x.beginPath();curva(l,true,2).forEach((q,i)=>x[i?'lineTo':'moveTo'](60+q[0]*ES*FX,90+(q[1]-94)*ES));x.closePath();x.fill()};Z(cfg.cranio);Z(cfg.orelhaN.pts);Z(cfg.orelhaL.pts);
  const d=x.getImageData(0,0,W,H).data,A=new Uint8Array(W*H);for(let i=0;i<W*H;i++)A[i]=d[i*4+3]>127;const pc=[K.cranio,K.orN,K.orL].filter(Boolean),pts=[];for(const q of pc)for(let j=0;j<q.h;j++)for(let i=0;i<q.w;i++)if(q.p[j*q.w+i])pts.push([q.x+i,q.y+j]);
  let m=-1,r;for(let dy=20;dy<80;dy++)for(let dx=-20;dx<60;dx++){let n=0;for(const[i,j]of pts){const X=i+dx,Y=j+dy;if(X>=0&&Y>=0&&X<W&&Y<H&&A[Y*W+X])n++}if(n>m){m=n;r=[60-dx,90-dy]}}K.anc=r;return r}
function olhoPx(E,o,lado,T,rel,F=T){                                         // E: miolo original; altura muda com a palpebra, corte inclina com a raiva
  if(o.fecha){const n=lado==='N',a=n?{aperta:['.....##','..###..','##.....','..###..','.....##'],feliz:['.#####.','#.....#'],dorme:['#.....#','.#####.']}:{aperta:['##..','.###','...#','.###','##..'],feliz:['.##.','#..#'],dorme:['#..#','.##.']},b=a[o.fecha]||a.dorme,L=[];b.forEach((l,j)=>[...l].forEach((c,i)=>c==='#'&&L.push([i-(l.length>>1),j-(b.length>>1)+1,F])));return L}
  let R=[];for(let j=0;j<E.h;j++)R.push([...E.p.slice(j*E.w,j*E.w+E.w)]);const h=clamp(Math.round(E.h*rel+(rel>1.04?.35:0)),2,E.h+2);
  while(R.length<h)R.splice(R.length>>1,0,R[R.length>>1].slice());while(R.length>h)R.splice(R.length>4?1:0,1);
  const w=E.w,s=clamp(Math.round((o.ang||0)*1.5),-2,2);for(let i=0;i<w;i++){const t=(lado==='N'?i:w-1-i)/(w-1),c=Math.min(h-1,s>0?Math.round(s*(1-t)):Math.round(-s*t));for(let j=0;j<c;j++)R[j][i]=0}
  const dx=clamp(Math.round((o.ix||0)*2.2),-1,1);if(dx)R=R.map(l=>{const z=l.slice(),br=l.filter(Boolean).at(-1);for(let i=0;i<w;i++)if(l[i]){const q=l[i-dx];z[i]=q||l[i]}return z});
  const g=(i,j)=>i>=0&&j>=0&&i<w&&j<h&&R[j][i],L=[],X=w>>1,Y=E.h-h;for(let j=-1;j<=h;j++)for(let i=-1;i<=w;i++){const c=g(i,j);if(c)L.push([i-X,j+Y,c]);else if(g(i-1,j)||g(i+1,j)||g(i,j-1)||g(i,j+1))L.push([i-X,j+Y,T])}
  if((o.ang||0)>.75)for(let i=0;i<w;i++){const t=(lado==='N'?i:w-1-i)/(w-1);if(t<.62){let j=0;while(j<h&&!g(i,j))j++;L.push([i-X,j+Y-2,T])}}
  return L}
function bocaPx(m,C,T,k=1){const t=m.tipo??'fechada',o=m.o??0;if(t==='fechada'||o<.1){const s=(m.canto??0);return{h:0,L:s<-.3?[[-2,1,T],[-1,0,T],[0,0,T],[1,1,T]]:s>.3?[[-2,0,T],[-1,1,T],[0,1,T],[1,0,T]]:[[-1,0,T],[0,0,T],[1,0,T]]}}
  const w0=(m.w??1)*k,W=t==='O'?(o>.62?5:o>.3?4:3):Math.round((t==='E'?8:7)*w0),h=Math.max(1,Math.round(t==='A'?lerp(1,5.6,o):t==='E'?lerp(1,4.2,o):t==='O'?lerp(1.4,5,o):lerp(1.4,2.2,o))),R=[];
  for(let j=0;j<h;j++){let c=0;if(t==='A')c=j===h-1?(h>=4?2:h>1?1:0):j===h-2&&h>=5?1:0;else if(t==='E')c=j===h-1&&h>1?1:0;else if(t==='O')c=h>2&&(j===0||j===h-1)?1:0;else c=0;const l=Array(W).fill(0);for(let i=c;i<W-c;i++)l[i]=1;R.push(l)}
  const B=cor32(C.boca),D=cor32('#f3e9e4'),G=cor32(C.lingua),g=(i,j)=>i>=0&&j>=0&&i<W&&j<h&&R[j][i],L=[],X=W>>1;
  for(let j=-1;j<=h;j++)for(let i=-1;i<=W;i++){if(g(i,j)){let c=B;if(t==='dentes')c=h>2&&j===1?T:D;else{if(t!=='O'&&j===0&&h>1&&i>0&&i<W-1)c=D;if(t!=='O'&&j===1&&h>2&&(i===1||i===W-2))c=D;if(j===h-1&&h>=3||(j===h-2&&h>=5&&i>X-2&&i<X+2&&t==='A'))c=G}L.push([i-X,j,c])}else if(g(i-1,j)||g(i+1,j)||g(i,j-1)||g(i,j+1))L.push([i-X,j,T])}
  return{h,L}}
const TRES={lm:['##.','..#','.#.','..#','##.'],outros:['###','..#','.##','..#','###']};
function quantiza(p0){const p=sobre({...p0,fx:null},{}),u=UP,r=v=>Math.round(v/u)*u,A=.4476;p.fx=p0.fx;p.sy=1-Math.round((1-p.sy)*190/u)*u/190;p.sx=Math.abs(p.sx-1)<.045?1:p.sx;p.curva=r(p.curva*A)/A;p.corpo=p.corpo.map(r);p.cab.x=r(p.cab.x);p.cab.y=r(p.cab.y);if(p.wx)p.wx=r(p.wx);if(p.wy)p.wy=r(p.wy);for(const k of['bN','bL'])if(p[k].m)p[k].m=p[k].m.map(r);p.rabo=passoG(p.rabo||0,4);return p}
const UM=8;                                                                 // Miolo: 8 unidades por pixel = mesmo tamanho de pixel dos outros na tela
function quantizaMiolo(p0){const p=sobre({...p0,fx:null},{}),u=UM,r=v=>Math.round(v/u)*u;p.fx=p0.fx;p.sy=1-Math.round((1-p.sy)*452/u)*u/452;p.sx=Math.abs(p.sx-1)<.03?1:p.sx;p.curva=r(p.curva);p.quad=p.quad.map(r);p.peito=p.peito.map(r);p.avental=p.avental.map(r);p.cab.x=r(p.cab.x);p.cab.y=r(p.cab.y);p.cab.r=Math.round(p.cab.r/2)*2;for(const k of['bN','bL']){p[k].m=p[k].m.map(r);if(p[k].g!=null)p[k].g=Math.round(p[k].g/5)*5}for(const k of['pN','pL'])p[k].x=r(p[k].x);return p}
function cabecaPx(Q,cfg,p,x_,N0,qx){
  const K=PELE[cfg.nome],C=cfg.cor,FX=cfg.espelha?-1:1,ES=cfg.esc??1,T=K.tinta,H=cfg.h,hd=p.cab,u=UP,anc=ancora(cfg,K);
  const t=190/H,lean=Math.atan(2*p.curva*t/H)*180/Math.PI,g=passoG((hd.r+lean)*FX,3,3.6)*Math.PI/180,q=v=>Math.abs(v-1)<.075?1:v,sx=q((hd.sx??1)*(p.sx??1)),sy=q((hd.sy??1)*(p.sy??1));
  const N=[Math.round(N0[0]/u+Q.X0),Math.round(N0[1]/u+Q.Y0)],M=mm(mm(mv(N[0],N[1]),mm(mr(g),me(sx,sy))),mv(-anc[0],-anc[1])),inc=Math.tan(g);
  const yaw=Math.round(-(hd.yaw||0)*9*ES/u*1.15)*FX,pit=clamp(Math.round(-(hd.pit||0)*9*ES/u),-2,2);
  const or=(P,pv,a)=>mm(M,mm(mv(pv[0],pv[1]),mm(mr(passoG(a,4,3)*Math.PI/180),mv(-pv[0],-pv[1]))));
  const aN=clamp(((p.orN??0)+(x_.orN??0))*(K.atras?.3:.8),-30,26),aL=clamp(((p.orL??0)+(x_.orL??0))*(K.atras?.3:.6),-16,24);
  if(K.atras){Q.carimba(K.orL,or(K.orL,K.pL,aL),T);Q.carimba(K.orN,or(K.orN,K.pN,aN),T)}
  const longe=!K.atras&&K.orL&&passoG(aL,4,3)<0,oL=()=>Q.carimba(K.orL,or(K.orL,K.pL,aL),T,K.pL[1]+1);if(longe)oL();
  // boca primeiro para saber quanto o queixo desce
  const b=bocaPx(p.boca,C,T,ES>1.1?.86:1),alto=b.h>=3?1:0,mais=Math.max(0,b.h-alto-(K.H>64&&cfg.nome!=='urso'?2:cfg.nome==='urso'?2:2));
  let cr=K.cranio;if(K.rostos){const r=p.olho.rosto??(p.olho.fecha==='aperta'?'aperta':p.olho.fecha==='dorme'?'dorme':(p.olho.abre??1)>.8?'aberto':'triste');cr=K.rostos[r]}
  if(mais){const ch='j'+mais;cr=cr[ch]??=(()=>{const f=K.mand-cr.y,h=cr.h+mais,z=new Uint32Array(cr.w*h);for(let j=0;j<h;j++){const o=j<=f?j:j<=f+mais?f:j-mais;z.set(cr.p.subarray(o*cr.w,o*cr.w+cr.w),j*cr.w)}return{x:cr.x,y:cr.y,w:cr.w,h,p:z}})()}
  Q.carimba(cr,M,T);
  const em=(x,y)=>{const v=mp(M,[x+.5,y+.5]);return[Math.floor(v[0]+1e-6),Math.floor(v[1]+1e-6)]},base=(cfg.pose?.olho?.abre??POSE0.olho.abre);
  if(!K.rostos)for(const[l,E]of[['L',K.olhoL],['N',K.olhoN]]){const o={...p.olho,...(l==='L'?p.olhoL||{}:{})},[X,Y]=em(E.x+(E.w>>1),E.y+(o.fecha?E.h>>1:0));Q.celulas(olhoPx(E,o,l,T,(o.abre??base)/base,cfg.fechado?cor32(cfg.fechado):T),X+yaw,Y+pit,o.fecha?clamp(inc,-.2,.2):inc)}
  if(K.nariz){const[X,Y]=em(...K.nariz);Q.bota(X+yaw,Y+pit,cor32(C.nariz))}
  {const[X,Y]=em(K.boca[0],K.boca[1]);if(b.h||!K.rostos)Q.celulas(b.L,X+yaw,Y+Math.min(pit,1)-alto,inc)}
  if(!K.atras){if(K.orL&&!longe)oL();if(K.orN)Q.carimba(K.orN,or(K.orN,K.pN,aN),T,K.pN[1]+3)}
  return{M,N,em}}
