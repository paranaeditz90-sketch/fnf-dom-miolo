// Os outros infectados da padaria, desenhados do zero para este mod. So aparecem do lado do Dom Miolo, na batalha final.
//   Seu Sonho: um sonho enorme na forminha de papel. A massa abre feito tampa e o creme estica: e assim que ele canta.
//   Dona Broa: broa de milho rachada, avental e rolo de massa. A rachadura da casca e a boca.
// Mesma grade do Miolo (UM unidades por pixel). Olham para a DIREITA. Devolvem os campos que a gosma usa: I, F, Vz e Gr.
const CSC={massa:'#d98a3a',massaS:'#a2561d',massaL:'#f0b765',faixa:'#f6d79a',faixaS:'#d3a661',acucar:'#fbf4e4',creme:'#ffe07a',cremeS:'#dba23a',papel:'#a33a48',papelS:'#6d2130',papelL:'#c9606a',choco:'#4a2414',chocoL:'#75402a',meia:'#efe6d4',meiaS:'#b9ab92',sapato:'#33344d',sapatoS:'#1d1e30',ceu:'#2a0f12',tinta:'#170c08'};
const CBC={casca:'#e6b23a',cascaS:'#b0761c',cascaL:'#f8dc80',racha:'#8a4d12',farinha:'#fbf1d8',vest:'#e9dcc2',vestS:'#b7a481',aven:'#2f7d72',avenS:'#1c514b',avenL:'#9fd3c0',meia:'#7a3148',meiaS:'#4e1c2e',chinelo:'#d86a3c',chineloS:'#94401f',pau:'#b27740',pauS:'#734520',pauL:'#d9a56b',mao:'#f2cd72',maoS:'#c08f34',ceu:'#5b1626',lingua:'#c2453f',tinta:'#170c08'};
const VZ='#07060b';
function camposCasal(Q){                                                      // campo de infeccao, tracos, vazio e bordas que fervem
  const novo=()=>{const c=new OffscreenCanvas(Q.c.width,Q.c.height),x=c.getContext('2d');x.setTransform(Q.x.getTransform());return x},I=novo(),F=novo(),Vz=novo(),Gr=novo();
  const mancha=(X,q,a,b,g,al,bl)=>{X.save();X.globalAlpha=al;X.fillStyle='#fff';X.filter=`blur(${bl*Q.esc}px)`;X.fill(p2d(curva(borrao(q[0],q[1],a,b,g,rng(Math.abs(a*7+b*3|0)+5)),true,4)));X.restore()};
  return{I,F,Vz,Gr,zona:(q,a,b,g=0,al=1,bl=18)=>mancha(I,q,a,b,g,al,bl),ferve:(q,a,b,al=1)=>mancha(Gr,q,a,b,0,al,9),
    apaga:(l,Xs=[F,Vz])=>{for(const X of Xs){X.save();X.globalCompositeOperation='destination-out';X.fill(p2d(...l));X.restore()}},
    fim:(x)=>({C:Q.c,I:I.canvas,F:F.canvas,Vz:Vz.canvas,Gr:Gr.canvas,...x})}}
const dobra=(p,H)=>q=>{const t=clamp(-q[1]/H,0,1.6),r=[q[0]*(1+(p.sx-1)*smooth(0,.25,t))+p.curva*t*t+p.corpo[0]*smooth(.1,.5,t),q[1]<0?q[1]*p.sy+p.corpo[1]*smooth(.1,.5,t):q[1]];for(const k of['c','k','s'])if(q[k]!=null)r[k]=q[k];if(q[2]!=null)r[2]=q[2];if(q[3]!=null)r[3]=q[3];return r};
const gira=(pv,g,d=[0,0])=>q=>{const v=V.rot(V.sub(q,pv),g),r=[pv[0]+v[0]+d[0],pv[1]+v[1]+d[1]];for(const k of['c','k','s'])if(q[k]!=null)r[k]=q[k];if(q[2]!=null)r[2]=q[2];if(q[3]!=null)r[3]=q[3];return r};

function sonho(Q,p,x_={}){
  p=quantizaCasal(p);luva.px=true;const C=CSC,ti=C.tinta,b={tinta:ti},K=camposCasal(Q),B=dobra(p,420);Q.extras=extrasDe(C);
  const perna=(o,x0,l)=>{const y=-(o.y||0),q=B([x0,-92]),an=[o.x,y-26],t=tubo([q,V.add(V.mix(q,an,.5),[-(o.j||0),0]),an],[24,21,18],{fade:.05}),e=l==='L';
    Q.grupo([t],{...b,cor:e?C.meiaS:C.meia,sombra:C.meiaS,sx:-7,sy:0});
    Q.grupo([curva([[o.x-26,y,.9],[o.x-30,y-24],[o.x-6,y-38],[o.x+26,y-32],[o.x+58,y-22],[o.x+62,y,.9]],true,2)],{...b,cor:e?C.sapatoS:C.sapato,sombra:C.sapatoS,sx:-3,sy:-9})};
  const braco=(o,s)=>{const m=B(o.m),v=V.sub(m,s),n=V.norm([-v[1],v[0]]),t=tubo([s,V.add(V.mix(s,m,.5),V.mul(n,o.b)),m],[19,17,15],{fade:.05}),g=o.g!=null?grau(o.g):t.dir;return{t,l:luva(o.t,m,g,33,o.v??1),m,g}};
  const poeBraco=(a,l)=>{const e=l==='L';Q.grupo([a.t],{...b,cor:e?C.massaS:C.massa,sombra:C.massaS,sx:-5,sy:-6});Q.grupo(a.l.f,{...b,cor:e?C.faixaS:C.faixa,sombra:C.faixaS,sx:-6,sy:-8,linhas:a.l.ls});K.apaga([a.t,...a.l.f])};
  const bL=braco(p.bL,B([118,-300])),bN=braco(p.bN,B([-120,-292]));
  if(!p.bL.frente)poeBraco(bL,'L');perna(p.pL,52,'L');perna(p.pN,-44,'N');
  const dob=gira(B([-150,-262]),grau(-p.fenda*31-p.cab.r*.35),[p.cab.x*.4,p.cab.y*.4]),cima=q=>dob(B(q)),baixo=q=>B(q);
  // massa de baixo (pao cortado) e recheio
  const BX=map(curva([[-186,-262,.3],[-188,-226],[-160,-168],[-90,-132],[10,-124],[104,-136],[168,-176],[192,-226],[190,-258,.3],[90,-250],[-60,-252]],true,3),baixo);
  const CM_=map(curva([[-186,-262,.3],[-190,-300],[-168,-352],[-116,-394],[-40,-416],[44,-414],[118,-390],[170,-346],[194,-296],[192,-256,.3],[90,-262],[-60,-264]],true,3),cima);
  const abre=p.fenda>.08,le=map(curva([[-150,-262],[-60,-256],[70,-254],[190,-257]],false,4),baixo),lc=map(curva([[-150,-262],[-60,-266],[70,-264],[192,-258]],false,4),cima);
  if(abre){const boca=[...le,...lc.slice().reverse()];Q.grupo([boca],{...b,cor:C.ceu,semContorno:true});K.Vz.fillStyle='#fff';K.Vz.fill(p2d(boca))}
  Q.grupo([BX],{...b,cor:C.massa,sombra:C.massaS,sx:-14,sy:-12,pinta:x=>{x.fillStyle=C.faixa;x.fill(p2d(map(curva([[-200,-280],[-60,-262],[80,-262],[210,-280],[200,-222],[90,-206],[-50,-206],[-198,-224]],true,3),baixo)));x.fillStyle=C.faixaS;x.fill(p2d(map([[-200,-226],[210,-222],[210,-210],[-200,-214]],baixo)))}});
  // forminha de papel plissada
  const f0=[[-138,-196],[138,-190],[104,-66],[-100,-66]],pap=map(curva([[-150,-204,.8],[-112,-196],[-75,-204],[-37,-194],[0,-203],[37,-193],[75,-202],[112,-192],[152,-198,.8],[106,-64,.8],[0,-54],[-102,-64,.8]],true,3),B);
  Q.grupo([pap],{...b,cor:C.papel,sombra:C.papelS,sx:-16,sy:-4,pinta:x=>{for(let i=0;i<9;i++){const u=(i+.5)/9,q=k=>V.mix(V.mix(f0[0],f0[1],k),V.mix(f0[3],f0[2],k),0),r=k=>V.mix(f0[3],f0[2],k);x.fillStyle=i%2?C.papelS:C.papelL;x.fill(p2d([q(u-.028),q(u+.028),r(u+.026),r(u-.026)].map(B)))}}});K.apaga([pap]);
  // creme: linha que vaza e fios que esticam
  const gota=(X,L,r)=>{const a=B([X,-258]);return tubo([a,V.add(a,[1,L*.5]),V.add(a,[0,L])],[r,r*.72,r],{fade:.01})};
  const linhaC=map(curva([[-150,-268],[-60,-276-10*p.fenda],[70,-276-12*p.fenda],[188,-268],[192,-246],[70,-238],[-60,-240],[-150,-252]],true,3),baixo);K.apaga([linhaC],[K.Vz]);
  Q.grupo([map(curva([[-150,-268],[-60,-272-10*p.fenda],[70,-272-12*p.fenda],[188,-268],[192,-246],[70,-238],[-60,-240],[-150,-252]],true,3),baixo),gota(-96,44,13),gota(-22,26,11),gota(64,62,14),gota(140,34,12)],{...b,cor:C.creme,sombra:C.cremeS,sx:-3,sy:-7,semContorno:!abre});
  if(p.fenda>.18)for(const[u,g]of[[.3,8],[.56,6],[.8,9]]){const a=le[Math.floor(le.length*u)],z=lc[Math.floor(lc.length*(u+.03))];const fio=tubo([a,V.add(V.mix(a,z,.5),[4,0]),z],[g+6,g*.55,g+5],{abre:false});Q.grupo([fio],{...b,cor:C.creme,sombra:C.cremeS,sx:-3,sy:0});K.apaga([map(fio,q=>q)],[K.Vz])}
  // tampa com o rosto
  Q.grupo([CM_],{...b,cor:C.massa,sombra:C.massaS,sx:-13,sy:-10,pinta:x=>{const E=(X,Y,a,b_,c,g=0)=>{x.fillStyle=c;x.fill(p2d(map(curva(borrao(X,Y,a,b_,g,rng(Math.abs(X*3+Y|0)+7)),true,3),cima)))};
    x.fillStyle=C.faixa;x.fill(p2d(map(curva([[-200,-240],[-198,-296],[-60,-290],[80,-288],[204,-292],[206,-240]],true,3),cima)));E(-70,-376,60,16,C.massaL,-.25);
    const r=rng(41);for(let i=0;i<40;i++){const a=r()*Math.PI*2,k=Math.sqrt(r()),X=-6+Math.cos(a)*138*k,Y=-388+Math.sin(a)*26*k;x.fillStyle=C.acucar;x.fill(p2d(map(elipse(X,Y,7,5),cima)))}E(6,-404,112,15,C.acucar);E(-104,-384,40,10,C.acucar,-.4);E(120,-386,30,9,C.acucar,.4)}});
  for(const X of[K.F,K.Vz])0;K.apaga([CM_],[K.Vz]);
  const rosto=(cor,X)=>{const ponto=(l)=>{X.fillStyle=cor;X.fill(p2d(map(l,cima)))};ponto(elipse(52,-334,15,24));ponto(elipse(128,-334,13,23));X.fill(traco(map(corda([[16,-378],[48,-372],[78,-352]],.9,.9),cima),6.5,{fechada:false}));X.fill(traco(map(corda([[104,-352],[132,-372],[158,-374]],.9,.9),cima),6.5,{fechada:false}))};
  {const x=Q.camada();rosto('#170c08',x);x.fillStyle=C.acucar;for(const X of[48,124])x.fill(p2d(map(elipse(X,-344,6,7),cima)));Q.junta(x)}rosto('#fff',K.F);
  // bigodao de chocolate
  const big=s=>map(curva([[88,-296],[88+s*26,-310],[88+s*66,-300],[88+s*92,-318,.6],[88+s*96,-290],[88+s*66,-268],[88+s*28,-268],[88,-280]],true,3),cima);
  Q.grupo([big(-1),big(1)],{...b,cor:C.choco,sombra:'#2c140a',sx:-4,sy:-6,pinta:x=>{x.fillStyle=C.chocoL;for(const s of[-1,1])x.fill(p2d(map(elipse(88+s*44,-298,16,5,s*.1),cima)))}});K.apaga([big(-1),big(1)],[K.F]);
  if(p.bL.frente)poeBraco(bL,'L');poeBraco(bN,'N');
  // gosma: costas e nuca, um ombro, metade da forminha
  const cB=bN.t.centro;K.zona(cima([-172,-324]),50,66,0,1,11);K.zona(cima([-112,-398]),44,28,0,1,9);K.zona(baixo([-176,-214]),42,54,0,1,11);K.zona(cima([52,-338]),23,31,0,1,5);K.zona(B([-104,-122]),40,58,0,1,11);K.zona(B([156,-172]),24,24,0,.95,8);
  K.I.save();K.I.strokeStyle='#fff';K.I.lineCap='round';K.I.lineWidth=50;K.I.filter=`blur(${9*Q.esc}px)`;K.I.beginPath();cB.slice(0,Math.floor(cB.length*.7)).forEach((q,i)=>i?K.I.lineTo(q[0],q[1]):K.I.moveTo(q[0],q[1]));K.I.stroke();K.I.restore();
  K.ferve(cima([-104,-408]),64,34);K.ferve(cima([-190,-330]),30,50);K.ferve(baixo([-184,-200]),34,40);K.ferve(B([-104,-80]),46,34);K.ferve(cB[Math.floor(cB.length*.45)],38,34);K.ferve(B([160,-150]),26,30,.8);
  return K.fim({})}

function broa(Q,p,x_={}){
  p=quantizaCasal(p);luva.px=true;const C=CBC,ti=C.tinta,b={tinta:ti},K=camposCasal(Q),B=dobra(p,560);Q.extras=extrasDe(C);
  const perna=(o,x0,l)=>{const y=-(o.y||0),q=B([x0,-150]),an=[o.x,y-20],e=l==='L',t=tubo([q,V.add(V.mix(q,an,.5),[-(o.j||0),0]),an],[17,15,11],{fade:.05});
    Q.grupo([t],{...b,cor:e?C.meiaS:C.meia,sombra:C.meiaS,sx:-6,sy:0});
    Q.grupo([curva([[o.x-22,y,.9],[o.x-24,y-12],[o.x+2,y-20],[o.x+48,y-14],[o.x+52,y,.9]],true,2)],{...b,cor:e?C.chineloS:C.chinelo,sombra:C.chineloS,sx:-3,sy:-6})};
  const braco=(o,s)=>{const m=B(o.m),v=V.sub(m,s),n=V.norm([-v[1],v[0]]),t=tubo([s,V.add(V.mix(s,m,.5),V.mul(n,o.b)),m],[19,14,12],{fade:.05}),g=o.g!=null?grau(o.g):t.dir;return{t,l:luva(o.t,m,g,29,o.v??1),m,g}};
  const rolo=a=>{const d=V.rot([1,0],a.g-1.45*(p.bN.rolo??1)),n=[-d[1],d[0]],P=(u,v)=>V.add(a.m,V.add(V.mul(d,u),V.mul(n,v))),bar=(u0,u1,r)=>curva([P(u0,-r),P(u1,-r),P(u1,r),P(u0,r)].map(q=>[...q,.7]),true,2);
    Q.grupo([bar(-34,20,8),bar(146,172,8)],{...b,cor:C.pauS,sombra:'#4c2c12',sx:-3,sy:-4});Q.grupo([bar(24,146,21)],{...b,cor:C.pau,sombra:C.pauS,sx:-7,sy:-7,pinta:x=>{x.fillStyle=C.pauL;x.fill(p2d(bar(36,130,5).map(q=>V.add(q,[-5,-6]))))}});K.apaga([bar(24,146,21)])};
  const poeBraco=(a,l)=>{const e=l==='L';Q.grupo([a.t],{...b,cor:e?C.vestS:C.vest,sombra:C.vestS,sx:-5,sy:-5});if(l==='N')rolo(a);Q.grupo(a.l.f,{...b,cor:e?C.maoS:C.mao,sombra:C.maoS,sx:-5,sy:-7,linhas:a.l.ls});K.apaga([a.t,...a.l.f])};
  const bL=braco(p.bL,B([46,-392])),bN=braco(p.bN,B([-48,-390]));
  if(!p.bL.frente)poeBraco(bL,'L');perna(p.pL,34,'L');perna(p.pN,-26,'N');
  // vestido e avental
  Q.grupo([map(curva([[-44,-428],[-66,-396],[-60,-336],[-78,-270],[-108,-190],[-118,-128,.8],[-60,-118],[0,-126],[62,-117],[122,-128,.8],[110,-192],[82,-270],[62,-336],[66,-396],[44,-428]],true,3),B)],{...b,cor:C.vest,sombra:C.vestS,sx:-13,sy:-5});
  const ave=map(curva([[-34,-410,.8],[40,-408,.8],[50,-340],[74,-300,.6],[98,-204],[92,-150,.7],[28,-140],[-40,-150,.7],[-54,-206],[-48,-300,.6],[-40,-340]],true,3),B);
  Q.grupo([ave],{...b,cor:C.aven,sombra:C.avenS,sx:-10,sy:-7,linhas:[map(corda([[-52,-306],[10,-298],[76,-304]],1,1),B)]});
  for(const[X,Y]of[[-18,-380],[18,-364],[-14,-338],[34,-332],[-26,-272],[14,-280],[54,-266],[-6,-236],[36,-228],[74,-226],[-34,-198],[14,-190],[58,-184]]){const[i,j]=Q.cel(B([X,Y]));Q.bota(i,j,cor32(C.avenL))}
  // cabeca: domo rachado; o queixo desce pela rachadura
  const nk=B([4,-424]),rot=grau(p.cab.r),pv=[0,-6],H=q=>{const v=V.rot(q,rot),r=[nk[0]+p.cab.x+v[0],nk[1]+p.cab.y+v[1]];for(const k of['c','k','s'])if(q[k]!=null)r[k]=q[k];if(q[2]!=null)r[2]=q[2];if(q[3]!=null)r[3]=q[3];return r};
  const q0=p.fenda,cx=q=>H(gira([-70,-46],grau(-q0*17))(q)),qx=q=>H(gira([-70,-40],grau(q0*15))(q)),Z=[[-92,-44],[-62,-54],[-34,-42],[-4,-56],[26,-44],[56,-56],[84,-44],[108,-50]];
  Q.grupo([tubo([B([0,-418]),nk,H([4,-14])],[22,20,24],{fade:.02})],{...b,cor:C.cascaS,sombra:C.racha,sx:-6,sy:-4});
  if(q0>.06){const boca=[...Z.map(cx),...Z.map(qx).reverse()];Q.grupo([boca],{...b,cor:C.ceu,semContorno:true,pinta:x=>{x.fillStyle=C.lingua;x.fill(p2d(map(elipse(34,-26,44,20,-.1),qx)))}});K.Vz.fillStyle='#fff';K.Vz.fill(p2d(boca))}
  const queixo=[...map(Z,qx),...map(curva([[108,-50],[104,-18],[70,2],[4,8],[-62,2],[-94,-16],[-92,-44]],false,3),qx)],topo=[...map(Z,cx).reverse(),...map(curva([[-92,-44],[-104,-84],[-90,-132],[-44,-164],[14,-170],[72,-152],[108,-110],[112,-70],[108,-50]],false,3),cx)];
  const quebra=(x,f,l)=>{x.fillStyle=C.racha;for(const c of l)x.fill(traco(map(corda(c,.7,.4),f),5,{fechada:false}))};
  Q.grupo([queixo],{...b,cor:C.casca,sombra:C.cascaS,sx:-9,sy:-9,pinta:x=>quebra(x,qx,[[[-40,-34],[-30,-14],[-44,2]],[[46,-34],[40,-16],[54,0]]])});
  // coque: uma broinha
  const cq=q=>cx(gira([-46,-150],grau(p.cab.r*.6))(q)),CQ=map(curva([[-88,-150],[-92,-186],[-66,-212],[-30,-210],[-10,-184],[-14,-152]],true,3),cq);
  Q.grupo([CQ],{...b,cor:C.casca,sombra:C.cascaS,sx:-7,sy:-8,pinta:x=>quebra(x,cq,[[[-70,-204],[-54,-182],[-62,-158]],[[-54,-182],[-28,-176]]])});
  Q.grupo([topo],{...b,cor:C.casca,sombra:C.cascaS,sx:-11,sy:-10,pinta:x=>{x.fillStyle=C.cascaL;x.fill(p2d(map(elipse(-20,-138,40,15,-.25),cx)));quebra(x,cx,[[[-30,-168],[-22,-142],[-44,-116],[-34,-92]],[[-22,-142],[8,-128]],[[60,-160],[52,-140],[72,-124]],[[-92,-100],[-66,-94],[-56,-72]]]);
    x.fillStyle=C.farinha;x.fill(p2d(map(elipse(-10,-164,46,8,.05),cx)));for(const[a,c]of[[30,-150],[-60,-140],[52,-148],[-76,-122]])x.fill(p2d(map(elipse(a,c,5,4),cx)))}});
  K.apaga([topo,queixo,CQ],[K.Vz]);K.apaga([topo,queixo],[K.F]);
  const rosto=(cor,X)=>{X.fillStyle=cor;for(const[a,s]of[[18,1],[80,-1]]){X.fill(p2d(map(curva([[a-15*s,-116],[a+16*s,-102],[a+13*s,-78],[a-3*s,-72],[a-16*s,-84]],true,2),cx)))}X.fill(traco(map(corda([[-8,-134],[18,-124],[38,-110]],.9,.9),cx),6.5,{fechada:false}));X.fill(traco(map(corda([[60,-110],[80,-124],[102,-130]],.9,.9),cx),6.5,{fechada:false}))};
  {const x=Q.camada();rosto('#170c08',x);x.fillStyle=C.farinha;for(const a of[17,79])x.fill(p2d(map(elipse(a,-94,6,6),cx)));Q.junta(x)}rosto('#fff',K.F);
  if(p.bL.frente)poeBraco(bL,'L');poeBraco(bN,'N');
  const cB=bN.t.centro;K.zona(cx([-92,-112]),30,54,0,1,9);K.zona(cq([-66,-192]),32,26,0,1,8);K.zona(cx([20,-98]),18,24,0,1,5);K.zona(B([-72,-372]),26,58,0,1,10);K.zona(B([-94,-166]),38,54,0,1,11);K.zona(B([98,-146]),20,26,0,.95,8);
  K.I.save();K.I.strokeStyle='#fff';K.I.lineCap='round';K.I.lineWidth=44;K.I.filter=`blur(${8*Q.esc}px)`;K.I.beginPath();cB.slice(0,Math.floor(cB.length*.66)).forEach((q,i)=>i?K.I.lineTo(q[0],q[1]):K.I.moveTo(q[0],q[1]));K.I.stroke();K.I.restore();
  K.ferve(cq([-66,-206]),42,30);K.ferve(cx([-104,-110]),26,46);K.ferve(B([-70,-410]),32,36);K.ferve(B([-104,-128]),46,34);K.ferve(cB[Math.floor(cB.length*.45)],32,30);K.ferve(B([104,-126]),28,24,.8);
  return K.fim({})}
function quantizaCasal(p0){const p=sobre({...p0,fx:null},{}),u=UM,r=v=>Math.round(v/u)*u;p.sy=1-Math.round((1-p.sy)*420/u)*u/420;p.sx=Math.abs(p.sx-1)<.03?1:p.sx;p.curva=r(p.curva);p.corpo=p.corpo.map(r);p.cab.x=r(p.cab.x);p.cab.y=r(p.cab.y);p.cab.r=Math.round(p.cab.r/2)*2;for(const k of['bN','bL'])p[k].m=p[k].m.map(r);for(const k of['pN','pL']){p[k].x=r(p[k].x);p[k].y=r(p[k].y||0)}return p}

// ---- poses: contraponto do Miolo (ele e alto e mole; o Sonho quica, a Broa estala)
const SB={sx:1,sy:1,curva:4,corpo:[0,0],cab:{x:0,y:0,r:0},fenda:.04,bojo:0,bN:{m:[-196,-150],b:-26,t:'solta',g:96,v:1},bL:{m:[204,-166],b:22,t:'solta',g:78,v:-1},pN:{x:-54,y:0,j:4,r:0},pL:{x:62,y:0,j:-4,r:0}};
const CSO={cfg:'sonho',base:SB,dir:{
  LEFT:{_v:1,sx:.97,sy:1.03,curva:-52,corpo:[-24,0],cab:{x:-8,y:0,r:-4},fenda:.62,bN:{m:[-262,-300],b:-34,t:'aberta',g:-160,v:-1},bL:{m:[150,-216],b:26,t:'punho',g:40,v:-1},pL:{x:86,y:24}},
  DOWN:{_v:-1,sx:1.12,sy:.84,curva:10,corpo:[0,8],cab:{x:0,y:8,r:0},fenda:.5,bN:{m:[-214,-116],b:-40,t:'punho',g:100},bL:{m:[226,-116],b:40,t:'punho',g:80,v:-1},pN:{x:-86,j:14},pL:{x:96,j:-14}},
  UP:{_v:1,sx:.93,sy:1.1,curva:8,corpo:[0,-14],cab:{x:0,y:-6,r:2},fenda:.95,bN:{m:[-222,-440],b:-30,t:'aberta',g:-112,v:1},bL:{m:[232,-446],b:30,t:'aberta',g:-68,v:-1},pN:{x:-40,y:0},pL:{x:48,y:0}},
  RIGHT:{_v:1,sx:1.02,sy:.98,curva:64,corpo:[26,0],cab:{x:12,y:0,r:3},fenda:.74,bN:{m:[-186,-214],b:-34,t:'punho',g:140},bL:{m:[306,-292],b:18,t:'aponta',g:-4,v:-1,frente:true},pN:{x:-92,y:0,j:-10},pL:{x:88}}},
  idle:(b,l)=>{const q=sobre(SB,{});q.sy+=.012-.06*b;q.sx+=.045*b;q.curva+=8*l;q.cab.r=2*l;q.cab.y=5*b;q.fenda=.03+.07*b;q.bN.m=V.add(q.bN.m,[-6*b-4*l,8*b]);q.bL.m=V.add(q.bL.m,[6*b-4*l,8*b]);return q}};
const RB={sx:1,sy:1,curva:18,corpo:[0,0],cab:{x:4,y:0,r:4},fenda:.04,bojo:0,bN:{m:[-104,-260],b:-24,t:'punho',g:60,v:1,rolo:1},bL:{m:[84,-270],b:44,t:'punho',g:170,v:-1,frente:true},pN:{x:-32,y:0,j:4,r:0},pL:{x:44,y:0,j:-4,r:0}};
const CBR={cfg:'broa',base:RB,dir:{
  LEFT:{_v:1,sx:.98,sy:1.02,curva:-46,corpo:[-14,0],cab:{x:-14,y:2,r:-12},fenda:.6,bN:{m:[-196,-392],b:-20,t:'punho',g:-150,rolo:-.4},bL:{m:[118,-300],b:30,t:'aberta',g:20,v:-1},pL:{x:70,y:16}},
  DOWN:{_v:-1,sx:1.08,sy:.86,curva:44,corpo:[8,4],cab:{x:14,y:14,r:12},fenda:.5,bN:{m:[-40,-196],b:-46,t:'punho',g:70,rolo:.7},bL:{m:[150,-196],b:24,t:'garra',g:60,v:-1},pN:{x:-52,j:12},pL:{x:68,j:-14}},
  UP:{_v:1,sx:.95,sy:1.08,curva:-6,corpo:[0,-8],cab:{x:-6,y:-6,r:-10},fenda:1,bN:{m:[-118,-560],b:-26,t:'punho',g:-80,rolo:.25},bL:{m:[126,-520],b:26,t:'aberta',g:-64,v:-1},pN:{x:-22},pL:{x:32}},
  RIGHT:{_v:1,sx:1.01,sy:.98,curva:70,corpo:[14,0],cab:{x:16,y:4,r:8},fenda:.72,bN:{m:[-84,-300],b:-40,t:'punho',g:120,rolo:1},bL:{m:[214,-420],b:12,t:'aponta',g:-6,v:-1,frente:true},pN:{x:-70,j:-8},pL:{x:66}}},
  idle:(b,l)=>{const q=sobre(RB,{});q.sy+=.01-.035*b;q.sx+=.02*b;q.curva+=9*l;q.cab.r+=3*l+2*b;q.cab.y=6*b;q.fenda=.03+.05*b;q.bN.m=V.add(q.bN.m,[-4*l,6*b]);q.bN.g+=5*b;q.bL.m=V.add(q.bL.m,[2*l,4*b]);return q}};
const CASAL={sonho:{C:CSO,f:sonho},broa:{C:CBR,f:broa}};
