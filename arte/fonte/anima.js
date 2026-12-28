// Linha do tempo a 24 q/s: poses-chave + molas (orelha, rabo, tufo). Cada animacao = lista de desenhos {p,x,d} (d = quadros que o desenho dura)
const BATIDA=60/170*24;
function molas(seq,ini,volta,gan=1){                                                                    // seq: poses por quadro; devolve movimento secundario por quadro
  const hd=p=>[p.curva*.8+p.corpo[0]+p.cab.x+(p.wx||0),(1-p.sy)*300+p.corpo[1]+p.cab.y,p.cab.r];
  const e={o:[0,0],l:[0,0],r:[0,0],q:[0,0],t:[0,0]},out=[];let a=hd(ini||seq[0]),va=[0,0,0];
  const passo=(m,w,z,f)=>{for(let k=0;k<4;k++){m[1]+=(-w*w*m[0]-2*z*w*m[1]+f)/4;m[0]+=m[1]/4}};
  const roda=g=>{for(const p of seq){const h=hd(p),v=[h[0]-a[0],h[1]-a[1],h[2]-a[2]],ac=[v[0]-va[0],v[1]-va[1],v[2]-va[2]];a=h;va=v;
    passo(e.o,.72,.26,.42*ac[0]-.55*ac[1]-.3*ac[2]);passo(e.l,.66,.24,.40*ac[0]+.50*ac[1]-.3*ac[2]);passo(e.r,.5,.24,.45*ac[0]-.7*ac[1]);passo(e.q,.42,.2,.6*ac[0]-1.0*ac[1]);passo(e.t,.95,.24,.035*ac[0]-.03*ac[1]);
    if(g){const c=(v,m)=>clamp(v,-m,m);out.push({orN:c(e.o[0]*gan,24),orL:c(e.l[0]*gan,24),rabo:c(e.r[0]*(gan+1)/2,30),rabo2:c(e.q[0]*(gan+1)/2,34),tufo:c(e.t[0]*gan,1.2)})}}};
  if(volta){for(let i=0;i<volta;i++)roda(false)}roda(true);return out}
const ZERO={};
function anima(C){                                                                                // C: {base, dir:{LEFT,DOWN,UP,RIGHT}, idle(f), miss, seg:[..]}
  const A={},B=C.base,N=17;
  const quad=f=>{const u=(f%BATIDA)/BATIDA,l=Math.sin(f/(2*BATIDA)*Math.PI*2),b=Math.pow(.5+.5*Math.cos(2*Math.PI*(u-.16)),1.25);return sobre(mistura(B,B,0),C.idle(b,l,u,f))};
  const monta=(ps,ds,ini,volta,gan)=>{const x=molas(ps,ini,volta,gan),o=[];let f=0;for(const d of ds){o.push({p:ps[f],x:x[f],d});f+=d}return o};
  A.idle=monta(Array.from({length:N},(_,f)=>quad(f)),[2,2,2,2,2,2,2,2,1],null,3,.42);
  const canta=(P,v,op={})=>{const E=op.E||[1.2,1.13,.95,.965,1.015,1.01,1,1,1,1],Sy=[.055,.03,-.045,-.03,.012,.008,0,0,0,0].map(q=>q*(v||1)),O=[1.12,1.18,.92,.9,1.05,1.02,.95,.95,1,1];
    return E.map((e,f)=>{const q=mistura(B,P,e);q.sy+=Sy[f];q.sx-=Sy[f]*.8;for(const k of['bN','bL','pN','pL'])for(const z of['t','v','frente','cima'])if(P[k]&&P[k][z]!==undefined)q[k][z]=P[k][z];if(q.boca&&P.boca){q.boca=sobre(P.boca,{});q.boca.o=Math.min(1.12,P.boca.o*O[f])}if(P.fenda){q.fenda=Math.min(1.32,P.fenda*O[f]);q.bojo=P.bojo}if(q.olho){q.olho.abre=clamp(q.olho.abre,0,1.12);q.olho.fecha=P.olho.fecha}if(op.f)op.f(q,f);return q})};
  for(const[d,P0]of Object.entries(C.dir)){const P=sobre(mistura(B,B,0),P0),v=P0._v??(d==='DOWN'?-1:1),ps=canta(P,v),ini=quad(0);
    A['sing'+d]=monta(ps,[1,1,1,2,2,3],ini);const ult=A['sing'+d].at(-1).x;
    const h=(P.fenda?[0,1,2]:[0,1]).map(i=>{const q=mistura(P,P,0);q.sy+=i?-.012:.008;q.cab.r+=i?1.2:-.6;q.cab.y+=i?2:-1;if(q.boca)q.boca.o=P.boca.o*(i?.82:1.0);if(P.fenda)q.fenda=P.fenda*[1,.86,.94][i];if(C.segura)C.segura(q,i,d);return q});
    A['sing'+d+'-hold']=h.map((p,i)=>({p,x:{orN:i?2:-1,orL:i?-2:1,rabo:i?3:-2,rabo2:i?5:-3,tufo:i?.12:-.05},d:P.fenda?2:3}));
    A['sing'+d+'-end']=[.5,.14].map((e,i)=>{const q=mistura(B,P,e);q.sy+=i?.012:-.02;if(q.boca)q.boca=sobre(e>.3?P.boca:B.boca,e>.3?{o:P.boca.o*.45}:{});if(P.fenda)q.fenda=i?.2:.5;if(q.olho)q.olho.fecha=undefined;return{p:q,x:{orN:i?-5:-9,orL:i?5:9,rabo:i?-5:-8,rabo2:-9,tufo:-.3},d:1}});
    if(C.miss){const M=C.miss(P0,d),R=sobre(mistura(B,B,0),M),pm=canta(R,-.8,{E:[1.28,1.1,.92,.97,1,1,1,1,1,1],f:(q,f)=>{q.cab.x+=[7,-6,5,-4,3,-2,1,0,0,0][f];q.boca.o=R.boca.o}});A['sing'+d+'miss']=monta(pm,[1,1,2,5],ini)}}
  if(C.base.bN)for(const l of Object.values(A))for(const d of l)for(const k of['bN','bL'])if(d.p[k].m)d.p[k].m[1]=Math.min(d.p[k].m[1],C.cfg==='miolo'?-104/Math.max(.7,d.p.sy):-54);
  if(C.extra)Object.assign(A,C.extra({A,B,quad,monta,canta}));
  {const g=C.cfg&&C.cfg.raboG;if(g)for(const l of Object.values(A))for(const q of l)if(q.x){q.x={...q.x,rabo:(q.x.rabo||0)*g,rabo2:(q.x.rabo2||0)*g}}return A}}
