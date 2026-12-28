const base_=c=>sobre(sobre(POSE0,c.pose||{}),{});
const DIR_LM={
 LEFT:{sx:1.04,sy:.97,curva:-46,corpo:[-20,4],peito:-1,cab:{x:-14,y:10,r:-9,yaw:.5,pit:.1},bN:{m:[-134,-112],b:-16,t:'aponta',cima:true},bL:{m:[-92,-62],b:-6,t:'punho'},olho:{abre:.95,ang:.6},boca:{tipo:'E',o:.75,w:1.1},orN:-24,orL:-20,rabo:14,tufo:.8},
 DOWN:{sx:1.1,sy:.8,curva:-6,corpo:[-2,14],cab:{x:-4,y:22,r:4,pit:.9,sx:1.04,sy:.97},bN:{m:[78,-44],b:14,t:'aberta',g:75},bL:{m:[-108,-46],b:-12,t:'aberta',g:110},olho:{abre:.7,ang:.9,iy:.4},boca:{tipo:'O',o:.8,w:1.1},orN:-6,orL:-22,rabo:-30,tufo:-.4},
 UP:{sx:.95,sy:1.1,curva:14,corpo:[2,-4],peito:.5,cab:{x:6,y:-8,r:16,yaw:-.1,pit:-1.1},bN:{m:[92,-78],b:22,t:'punho'},bL:{m:[-186,-236],b:-26,t:'punho'},olho:{abre:.9,ang:.2,iy:-.4},boca:{tipo:'A',o:1,w:1.15},orN:-20,orL:18,rabo:26,tufo:.5},
 RIGHT:{sy:.98,curva:46,corpo:[16,2],peito:1,cab:{x:12,y:4,r:12,yaw:-.6,pit:-.1},bN:{m:[156,-112],b:16,t:'aberta',g:-14,cima:true},bL:{m:[-24,-112],b:12,t:'punho',frente:true},olho:{abre:.85,ang:.3,ix:-.3},boca:{tipo:'A',o:.65,w:1},orN:-10,orL:-24,rabo:-10,tufo:-.9}};
const missLM=(P,d)=>{const q=mistura(sobre(mistura(CLM.base,CLM.base,0),P),CLM.base,.42);q.sy=(q.sy||1)*.93;q.sx=1.05;for(const k of['bN','bL']){q[k].t='punho';q[k].cima=false}q.cab.y+=10;q.cab.r*=1.15;q.olho={...q.olho,fecha:'aperta',abre:.5};q.boca={tipo:'dentes',o:.55,w:.95,canto:-.5};q.orN=(q.orN||0)-12;q.orL=(q.orL||0)+14;q.rabo=-26;q.tufo=-.8;return q};
const idleBicho=(b,l)=>({sy:1-.045*b+.012,sx:1+.032*b,curva:3*l,cab:{x:2.2*l,y:7*b-1,r:1.8*l,pit:.10*b},corpo:[1.5*l,3*b],_:0});
const soma=(B,d)=>{const q=mistura(B,B,0);const f=(a,b)=>{for(const k in b)if(typeof b[k]==='number'&&typeof a[k]==='number')a[k]=(k==='sx'||k==='sy')?a[k]*b[k]:a[k]+b[k];else if(Array.isArray(b[k])&&Array.isArray(a[k]))a[k]=a[k].map((v,i)=>v+b[k][i]);else if(b[k]&&typeof b[k]==='object')f(a[k]??={},b[k])};f(q,d);return q};
const CLM={cfg:LM,base:null,dir:DIR_LM};CLM.base=base_(LM);
CLM.idle=(b,l)=>{const q=soma(CLM.base,idleBicho(b,l));q.bN.m=V.add(q.bN.m,[2*l,3*b]);q.bL.m=V.add(q.bL.m,[2*l,3*b]);return q};CLM.miss=missLM;
// ---- cena da escopeta: mira 9 q, atira 14 q (clarao nos 2 primeiros), recarrega 16 q (ferrolho atras no q0-1, frente no q8), abaixa 8 q
const comArma=(CX,G0={})=>({A,B,quad,monta})=>{
  const G={x:34,y:-128,a:-3,s:0,...G0},cara={olho:{...B.olho,abre:.62,ang:1.1,ix:-.1},boca:{tipo:'fechada',o:0,w:1,canto:-.6}};
  const MIRA=sobre(mistura(B,B,0),{sx:1.02,sy:.965,curva:-12,corpo:[-4,3],cab:{...B.cab,x:-2,y:8,r:-5,yaw:.35,pit:.15},bN:{b:16,t:'punho',cima:false},bL:{b:14,t:'punho'},...cara,rabo:-6,tufo:0});
  const P=(e,o={},g={})=>{const q=sobre(mistura(MIRA,MIRA,0),o);for(const k of['sx','sy'])if(o[k])q[k]=o[k];q.arma={...G,...g};return q};
  // mira: tira de tras do corpo, sobe girando e assenta
  const ini=quad(0),mk=(t,g,sy=0,o={})=>{const q=mistura(B,MIRA,t);q.bN.t='punho';q.bL.t=t>.35?'punho':B.bL.t;q.sy+=sy;q.olho=sobre(q.olho,{});q.boca=sobre(cara.boca,{});q.arma={...G,...g};return sobre(q,o)};
  A.mira=monta([mk(.2,{x:58,y:-145,a:56,solta:1},-.03),mk(.55,{x:56,y:-124,a:34,solta:1},.02),mk(1.12,{x:28,y:-140,a:-12},.03),mk(1.06,{x:31,y:-134,a:-7},.0),mk(.98,{x:35,y:-125,a:-1},-.015),mk(1,{},0),mk(1,{},0),mk(1,{},0),mk(1,{},0)],[1,1,1,1,1,4],ini);
  A['mira-hold']=[0,1,2].map(i=>({p:P(0,{cab:{...MIRA.cab,y:8+[0,1.6,.6][i]}},{y:-128+[0,1.5,.5][i],a:-3+[0,.5,-.4][i]}),x:{orN:[0,1,-1][i],orL:0,rabo:[0,2,3][i],rabo2:[0,4,5][i],tufo:0},d:3}));
  // atira: coice para tras (direita), clarao no quadro 0
  const co=[1.0,1.25,1.05,.72,.45,.24,.1,-.05,-.08,-.03,0,0,0,0];
  A.atira=monta(co.map((k,f)=>{const q=P(0,{sx:1+.05*k,sy:.965-.05*k,curva:-12+74*k,corpo:[-4+20*k,3+3*k],cab:{...MIRA.cab,x:-2+22*k,y:8-7*k,r:-5+17*k,yaw:.35-.3*k,pit:.15-.5*k},olho:{...cara.olho,fecha:k>.4?'aperta':undefined},boca:k>.2?{tipo:'dentes',o:.7*Math.min(1,k),w:1.05,canto:-.3}:cara.boca,rabo:-6+30*k,orN:(B.orN||0)-22*Math.min(1,k),orL:(B.orL||0)-16*Math.min(1,k)},{x:34+50*k,y:-128-26*k,a:-3+21*k});
    q.fx=(Q,p)=>{const g=p.arma,b=boca_(g);if(f===0)clarao(Q,g,1.0,5);if(f===1)clarao(Q,g,.72,8);if(f>=2&&f<9){const u=(f-2)/7;fumaca(Q,V.add(b,[-34-30*u,-14-46*u]),26+22*u,.85*(1-u),11+(f>>1))}};return q}),[1,1,1,1,1,1,2,2,4],P(0));
  // recarrega: q0 puxa atras (passo 8), cartucho voa; q8 empurra a frente (passo 12). A arma fica na frente do peito, com as duas maos nela
  const sl=[.62,1.06,1,1,1,1,1,1,.12,-.05,0,0,0,0,0,0];
  const recarga=(R0,g0,ini)=>monta(sl.map((s,f)=>{const t=f<8?Math.min(1,[.7,1.15,1,.95,1,1,1,.9][f]):[-.35,-.15,.06,0,0,0,0,0][f-8],g={...g0,x:g0.x+8*t,y:g0.y+8*t,a:g0.a+4*t,s};
    const q=sobre(mistura(R0,R0,0),{sx:R0.sx+.025*t,sy:R0.sy-.05*t,curva:R0.curva+18*t,corpo:[R0.corpo[0]+4*t,R0.corpo[1]+3*t],cab:{...R0.cab,x:R0.cab.x+3*t,y:R0.cab.y+5*t,r:R0.cab.r+4*t,pit:(R0.cab.pit||0)+.35*t},olho:{...cara.olho,abre:f<8?.55:.72,iy:f<8?.35:0},boca:f===8||f===9?{tipo:'dentes',o:.45,w:.95,canto:.2}:cara.boca});q.arma=g;
    q.fx=(Q,p)=>{if(f>=1&&f<=9){const u=(f-1)/8.,c=armaPt(p.arma,[-20,-16]),X=c[0]+96*u+8,Y=c[1]-150*u+250*u*u;cartucho(Q,[X,Y],-.4+7.5*u)}};return q}),[1,1,1,1,1,1,2,1,1,2,4],ini);
  A.recarrega=recarga(MIRA,{...G,y:-116},P(0));
  A['recarrega-hold']=A['mira-hold'];
  A.abaixa=monta([mk(1.05,{y:-132,a:-8},.02),mk(.8,{x:48,y:-122,a:22,solta:1},-.02),mk(.5,{x:58,y:-132,a:46,solta:1},-.03),mk(.22,{x:60,y:-146,a:56,solta:1},-.02),quad(4),quad(5),quad(6),quad(7)],[1,1,1,1,2,2],P(0));
  // tiro no meio da musica (setas de tiro): coice, ferrolho, guarda
  A.tiro=[...A.atira.slice(0,7),...A.recarrega.filter((_,i)=>[0,1,3,5,7,8,9].includes(i)).map(q=>({...q,d:1})),...A.abaixa];
  if(CX!==CLM){delete A.recarrega;delete A['recarrega-hold'];return{}}
  // abertura do mod: ele ja esta em cena com a escopeta nas maos, respira na batida, recarrega e guarda
  const GA={x:18,y:-96,a:19,s:0},maos=q=>{q.bN={...q.bN,b:16,t:'punho',cima:false};q.bL={...q.bL,b:14,t:'punho'};return q};
  const AR=(b,l)=>{const q=maos(CLM.idle(b,l));q.cab=sobre(q.cab,{r:q.cab.r-2,yaw:.25,pit:(q.cab.pit||0)+.12});q.olho={...q.olho,abre:.7,ang:.5};q.boca={tipo:'fechada',o:0,w:1,canto:-.4};q.arma={...GA,x:GA.x+1.5*l,y:GA.y+7*b,a:GA.a+2*l};return q};
  A['idle-arma']=monta(Array.from({length:17},(_,f)=>{const u=(f%BATIDA)/BATIDA;return AR(Math.pow(.5+.5*Math.cos(2*Math.PI*(u-.16)),1.25),Math.sin(f/(2*BATIDA)*Math.PI*2))}),[2,2,2,2,2,2,2,2,1],null,3,.42);
  A['abertura-recarrega']=recarga(sobre(maos(mistura(B,B,0)),{sx:1.02,sy:.965,curva:-6,corpo:[-2,3],cab:{...B.cab,x:-1,y:6,r:-3,yaw:.25,pit:.15}}),GA,AR(0,0));
  A['abertura-guarda']=monta([.9,.55,.2].map((t,i)=>{const q=maos(mistura(B,AR(0,0),t));q.arma=[{x:44,y:-112,a:30,solta:1},{x:56,y:-130,a:50,solta:1},{x:60,y:-146,a:58,solta:1}][i];q.sy+=[-.03,.02,-.02][i];q.olho.abre=.8;return q}).concat([quad(3),quad(4),quad(5),quad(6),quad(7)]),[1,1,1,1,2,2],AR(0,0));
  return{}};
CLM.extra=comArma(CLM);
// ---- Chaz (cao azul, animado) e Rilley (gata vinho, ironica)
const CCH={cfg:CHAZ,base:base_(CHAZ),dir:{
 LEFT:{sx:1.03,sy:.98,curva:-42,corpo:[-18,3],peito:-1,cab:{x:-12,y:8,r:-8,yaw:.5,pit:0},bN:{m:[-112,-96],b:-16,t:'aberta',g:190,cima:true},bL:{m:[-40,-64],b:-10,t:'punho'},olho:{abre:1,ang:.2},boca:{tipo:'A',o:.7,w:1.1},orN:-20,orL:-18,rabo:18,tufo:.7},
 DOWN:{sx:1.1,sy:.8,curva:-10,corpo:[-2,12],cab:{x:-6,y:20,r:-4,pit:.8,sx:1.03,sy:.97},bN:{m:[40,-58],b:20,t:'punho'},bL:{m:[-50,-58],b:-20,t:'punho'},olho:{abre:.7,ang:.6,iy:.35},boca:{tipo:'O',o:.8,w:1.1},orN:-8,orL:-18,rabo:-26,tufo:-.4},
 UP:{sx:.95,sy:1.1,curva:12,corpo:[2,-4],peito:.4,cab:{x:4,y:-8,r:14,yaw:-.1,pit:-1.1},bN:{m:[62,-66],b:22,t:'punho'},bL:{m:[-132,-214],b:-24,t:'aberta',g:240},olho:{abre:1,ang:.1,iy:-.4},boca:{tipo:'A',o:1,w:1.15},orN:-16,orL:16,rabo:8,tufo:.5},
 RIGHT:{sy:.99,curva:42,corpo:[14,2],peito:1,cab:{x:10,y:2,r:12,yaw:-.6,pit:-.2},bN:{m:[118,-104],b:14,t:'aberta',g:-20,cima:true},bL:{m:[-14,-96],b:14,t:'aberta',g:20,frente:true},olho:{abre:.95,ang:.1,ix:-.3},boca:{tipo:'E',o:.75,w:1.05},orN:-10,orL:-20,rabo:-14,tufo:-.8}}};
CCH.idle=(b,l)=>{const q=soma(CCH.base,idleBicho(b*1.15,l));q.bN.m=V.add(q.bN.m,[2*l,3*b]);q.bL.m=V.add(q.bL.m,[2*l,3*b]);return q};
CCH.extra=comArma(CCH,{serrada:1});
const CRI={cfg:RIL,base:base_(RIL),dir:{
 LEFT:{sx:1.02,sy:.99,curva:-36,corpo:[-16,3],peito:-1,cab:{x:-12,y:6,r:-10,yaw:.5,pit:.1},bN:{m:[58,-70],b:26,t:'punho'},bL:{m:[-118,-132],b:-12,t:'aberta',g:170},olho:{abre:.75,ang:.7},boca:{tipo:'E',o:.7,w:1.1},orN:-14,orL:-12,rabo:-26},
 DOWN:{sx:1.09,sy:.81,curva:-16,corpo:[-4,12],cab:{x:-8,y:20,r:-7,pit:.9,sx:1.03,sy:.97},bN:{m:[-34,-56],b:-16,t:'solta',g:110},bL:{m:[-88,-60],b:-12,t:'solta',g:120},olho:{abre:.6,ang:1,iy:.4},boca:{tipo:'O',o:.7,w:1.1},orN:-16,orL:-14,rabo:-14},
 UP:{sx:.95,sy:1.09,curva:8,corpo:[2,-4],peito:.4,cab:{x:4,y:-8,r:18,yaw:-.1,pit:-1.1},bN:{m:[158,-150],b:14,t:'aberta',g:-60},bL:{m:[-52,-70],b:-24,t:'punho'},olho:{abre:.7,ang:.3,iy:-.4},boca:{tipo:'A',o:.95,w:1.1},orN:8,orL:8,rabo:-16},
 RIGHT:{sy:.98,curva:44,corpo:[14,2],peito:1,cab:{x:12,y:4,r:9,yaw:-.7,pit:0},bN:{m:[84,-52],b:24,t:'aberta',g:60},bL:{m:[-98,-118],b:16,t:'aponta',g:175},olho:{abre:.7,ang:.8,ix:-.3},boca:{tipo:'dentes',o:.6,w:1.1,canto:.5},orN:-16,orL:-14,rabo:-30}}};
CRI.idle=(b,l)=>{const q=soma(CRI.base,idleBicho(b*.95,-l));q.bN.m=V.add(q.bN.m,[2*l,3*b]);q.bL.m=V.add(q.bL.m,[2*l,3*b]);return q};
// ---- Urso: olha para a direita (o rig espelha), entao RIGHT = inclina para a frente dele. Canto contido, sem folego
const CUR={cfg:URSO,base:base_(URSO),dir:{
 RIGHT:{sx:1.02,sy:.985,curva:-40,corpo:[-10,8],cab:{x:-20,y:16,r:-9,yaw:.4,pit:.2},bL:{m:[-134,-136],b:-14,t:'punho',g:118},olho:{abre:.7,ang:-1.3},boca:{tipo:'O',o:.55,w:.95},sac:10},
 DOWN:{_v:-1,sx:1.07,sy:.86,curva:-22,corpo:[-2,14],cab:{x:-14,y:30,r:-13,yaw:.1,pit:.9},bN:{m:[-46,-100],b:-30,t:'solta',g:200},olho:{abre:.4,ang:-1.2,iy:.4},boca:{tipo:'E',o:.5,w:.95},sac:-6},
 UP:{sx:.97,sy:1.06,curva:4,corpo:[2,-2],cab:{x:-6,y:4,r:15,yaw:-.1,pit:-.9},bN:{m:[-36,-132],b:-30,t:'solta',g:205},olho:{abre:.55,ang:-1.5,iy:-.3},boca:{tipo:'A',o:.75,w:.95},sac:4},
 LEFT:{sy:.985,curva:30,corpo:[14,6],cab:{x:6,y:14,r:7,yaw:-.6,pit:.2},bL:{m:[-92,-118],b:-14,t:'punho',g:110},olho:{abre:.5,ang:-1.4,ix:.2},boca:{tipo:'A',o:.55,w:.9},sac:-14}}};
CUR.idle=(b,l,u,f)=>{const r=.5-.5*Math.cos(2*Math.PI*u),q=soma(CUR.base,{sy:1+.028*(r-.5),sx:1-.02*(r-.5),curva:3*l,cab:{x:1.5*l,y:5*(1-r)-2,r:2.2*(r-.5)*2+l},corpo:[l,-3*r]});q.boca={tipo:'O',o:.12+.34*r,w:.8};q.bN.m=V.add(q.bN.m,[0,-4*r]);q.bL.m=V.add(q.bL.m,[1.5*l,3*(1-r)]);q.sac=5*l;return q};
CUR.segura=(q,i)=>{q.cab.r+=i?1:-1};
CUR.extra=({A,B,quad,monta})=>{                                                                    // baleado: tranco, cambaleia, cai de costas, quica e fica
  const K=[// curva,sy,corpoX,cabR,pit,olho,boca,ang,lift,sangue,bracos
   [58,1.05,20,22,-.6,'f',1,0,0,.25],[74,1.03,26,28,-.8,'f',1,0,0,.5],[66,.99,24,24,-.7,'f',.9,3,0,.7],[52,.95,20,16,-.3,'f',.8,7,0,.85],[50,.93,20,14,-.2,'f',.7,12,0,1],[52,.93,20,14,-.2,'f',.65,20,0,1],[50,.95,18,14,-.2,'f',.6,33,0,1],[34,.97,12,8,-.2,'f',.55,52,0,1],[8,1,4,-2,-.2,'f',.6,76,0,1],[-34,.94,-8,-4,-.3,'f',.9,91,0,1],[-48,1.02,-12,-16,0,'f',.6,86,0,1],[-46,1.0,-10,-10,0,'f',.4,88,0,1],[-46,1,-10,-11,0,'f',.25,89,0,1],[-46,1,-10,-11,0,'f',.2,89,0,1],[-46,1,-10,-11,0,'f',.15,89,0,1],[-46,1,-10,-11,0,'f',.12,89,0,1]];
  const ps=K.map((k,f)=>{const q=sobre(mistura(B,B,0),{curva:k[0],sy:k[1],sx:1+(1-k[1])*.7,corpo:[k[2],4],cab:{...B.cab,x:k[2]*.6,y:6,r:k[3],yaw:-.2,pit:k[4]},olho:{...B.olho,fecha:f<8?'aperta':'dorme',abre:.3},boca:{tipo:f<9?'A':'O',o:k[6],w:.95},
      bN:{...B.bN,m:f<3?[74,-196]:f<8?[60,-170]:[66,-150],b:18,t:'aberta',g:f<8?-40:-20},bL:{...B.bL,m:f<3?[-150,-206]:f<8?[-128,-190]:[-60,-196],b:-10,t:'aberta',g:f<8?215:250},semSacola:true,sangue:k[9]});q.tomba=k[7];q.f=f;return q});
  A.baleado=monta(ps,[1,1,1,1,1,1,1,1,1,1,1,1,1,3],quad(0));
  A['baleado-hold']=[{...A.baleado.at(-1),d:6}];return{}};
// ---- Dom Miolo: olha para a direita. A boca e a rachadura (fenda)
const MB=sobre(sobre(MPOSE,{corpo:[0,0],rabo:0,orN:0,orL:0,tufo:0}),{});
const CMI={cfg:'miolo',base:MB,dir:{
 LEFT:{sx:1.02,sy:.98,curva:-62,quad:[14,0],peito:[-14,0],cab:{x:-14,y:8,r:-15},fenda:.92,bojo:.1,bN:{m:[-214,-318],b:-34,t:'aponta',g:188},bL:{m:[-34,-300],b:-62,t:'garra',g:200,frente:'corpo'},bib:-6,avental:[-12,0]},
 DOWN:{sx:1.10,sy:.80,curva:44,quad:[-34,0],peito:[10,0],cab:{x:20,y:34,r:20},fenda:.62,bojo:.55,bN:{m:[-150,-92],b:52,t:'garra',g:100},bL:{m:[176,-104],b:-64,t:'garra',g:78},pN:{x:-62,y:0,j:44,r:0},pL:{x:52,y:0,j:-44,r:0},bib:8,avental:[4,4]},
 UP:{sx:.94,sy:1.10,curva:-6,quad:[-4,0],peito:[-4,0],cab:{x:0,y:-14,r:-7},fenda:1.15,bojo:.15,bN:{m:[-268,-548],b:-70,t:'garra',g:-118},bL:{m:[262,-540],b:70,t:'garra',g:-62},pN:{x:-62,y:0,j:6,r:0},pL:{x:52,y:0,j:-6,r:0},bib:-12,avental:[0,-6]},
 RIGHT:{sx:1.03,sy:.97,curva:104,quad:[-30,0],peito:[14,0],cab:{x:26,y:12,r:19},fenda:.95,bojo:.05,bN:{m:[-150,-300],b:40,t:'punho',g:150},bL:{m:[258,-352],b:-22,t:'aberta',g:-6},bib:4,avental:[-14,0]}}};
CMI.idle=(b,l,u,f)=>{const q=soma(MB,{sy:1-.035*b+.008,sx:1+.025*b,curva:8*l,quad:[-3*l,0],cab:{x:3*l,y:8*b,r:2.6*l+1.5*b},fenda:.05*b,avental:[2*l,0]});q.bN.m=V.add(q.bN.m,[-3*l,5*b]);q.bL.m=V.add(q.bL.m,[4*l,6*b]);q.bN.g+=4*b;q.bL.g-=5*b;return q};
CMI.extra=({A,B,quad,monta})=>{
  const PX=sobre(mistura(B,B,0),{sx:1.0,sy:1.02,curva:-84,quad:[18,0],peito:[-18,0],cab:{x:-24,y:2,r:-20},fenda:.5,bojo:.2,bN:{m:[-60,-300],b:-30,t:'garra',g:150},bL:{m:[-236,-452],b:60,t:'garra',g:-120},bib:-8,avental:[-14,0]});
  const SO=sobre(mistura(B,B,0),{sx:1.05,sy:.94,curva:122,quad:[-34,0],peito:[20,0],cab:{x:34,y:16,r:24},fenda:1.1,bojo:.05,bN:{m:[-176,-250],b:44,t:'garra',g:160},bL:{m:[272,-300],b:-26,t:'aberta',g:10},bib:8,avental:[-18,0]});
  const est=(P,e)=>{const q=mistura(B,P,e);for(const k of['bN','bL'])for(const z of['t','frente'])if(P[k][z]!==undefined)q[k][z]=P[k][z];q.fenda=P.fenda;q.bojo=P.bojo;return q};
  A.joga=monta([est(PX,.6),est(PX,1.06),est(PX,1.1),est(PX,1.0),est(PX,1.04),est(SO,1.16),est(SO,1.1),est(SO,.98),est(SO,1),est(SO,.96),est(SO,.92),est(SO,.5),est(SO,.2)],[1,2,2,1,1,3,1,2],quad(0));
  const LV=sobre(mistura(B,B,0),{sx:.98,sy:.97,curva:-108,quad:[26,0],peito:[-24,0],cab:{x:-38,y:14,r:-30},fenda:1.25,bojo:.5,bN:{m:[-236,-392],b:-50,t:'garra',g:-150},bL:{m:[150,-420],b:-40,t:'garra',g:-40},bib:-14,avental:[-22,0]});
  A.leva=monta([est(LV,1.2),est(LV,1.12),est(LV,.96),est(LV,1.0),est(LV,1.03),est(LV,.98),est(LV,.9),est(LV,.86),est(LV,.55),est(LV,.5),est(LV,.2),est(LV,.1)],[1,1,2,2,2,2,2],quad(0));
  return{}};
const xMiolo=x=>({bib:(x.orL||0)*-.55,av:(x.rabo||0)*-.8,cab:(x.rabo2||0)*-.05,fenda:0,...x.extra});
function desenha(Q,C,p,x_={}){if(C.cfg==='miolo')return miolo(Q,p,xMiolo(x_));const x={...x_};if(p.arma){const g=p.arma,fx=p.fx;p=sobre({...p,fx:null},{});p.fx=fx;p.bN={...p.bN,m:armaPt(g,[34,10])};if(!g.solta)p.bL={...p.bL,m:armaPt(g,[-128+(g.s||0)*40,16]),frente:true};if(g.a>40){x.antes=()=>escopeta(Q,g)}else if(Q.px){p.bN={...p.bN,t:'nada'};if(!g.solta)p.bL={...p.bL,t:'nada'};x.entre=(_,k)=>empunha(Q,g,C.cfg.cor,k)}else x.entre=()=>escopeta(Q,g)}
  if(p.tomba!==undefined){                                                                          // Urso caindo: roda em torno do calcanhar; sacola e paes caem a parte
    const s=C.cfg.espelha?-1:1,q=Q.px?null:new Quadro(900,900,450,700,Q.esc);if(q)bicho(q,C.cfg,p,x);const a=p.tomba*Math.PI/180,cx=Q.x;const f=p.f,G=(X,Y)=>[s*X,Y];
    if(f>=9){const k=Math.min(1,(f-8)/5);Q.grupo([elipse(s*236,-3,66*k,9*k)],{cor:'#8e141b',sombra:'#5e0b11',tinta:'#3a0509',w:3,sx:-3,sy:-3,rimA:0})}
    if(Q.px){const g=new Grade(220,140,110,120);bicho(g,C.cfg,p,x);const uu=Q.u;Q.carimba({w:220,h:140,x:-110,y:-120,p:g.P},mm(mm(mv(Q.X0+Math.round(s*(46+16*Math.sin(a))/uu),Q.Y0-Math.round(54*Math.sin(a)/uu)),mr(s*passoG(p.tomba,3)*Math.PI/180)),mv(-Math.round(s*46/uu),0)),cor32(C.cfg.cor.tinta))}else{cx.save();cx.translate(s*(46+16*Math.sin(a)),-54*Math.sin(a));cx.rotate(s*a);cx.translate(-s*46,0);cx.imageSmoothingQuality='high';cx.drawImage(q.c,-450,-700,900,900);cx.restore()}
    const u=Math.min(1,f/9),bx=-128-30*u,by=Math.min(-2,-96-90*u+190*u*u);sacolaCaida(Q,s,bx,by,f,C.cfg);
    if(f<7){const r=rng(4),y=Q.camada();y.fillStyle='#a81820';for(let i=0;i<7;i++){const v=f+1,X=-20+(-3-9*r())*v*(i%3?1:-.8),Y=-170+(-11*r()-3)*v+1.25*v*v,R=(3+4*r())*(1-f/9);y.fill(p2d(elipse(s*X,Y,R*1.3,R)))}Q.junta(y)}
    if(f>=9&&f<13)fumaca(Q,[s*250,-30-5*(f-9)],26+7*(f-9),.75*(1-(f-9)/4),f);return}
  if(x.antes)x.antes();const r=bicho(Q,C.cfg,p,x);if(p.fx)p.fx(Q,p,r);return r}

function sacolaCaida(Q,s,x,y,f,cfg){const b={tinta:cfg.cor.tinta,w:4.2,rimA:.6,rim:'#ffcf94',rx:2.4,ry:2},M=q=>{const r=[s*q[0]+s*x,q[1]+y];if(q[2]!=null)r[2]=q[2];return r},t=Math.min(1,f/9),g=t*70*Math.PI/180,R=q=>{const v=V.rot([q[0],q[1]+26],g);const r=[v[0],v[1]-26];if(q[2]!=null)r[2]=q[2];return r};
  for(const[i,px,vx]of[[0,-20,-7],[1,8,-11],[2,-6,5]]){const u=clamp((f-6-i)/6,0,1);if(u>0){const X=px+vx*8*u,Y=-9-34*Math.sin(Math.PI*u)*(1-u*.4);Q.grupo([elipse(s*(x+X),Math.min(-8,y+Y),17,10,s*(.3+u*3*(vx>0?1:-1)))],{...b,cor:'#d99a4a',sombra:'#9a6426',sx:-2,sy:-4,w:3.6})}}
  Q.grupo([curva([[-26,-46,.4],[-10,-50],[10,-50],[26,-46,.4],[32,-10],[26,0,.3],[-26,0,.3],[-32,-10]].map(R).map(M),true,2.2)],{...b,cor:'#e6ebe8',sombra:'#b3bebd',sx:-5,sy:-6,extra:['#3f8f5c'],pinta:c=>{c.fillStyle='#3f8f5c';c.fill(p2d(curva([[-30,-28],[30,-28],[31,-18],[-31,-18]].map(q=>{q[2]=.8;return q}).map(R).map(M),true,2)))}});
  Q.grupo([curva([[-18,-46],[-22,-72],[-10,-78],[-8,-48]].map(R).map(M),true,2),curva([[18,-46],[22,-72],[10,-78],[8,-48]].map(R).map(M),true,2)],{...b,cor:'#e6ebe8',sombra:'#b3bebd',sx:-2,sy:-2,w:3.4})}
