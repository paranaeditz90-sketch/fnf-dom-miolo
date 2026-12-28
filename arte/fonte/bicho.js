// Bichos (LM, Chaz, Rilley, Urso): mesmo esqueleto, desenho de cabeca proprio de cada um. Medidas tiradas dos pixel arts do dono (escala 0,445).
// Origem do mundo: chao, entre os pes. Todos desenhados olhando para a ESQUERDA (o "3" nunca e espelhado).
const RIM={quente:'#f0b070',frio:'#8f7fb0'};
const LM={nome:'lm',fechado:'#926da2',h:284,olheira:1,cor:{pelo:'#38272f',orelha:'#36292c',sombra:'#251a20',longe:'#2b1e25',tinta:'#0e0813',tres:'#caa3af',branco:'#f5e3e9',brancoS:'#d3b8c1',iris:'#bd99ca',irisS:'#926da2',pupila:'#5d4370',nariz:'#0e0813',lingua:'#a8506a',boca:'#2a0b18',rim:'#c98a5e',luz:'#46323b'},
  cranio:[[-70,-87,.6],[-72,-112],[-59,-144,1],[-40,-122],[-13,-101,1],[-2,-129,1],[9,-105,.3],[40,-101],[78,-89],[106,-69],[137,-33,1],[121,-27,.6],[122,10],[112,52],[88,82],[45,94],[0,96],[-50,97],[-88,95],[-108,83],[-117,57],[-121,22],[-121,-18,.6],[-137,-24,1],[-121,-50],[-110,-70],[-92,-80]],
  orelhaN:{piv:[74,-44],pts:[[42,-62,0,0],[33,-34,0,.12],[41,-4,0,.9],[52,28],[60,62],[61,84],[57,103,1],[72,99,.4],[94,102],[121,96],[139,75],[144,42],[138,8],[128,-18],[113,-40,0,.55],[92,-62,0,0],[66,-70,0,0]]},
  orelhaL:{piv:[-116,-30],pts:[[-104,-46],[-124,-34],[-138,-10],[-147,24],[-150,60],[-145,86],[-131,99],[-115,98],[-102,80],[-98,30]]},
  olhoN:{c:[-6,37],w:36,t:15,b:58},olhoL:{c:[-94,39],w:14.5,t:20,b:57},irisN:17.5,irisL:10.5,narizP:[-69,61],bocaP:[-60,77],
  marcas:'riscos',linhasRosto:[[[-79,-36],[-92,-27],[-104,-14],[-107,8]],[[-30,-108],[-22,-94],[-20,-84]],[[34,-99],[48,-92],[58,-84]]],rabo:'peludo',dedos:true,ombroN:[30,-166],ombroL:[-44,-164]};
function rostoOlho(x,hp,cfg,E,o,lado,e){const Z=cfg.esc??1;                 // olho achatado em cima (tedio); e: abre, ang, baixo, ix, iy, isc, fecha
  const C=cfg.cor,[cx,cy0]=o.c,w=o.w,a=e.abre??1,cy=cy0,top=lerp(o.b-6,o.t-6,clamp(a,0,1.5))+0,bot=o.b-(e.baixo??0)*14;
  const s=lado==='N'?1:-1,ang=(e.ang??0)*(lado==='N'?1:.75);  // ang>0 = bravo (canto da frente/nariz mais baixo)
  const nariz=-s*w,fora=s*w;                                // N: nariz a esquerda; L: nariz a direita
  const yN=top+ang*9,yF=top-ang*4+(lado==='N'?1.5:1.5);
  if(e.fecha){const k=e.fecha==='aperta';const L=k?(lado==='N'?[[cx+w*.95,cy-13],[cx-w*.55,cy+4,1],[cx+w*.85,cy+17]]:[[cx-w*.9,cy-11],[cx+w*.6,cy+3,1],[cx-w*.8,cy+14]]):[[cx-w,cy+(e.fecha==='feliz'?8:2)],[cx-w*.1,cy+(e.fecha==='feliz'?-6:13)],[cx+w,cy+(e.fecha==='feliz'?8:1)]];
    x.fillStyle=C.tinta;x.fill(traco(map(corda(L,.3,.3),hp),(lado==='N'?4.4:3.8)*Z,{fechada:false}));return}
  const arco=(a>1?(a-1)*16:0);
  const F=curva([[cx+nariz,yN+2,.9],[cx+nariz*.3,lerp(yN,yF,.35)-arco-1],[cx+fora*.5,lerp(yN,yF,.75)-arco*.9-1],[cx+fora,yF+4,.8],[cx+fora*.94,lerp(yF,bot,.62)],[cx+fora*.5,bot-1.5],[cx+nariz*.25,bot],[cx+nariz*.86,lerp(yN,bot,.66)]],true,1.6);
  const FF=map(F,hp),P=p2d(FF);
  x.save();x.clip(P);x.fillStyle=C.branco;x.fill(P);
  const sp=[[cx-60,cy-90],[cx+60,cy-90],[cx+60,top+11],[cx-60,top+11+ang*5]];x.fillStyle=C.brancoS;x.fill(p2d(map(sp,hp)));
  const r=(lado==='N'?cfg.irisN:cfg.irisL)*(e.isc??1),ix=cx+(lado==='N'?-w*.5:w*0-3.2)+(e.ix??0)*(lado==='N'?9:4.6),iy=lerp(o.t,o.b,.44)+(e.iy??0)*9,ry=(lado==='N'?r*1.16:r*1.75);
  const I=map(elipse(ix,iy,r,ry),hp);x.fillStyle=C.iris;x.fill(p2d(I));
  x.save();x.clip(p2d(I));x.fillStyle=C.irisS;x.fill(p2d(map([[ix-50,cy-90],[ix+50,cy-90],[ix+50,iy+1],[ix-50,iy+1]],hp)));
  x.fillStyle=C.pupila;x.fill(p2d(map(elipse(ix-1,iy-1,r*.36,ry*.46),hp)));x.restore();
  x.fillStyle='#ffffff';x.globalAlpha=.85;x.fill(p2d(map(elipse(ix-r*.42,iy-ry*.36+ (a<.75?5:0),r*.2,r*.2),hp)));x.globalAlpha=1;x.restore();
  x.fillStyle=C.tinta;x.fill(traco(FF,(lado==='N'?2.1:1.9)*Z,{var_:0}));
  const pal=corda([[cx+nariz*1.07,yN+3.5],[cx+nariz*.3,lerp(yN,yF,.35)-arco-1.5],[cx+fora*.5,lerp(yN,yF,.75)-arco*.9-1.5],[cx+fora*1.13,yF+4+ (e.cilio??1)*-1]],.55,.25);
  x.fill(traco(map(pal,hp),(lado==='N'?4.3:3.6)*Z,{fechada:false}));
  if(cfg.olheira&&a<1.1){const ol=corda([[cx+fora*.62,bot+7],[cx+nariz*.05,bot+8.5],[cx+nariz*.7,bot+4.5]],.05,.05);x.globalAlpha=.55;x.fill(traco(map(ol,hp),1.5,{fechada:false}));x.globalAlpha=1}
}
// bocas: tipo fechada | aberta(A,O,E) | dentes. retorna quanto o queixo desce
function rostoBoca(x,hp,cfg,m){
  const C=cfg.cor,[bx,by]=cfg.bocaP,t=m.tipo??'fechada',w=m.w??1,o=m.o??0;
  if(t==='fechada'){x.fillStyle=C.tinta;x.fill(traco(map(corda([[bx-11*w,by+(m.canto??0)*-4+1.5],[bx,by-1.2],[bx+11*w,by+(m.canto??0)*-4+1.5]],.3,.3),hp),2.3,{fechada:false}));return}
  const W=26*w,H=lerp(4,44,o);let F;
  if(t==='O')F=elipse(bx-1,by+H*.42-4,W*.62,H*.56).map(p=>p);
  else if(t==='E')F=curva([[bx-W*1.08,by-3-H*.1,.7],[bx-W*.3,by-5],[bx+W*.6,by-7],[bx+W*1.2,by-10-(m.canto??0)*5,.8],[bx+W*.95,by+H*.38],[bx+W*.1,by+H*.72],[bx-W*.75,by+H*.45]],true,1.6);
  else F=curva([[bx-W*.92,by-4,.7],[bx-W*.2,by-7],[bx+W*.55,by-7],[bx+W*1.05,by-6,.7],[bx+W*.92,by+H*.45],[bx+W*.45,by+H*.93],[bx-W*.25,by+H],[bx-W*.8,by+H*.55]],true,1.6);
  const FF=map(F,hp),P=p2d(FF);x.save();x.clip(P);x.fillStyle=C.boca;x.fill(P);
  if(t==='dentes'||m.serra){x.fillStyle='#efe3dc';x.fill(P);x.fillStyle=C.tinta;x.fill(traco(map(curva([[bx-W*1.2,by+H*.36],[bx-W*.6,by+H*.42],[bx,by+H*.34],[bx+W*.6,by+H*.42],[bx+W*1.3,by+H*.3]],false,2),hp),1.1,{fechada:false}));
    for(const q of[-.55,-.1,.35,.8])x.fill(traco(map([[bx+W*q,by-12],[bx+W*q+1,by+H]],hp),.9,{fechada:false}))}
  else{const Lg=curva([[bx-W*.75,by+H*.98],[bx-W*.3,by+H*.56],[bx+W*.15,by+H*.6],[bx+W*.7,by+H*.62],[bx+W*.95,by+H*1.1],[bx,by+H*1.4]],true,2);x.fillStyle=C.lingua;x.fill(p2d(map(Lg,hp)));
    x.fillStyle=C.linguaL??'#c96f86';x.globalAlpha=.6;x.fill(p2d(map(elipse(bx+W*.1,by+H*.78,W*.26,H*.07),hp)));x.globalAlpha=1;
    const d=7+3*o,ty=t==='O'?by-4-H*.12:by-9;x.fillStyle='#f3e9e4';
    if(t!=='O'){x.fill(p2d(map([[bx-W*1.3,by-20],[bx+W*1.4,by-20],[bx+W*1.4,by-9+d*.45],[bx+W*.84,by-7.5+d*.5],[bx+W*.68,by-5+d*(cfg.presa??1.5)],[bx+W*.5,by-6.5+d*.52],[bx-W*.44,by-6.5+d*.52],[bx-W*.57,by-5+d*(cfg.presa??1.5)*.9],[bx-W*.71,by-6.5+d*.5],[bx-W*1.3,by-6+d*.35]],hp)));
      x.fillStyle=C.boca;x.globalAlpha=.25;x.fillRect(0,0,0,0);x.globalAlpha=1}}
  x.restore();x.fillStyle=C.tinta;x.fill(traco(FF,2.7,{var_:0}))}
const queixo=m=>m&&m.tipo!=='fechada'?lerp(0,{O:17,E:15,A:27,dentes:6}[m.tipo]??20,m.o??0):0;
// pata: formas para unir ao braco. g = direcao do antebraco
function pata(tipo,p,g,r,mao=1){const o=[],d=(a,l)=>V.add(p,V.mul([Math.cos(g+a),Math.sin(g+a)],l));
  const dedo=(a,l,q,b=r*.35)=>{const f=tubo([d(a,b),d(a,(b+l)*.55),d(a,l)],[q*1.08,q*1.05,q*.95],{});o.push(f)};
  if(tipo==='aberta'){o.push(elipse(...d(0,r*.35),r*1.0,r*.95,g));dedo(-.72*mao,r*1.75,r*.36);dedo(-.18*mao,r*2.0,r*.38);dedo(.36*mao,r*1.85,r*.36);dedo(1.25*mao,r*1.35,r*.36,r*.2)}
  else if(tipo==='aponta'){o.push(elipse(...d(0,r*.45),r*1.02,r*.98,g));dedo(-.1*mao,r*2.35,r*.37);dedo(1.1*mao,r*1.28,r*.36,r*.2)}
  else if(tipo==='punho'){o.push(elipse(...d(0,r*.42),r*1.12,r*1.05,g))}
  else o.push(elipse(...d(0,r*.25),r*1.08,r*1.02,g));
  return o}
function patalinhas(tipo,p,g,r,mao=1){const d=(a,l)=>V.add(p,V.mul([Math.cos(g+a),Math.sin(g+a)],l));
  if(tipo==='punho')return[[d(-.55*mao,r*1.35),d(-.45*mao,r*.75)],[d(-.02*mao,r*1.46),d(-.02*mao,r*.8)],[d(.5*mao,r*1.38),d(.45*mao,r*.8)]].map(l=>corda(l,1,.1));
  if(tipo==='solta')return[[d(-.4*mao,r*1.24),d(-.32*mao,r*.72)],[d(.32*mao,r*1.24),d(.26*mao,r*.74)]].map(l=>corda(l,1,.1));
  return[]}
const CORTES={lm:[[6,7,'#b0566a'],[5,8,'#b0566a'],[4,9,'#7e3346'],[8,9,'#7e3346'],[7,10,'#b0566a'],[6,11,'#7e3346']],chaz:[[1,8,'#c98f62'],[2,8,'#e9b98c'],[3,8,'#c98f62'],[0,9,'#c98f62'],[1,9,'#fbeed8'],[2,9,'#fbeed8'],[3,9,'#e9b98c'],[4,9,'#c98f62'],[1,10,'#c98f62'],[2,10,'#e9b98c'],[3,10,'#c98f62']]};
function tresPath(cx,cy,w,h){return[corda([[cx-w*.46,cy-h*.38],[cx-w*.05,cy-h*.5],[cx+w*.42,cy-h*.36],[cx+w*.3,cy-h*.1],[cx-w*.08,cy-h*.02]],.7,.55),corda([[cx-w*.08,cy-h*.02],[cx+w*.36,cy+h*.04],[cx+w*.46,cy+h*.28],[cx+w*.08,cy+h*.5],[cx-w*.46,cy+h*.36]],.55,.45)]}
const POSE0={sx:1,sy:1,curva:0,corpo:[0,0],peito:0,cab:{x:0,y:0,r:0,yaw:0,pit:0,sx:1,sy:1},
  bN:{m:[50,-107],b:7,t:'solta',g:null},bL:{m:[-74,-112],b:-5,t:'solta',g:null},pN:{x:36,y:0,j:4,r:0},pL:{x:-46,y:0,j:-3,r:0},
  olho:{abre:.86,ang:0,baixo:0,ix:0,iy:0,isc:1},boca:{tipo:'fechada',o:0,w:1,canto:0},orN:0,orL:0,rabo:0,tufo:0};
function bicho(Q,cfg,p,x_={}){
  if(Q.px){Q.extras=extrasDe(cfg.cor);p=quantiza(p);x_={...x_};for(const k of['orN','orL','rabo','rabo2'])x_[k]=passoG(x_[k]||0,4,2.5)}
  const C=cfg.cor,H=cfg.h,w=(cfg.w??4.5),ti=C.tinta,rim=C.rim;
  // deformacao global: pes fixos no chao
  const ES=cfg.esc??1,FX=cfg.espelha?-1:1,M=q=>{const r=[q[0]*ES*FX+(p.wx||0),q[1]*ES+(p.wy||0)];if(q[2]!=null)r[2]=q[2];if(q[3]!=null)r[3]=q[3];return r};
  const G=q=>{const alt=clamp(-q[1]/60),t=clamp(-q[1]/H,0,1.6);return M([(q[0]*(1+(p.sx-1)*smooth(0,1,alt)))+p.curva*t*t,q[1]<0?q[1]*p.sy:q[1]])};
  const corpo=q=>[q[0]+p.corpo[0]*smooth(-20,-95,q[1]),q[1]+p.corpo[1]*smooth(-30,-95,q[1])];
  const B=q=>G(corpo(q));                                                    // espaco do corpo -> mundo
  const ombN=B(V.add(cfg.ombroN,[p.peito*8,0])),ombL=B(V.add(cfg.ombroL,[p.peito*8,0]));
  // --- cabeca: espaco local -> mundo
  const nk=[0,-H+94],hd=p.cab,qx=queixo(p.boca),rot=rad(hd.r);
  const hp=q=>{let y=q[1],x=q[0];if(y>62)y+=qx*smooth(62,92,y)*(1-.75*smooth(20,110,Math.abs(x+50)));                                 // queixo desce com a boca
    let v=[x*hd.sx,(y-94)*hd.sy];v=V.rot(v,rot);return G(V.add(V.add(corpo(nk),v),[hd.x,hd.y]))};
  const ff=(dx,dy)=>q=>hp([q[0]-hd.yaw*dx,q[1]-hd.pit*dy]);                                                                              // rosto desliza sobre o cranio (falso 3D)
  const dobra=(piv,pts,ang,L=120)=>pts.map(q=>{const d=clamp((q[1]-piv[1])/L,0,1.2),g=rad(ang)*(.25+.75*d),v=V.rot(V.sub(q,piv),g),r=[piv[0]+v[0],piv[1]+v[1]];if(q[2]!=null)r[2]=q[2];if(q[3]!=null)r[3]=q[3];return r});
  const rx=2.4,ry=2;
  // 1 rabo
  if(cfg.rabo){const a=rad(p.rabo+(x_.rabo??0)),b0=(cfg.raboP??[[50,-92]])[0],sg=cfg.raboP??[[50,-88],[84,-78],[118,-88],[139,-118],[146,-152]];
    const cn=sg.map((q,i)=>{const v=V.sub(q,b0),g=a*(i/4)*(.6+.4*i/4)+rad(x_.rabo2??0)*Math.max(0,i-2)/2;return B(V.add(b0,V.rot(v,g)))});
    const R=cfg.raboR??[15,19,22,17,2.5],chaoR=cfg.rabo==='peludo'?9:3;cn.forEach((q,i)=>{const lim=-R[i]-chaoR,k=q[1]-(lim-14);if(k>0)q[1]=lim-14+14*(1-Math.exp(-k/14))});const t=tubo(cn,R,{});const fs=[t];const lin=[];
    if(cfg.rabo==='peludo'){const c=t.centro,at=s=>{const i=Math.floor(s*(c.length-2));const T=V.norm(V.sub(c[i+1],c[i]));return[c[i],T,[-T[1],T[0]]]};
      for(const[s,l,q]of[[.42,21,1],[.6,19,1],[.55,20,-1]]){const[c0,T,N]=at(s);const b=V.add(c0,V.mul(N,q*(l-9)));fs.push(curva([V.add(b,V.mul(T,-12)),[...V.add(V.add(c0,V.mul(N,q*(l+8))),V.mul(T,13)),1],V.add(b,V.mul(T,10))],true,2))}}
    Q.grupo(fs,{cor:C.pelo,sombra:C.sombra,tinta:ti,w,sx:-2,sy:-9,rim,rimA:.5,rx,ry})}
  // 2 braco de tras
  const braco=(o,s,lado)=>{const m=B(o.m),v=V.sub(m,s),n=V.norm([-v[1],v[0]]),sg=(lado==='N'?1:-1)*FX,md=V.add(V.mix(s,m,.52),V.mul(n,o.b*sg*ES)),r=(cfg.braco??[18,22,19.5,16.5]).map(q=>q*ES);
    const t=tubo([s,md,m],r,{fade:.3}),g=o.g!=null?(FX<0?Math.PI-rad(o.g):rad(o.g)):t.dir,mm=(o.v??1)*sg,pr=(cfg.pata??17.5)*ES;return{f:[t,...pata(o.t,m,g,pr,mm)],l:o.t==='solta'&&cfg.semGarra?[]:patalinhas(o.t,m,g,pr,mm),m,g,s,md,t}};
  const bl=braco(p.bL,ombL,'L');
  const desBL=()=>{if(cfg.antesBL)cfg.antesBL(Q,bl,p,C,x_);Q.grupo(bl.f,{cor:C.longe,sombra:C.longeS??C.sombra,tinta:ti,w,sx:-4,sy:-5,rim,rimA:.75,rx,ry,linhas:bl.l,pinta:cfg.pintaBL&&(x=>cfg.pintaBL(x,bl,C))})};
  if(!p.bL.frente&&p.bL.t!=='nada')desBL();
  // 3 pernas
  const perna=(o,qd)=>{const y=-(o.y||0),pe=[o.x,y],R=(cfg.perna??[29,28,25]).map(k=>k*ES),an=V.add([o.x,y],V.rot([0,-(R[2]/ES+2.5)],rad((o.r||0)*.5))),q=B(o.q?V.add(qd,o.q):qd),im=q=>[(q[0]-(p.wx||0))/ES/FX,(q[1]-(p.wy||0))/ES],jo=V.add(V.mix(im(q),an,.55),[-(o.j||0),o.jy||0]);
    const t=tubo([q,M(jo),M(an)],R,{fade:.35}),rr=cfg.pe??[35,19],pv=[o.x+(o.piv??22),y],rot=a=>{const v=V.rot(V.sub(a,pv),rad(o.r||0)),r=[pv[0]+v[0],pv[1]+v[1]];if(a[2]!=null)r[2]=a[2];if(a[3]!=null)r[3]=a[3];return r};
    const f=curva([[pe[0]+rr[0]-8,y,.75],[pe[0]+rr[0]-1,y-rr[1]*.7],[pe[0]+rr[0]*.62,y-rr[1]*1.75],[pe[0]-4,y-rr[1]*1.95],[pe[0]-rr[0]*.72,y-rr[1]*1.42],[pe[0]-rr[0]*1.08,y-rr[1]*.72],[pe[0]-rr[0]*.98,y,.7]].map(q=>M(rot(q))),true,2);
    const ln=cfg.dedos?[[-.62,.2],[-.2,.12]].map(([u,c])=>corda([[pe[0]+rr[0]*u,y-1],[pe[0]+rr[0]*(u+c*.25),y-rr[1]*.45],[pe[0]+rr[0]*(u+c),y-rr[1]*.92]].map(q=>M(rot(q))),1,.1)):[];return{f:[t,f],l:ln}};
  const L=perna(p.pL,cfg.quadrilL??[-32,-70]),N=perna(p.pN,cfg.quadrilN??[24,-68]),sep=cfg.separado;
  if(sep)Q.grupo(L.f,{cor:C.longe,sombra:C.longeS??C.sombra,tinta:ti,w,sx:-6,sy:-5,rim,rimA:.7,rx,ry,linhas:L.l});
  // 4 tronco + pernas (uma peca so, como no pixel art)
  const tr=cfg.tronco??[[-40,-196,0,0],[-54,-170],[-58,-140],[-59,-108],[-61,-78,0,1],[-61,-58,0,0],[-20,-48,0,0],[20,-46,0,0],[46,-54,0,.1],[55,-80],[51,-112],[45,-145],[40,-172],[30,-196,0,0]];
  const T=map(curva(tr.map(q=>{const r=q.slice();const k=smooth(-70,-150,q[1]);r[0]+=p.peito*8*k;return r}),true,2.5),B);
  const virilha=corda([[-4,-42],[-2,-50],[6,-60],[18,-66]].map(B),.95,.05);virilha.w=w*.5;
  Q.grupo(sep?[N.f[0],N.f[1],T]:[L.f[0],L.f[1],N.f[0],N.f[1],T],{cor:C.pelo,sombra:C.sombra,tinta:ti,w,sx:-8,sy:-3,rim,rimA:.85,rx,ry,linhas:sep?N.l:[...L.l,...N.l,...(cfg.virilhaS?[]:[virilha])],
    pinta:x=>{ // perna de tras mais escura perto da virilha; sombra da cabeca no peito
      if(cfg.virilhaS)x.fillStyle=C.sombra,x.fill(p2d(map(curva(cfg.virilhaS,true,2),B)));else if(!sep){x.fillStyle=C.sombra;x.fill(p2d(map(curva([[-1,-14],[-4,-44],[3,-55],[17,-65],[1,-63],[-13,-52],[-17,-34],[-13,-12]],true,2),B)))}
      if(cfg.barriga){const b=p2d(map(curva(cfg.barriga,true,2.5),B));x.fillStyle=C.barrigaS;x.fill(b);x.save();x.clip(b);x.translate(-5*ES,-6*ES);x.fillStyle=C.barriga;x.fill(b);x.restore()}
      if(cfg.pintaT)cfg.pintaT(x,B,C,p,ES);
      const g=B([0,-190]);x.save();x.globalAlpha=.75;x.fillStyle=C.sombra;x.fill(p2d(map(curva([[-80,-215],[80,-215],[70,-176],[30,-164],[-20,-166],[-52,-176]],true,3),B)));x.restore();
      if(cfg.tres!==0&&!Q.px){x.fillStyle=C.tres;x.globalAlpha=cfg.nome==='lm'?.92:1;for(const l of tresPath((cfg.tresP??[-25,-150])[0]+p.peito*7,(cfg.tresP??[-25,-150])[1],...(cfg.tresT??[25,33])))x.fill(traco(map(l,B),cfg.tresW??3.5,{fechada:false}));x.globalAlpha=1}}});
  if(Q.px&&cfg.tres!==0){const[X,Y]=Q.cel(B(V.add(cfg.tresP??[-25,-150],[p.peito*7,0]))),c=cor32(C.tres),ok=[cor32(C.pelo),cor32(C.sombra)];(TRES[cfg.nome]??TRES.outros).forEach((l,j)=>[...l].forEach((k,i)=>{if(k==='#'&&ok.includes(Q.ve(X+i-1,Y+j-2)))Q.bota(X+i-1,Y+j-2,c)}));for(const[dx,dy,h]of CORTES[cfg.nome]??[])if(ok.includes(Q.ve(X+dx,Y+dy)))Q.bota(X+dx,Y+dy,cor32(h))}  // arranhoes leves na barriga
  if(cfg.bota)Q.grupo([N.f[1]],{cor:C.pelo,sombra:C.sombra,tinta:ti,w,sx:-7,sy:-6,rim,rimA:.85,rx,ry});
  if(x_.entre)x_.entre(Q,{B,G,bl,ombN,ombL});
  if(p.bL.frente&&p.bL.t!=='nada')desBL();
  // 5 braco da frente (se nao cobre o rosto)
  const bn=braco(p.bN,ombN,'N'),desBN=()=>{if(p.bN.t==='nada')return;Q.grupo(bn.f,{cor:C.pelo,sombra:C.sombra,tinta:ti,w,sx:-5,sy:-6,rim,rimA:.7,rx,ry,linhas:bn.l,pinta:cfg.pintaBN&&(x=>cfg.pintaBN(x,bn,C,ES,p))});if(cfg.depoisBN)cfg.depoisBN(Q,bn,p,C,ES)};
  if(!p.bN.cima||Q.px)desBN();
  // 6 cabeca
  if(p.semCab)return{B,hp,bn,bl,ombN,ombL};   // cena de morte: corpo sem cabeca
  if(Q.px&&PELE[cfg.nome]){if(p.so)Q.P.fill(0);const nn=corpo(nk),K=cabecaPx(Q,cfg,p,x_,G(V.add(nn,[hd.x,hd.y])),qx);return{B,hp,bn,bl,ombN,ombL,cab:K}}
  if(p.so){Q.x.save();Q.x.setTransform(1,0,0,1,0,0);Q.x.clearRect(0,0,Q.c.width,Q.c.height);Q.x.restore()}
  if(cfg.atras)cfg.atras(Q,{hp,C,w,x_,p,rx,ry,rim});
  const oL=map(curva(dobra(cfg.orelhaL.piv,cfg.orelhaL.pts,(cfg.orelhaL.f??1)*((p.orL??0)+(x_.orL??0))),true,2.4),ff(5,-3));
  Q.grupo([oL],{cor:C.orelhaLonge??C.longe,sombra:C.sombra,tinta:ti,w,sx:-6,sy:-6,rim,rimA:.85,rx,ry,pinta:cfg.dentroL&&(x=>cfg.dentroL(x,q=>ff(5,-3)(dobra(cfg.orelhaL.piv,[q],(cfg.orelhaL.f??1)*((p.orL??0)+(x_.orL??0)))[0]),C))});
  const cr=map(curva(cfg.cranio.map(q=>{if(cfg.tufo!==0&&q[1]<-98){const r=q.slice(),k=(-98-q[1])/45;r[0]+=(p.tufo+(x_.tufo??0))*k*k*14+(x_.tufo??0)*k*3;return r}return q}),true,2.2),hp);
  const oN=map(curva(dobra(cfg.orelhaN.piv,cfg.orelhaN.pts,(cfg.orelhaN.f??1)*((p.orN??0)+(x_.orN??0))),true,2.2),ff(-4,-3));
  const F=ff(9,9),x=Q.camada(),Ucr=p2d(cr);if(cfg.orelhaN.tras){Q.grupo([oN],{cor:C.pelo,sombra:C.sombra,tinta:ti,w,sx:-6,sy:-6,rim,rimA:.7,rx,ry,pinta:cfg.dentroN&&(x=>cfg.dentroN(x,q=>ff(-4,-3)(dobra(cfg.orelhaN.piv,[q],(cfg.orelhaN.f??1)*((p.orN??0)+(x_.orN??0)))[0]),C))})}
  x.fillStyle=C.pelo;x.fill(Ucr);
  // volume: meia-lua de sombra atras/embaixo e um claro suave no alto da testa
  Q.lua(x,Ucr,-9,-9,C.sombra,{blur:1.2});
  x.save();x.globalCompositeOperation='source-atop';{const c=hp([-40,-40]),g=x.createRadialGradient(c[0],c[1],4,c[0],c[1],95);g.addColorStop(0,C.luz);g.addColorStop(1,C.luz+'00');x.globalAlpha=.55;x.fillStyle=g;x.fill(Ucr)}x.restore();
  Q.lua(x,Ucr,rx+.4,ry+.4,rim,{a:.9,blur:.35});
  x.save();x.clip(Ucr);
  if(cfg.marcas)MARCAS[cfg.marcas](x,F,C);
  if(cfg.fucinho)cfg.fucinho(x,F,C,p,qx);
  rostoOlho(x,F,cfg,null,cfg.olhoN,'N',p.olho);rostoOlho(x,ff(13,9),cfg,null,cfg.olhoL,'L',{...p.olho,...(p.olhoL||{})});
  x.fillStyle=C.nariz;x.fill(p2d(map(cfg.narizF??curva([[-74.5,58.5],[-69,57.6],[-63.5,58.5],[-66,62.6],[-69,64.4],[-72.3,62.8]],true,1),F)));
  x.restore();
  rostoBoca(x,F,cfg,p.boca);
  x.fillStyle=ti;for(const l of cfg.linhasRosto??[])x.fill(traco(map(corda(l,.15,.15),F),2.4,{fechada:false}));
  // orelha da frente por cima do rosto
  if(!cfg.orelhaN.tras){const y=Q.camada(),UoN=p2d(oN);y.fillStyle=C.orelha;y.fill(UoN);Q.lua(y,UoN,-9,-10,C.sombra,{blur:1});Q.lua(y,UoN,rx,ry,rim,{a:.35,blur:.4});
  if(cfg.dentroN){y.save();y.globalCompositeOperation='source-atop';cfg.dentroN(y,ff(-4,-3),C);y.restore()}
  {// funde a raiz da orelha com o cranio: apaga a cor da orelha perto da raiz
    if(!cfg.orelhaN.solta){const fora=Q.camada();fora.fillStyle=C.pelo;fora.fill(UoN);x.save();x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='destination-over';x.drawImage(fora.canvas,0,0);x.restore();
      y.save();y.globalCompositeOperation='destination-out';const c=hp([cfg.orelhaN.piv[0]-2,cfg.orelhaN.piv[1]-14]),g=y.createRadialGradient(c[0],c[1],26,c[0],c[1],62);g.addColorStop(0,'#000');g.addColorStop(1,'#0000');y.fillStyle=g;y.fillRect(-900,-900,1800,1000);y.restore()}}
  x.save();x.setTransform(1,0,0,1,0,0);x.drawImage(y.canvas,0,0);x.restore();
  // traco da orelha: so aparece dentro do cranio com o peso k; por fora vai no contorno geral
  x.fillStyle=ti;x.fill(traco(oN,w*.66));}
  x.fillStyle=ti;x.globalCompositeOperation='destination-over';x.fill(traco(cr,w));if(!cfg.orelhaN.tras)x.fill(traco(oN,w));x.globalCompositeOperation='source-over';
  Q.junta(x);
  if(p.bN.cima)desBN();
  return{B,hp,F,bn,bl,ombN,ombL}}
const MARCAS={riscos(x,F,C){x.fillStyle=C.marca??'#af8f9a';for(const l of[[[-49,-45],[-54,-28],[-55,-9]],[[-36,-27],[-41,-16],[-47,-5]],[[-70,-28],[-67,-16],[-62,-5]]])x.fill(traco(map(corda(l,.1,.35),F),l===0?2:2.1,{fechada:false}))},
  galhos(x,F,C){x.fillStyle=C.tres;for(const l of[[[-12,-72],[-17,-58],[-24,-46]],[[2,-56],[-6,-50],[-14,-44]],[[-34,-58],[-31,-50],[-28,-44]]])x.fill(traco(map(corda(l,.55,.8),F),3.1,{fechada:false}));x.fill(p2d(map(elipse(-24,-43,5.4,4.6),F)))}};
