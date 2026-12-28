// Dom Miolo: mascote de padaria. Cabeca = fatia grossa de pao de forma com rosto PINTADO (nunca mexe). Quem canta e a rachadura: a cabeca abre em duas metades.
// Origem: chao, entre os pes. Olha para a DIREITA. Luz quente vem de tras/esquerda.
// Devolve camadas: Q.c (desenho limpo), I (campo de infeccao), F (tracos do rosto, em negativo, que boiam na gosma), Vz (vazio da rachadura), S (forma roubada)
const CM={miolo:'#f1dfb2',mioloS:'#cfae74',mioloL:'#fbf0cf',casca:'#b56f2a',cascaS:'#6f3f17',corte:'#a47c45',corteS:'#6a4a24',most:'#d9a019',mostS:'#8d5f0e',avental:'#e4d8b8',aventalS:'#a8976c',luva:'#efe8d4',luvaS:'#b3a581',calca:'#5b5a30',calcaS:'#36371d',sapato:'#6b3f1f',sapatoS:'#3d210f',meia:'#e4d8b8',mofo:'#6f8a3a',mofoS:'#42571f',mofoL:'#a9bb5e',tinta:'#160f09',rosa:'#d9763a',vazio:'#07060b',rim:'#ffd98c'};
const MPOSE={sx:1,sy:1,curva:26,quad:[-20,0],peito:[-2,0],cab:{x:6,y:4,r:9},fenda:.12,bojo:0,gl:1,bib:0,avental:[0,0],
  bN:{m:[-140,-214],b:34,t:'garra',g:112,v:1},bL:{m:[134,-250],b:-46,t:'solta',g:62,v:-1},pN:{x:-62,y:0,j:22,r:0},pL:{x:52,y:0,j:-22,r:0}};
const grau=a=>a*Math.PI/180;
function borrao(X,Y,a,b,g,r){const o=[],n=9;for(let i=0;i<n;i++){const t=i/n*Math.PI*2,k=.78+.44*r(),q=V.rot([Math.cos(t)*a*k,Math.sin(t)*b*k],g);o.push([X+q[0],Y+q[1]])}return o}
function luva(t,p,g,r,v=1){const d=(a,l,c=p)=>V.add(c,V.mul([Math.cos(g+a),Math.sin(g+a)],l)),f=[elipse(...d(0,r*.62),r*1.02,r*.92,g)],ls=[],ds=[];
  const dedo=(base,dir,L,q,dob=0,b=.95)=>{const a=d(base,r*b),m=V.add(a,V.mul([Math.cos(g+dir),Math.sin(g+dir)],r*L*.52)),e=V.add(m,V.mul([Math.cos(g+dir+dob),Math.sin(g+dir+dob)],r*L*.5));f.push(tubo([a,m,e],[r*q*1.02,r*q*1.12,r*q],{}));if(b>.8)ds.push([a,m,e])};
  if(t==='aberta'){dedo(-.62*v,-.75*v,1.35,.3,.25*v);dedo(-.05*v,-.12*v,1.55,.31,.12*v);dedo(.5*v,.5*v,1.35,.3,-.1*v);dedo(1.35*v,1.5*v,1.0,.31,-.45*v,.72)}
  else if(t==='garra'){dedo(-.6*v,-.72*v,1.35,.29,.95*v);dedo(-.05*v,-.1*v,1.5,.3,.9*v);dedo(.48*v,.5*v,1.3,.29,.85*v);dedo(1.4*v,1.6*v,1.05,.3,-1.0*v,.7)}
  else if(t==='aponta'){dedo(-.45*v,-.12*v,1.95,.3,.03*v);f.push(elipse(...d(.28*v,r*1.2),r*.42,r*.52,g));f.push(elipse(...d(.72*v,r*1.02),r*.36,r*.42,g));dedo(-1.35*v,-1.3*v,.95,.3,.7*v,.7)}
  else if(t==='punho'){f.push(elipse(...d(-.42*v,r*1.12),r*.42,r*.4,g),elipse(...d(.05*v,r*1.25),r*.42,r*.4,g),elipse(...d(.5*v,r*1.1),r*.4,r*.4,g))}
  else{dedo(-.5*v,-.2*v,1.15,.28,.3*v);dedo(-.05*v,.02*v,1.25,.29,.25*v);dedo(.42*v,.2*v,1.05,.28,.2*v);dedo(1.2*v,.75*v,.95,.29,-.35*v,.7)}
  for(let i=1;i<ds.length;i++){const A=ds[i-1],Z=ds[i],a=V.mix(A[0],Z[0],.5),m=V.mix(A[1],Z[1],.5),e=V.mix(A[2],Z[2],.5);if(V.len(V.sub(A[1],Z[1]))<r*.95)ls.push(corda([V.mix(a,m,-.15),V.mix(a,m,.6),V.len(V.sub(A[2],Z[2]))<r*.62?V.mix(m,e,.7):m],.2,1))}
  if(!luva.px)for(const u of[-.36,0,.36])ls.push(corda([d(u*1.1,r*.34),d(u*.8,r*.66),d(u*.75,r*.86)],.6,.1));
  const pu=V.rot([1,0],g),n=[-pu[1],pu[0]],q=(a,b)=>V.add(p,V.add(V.mul(pu,a*r),V.mul(n,b*r)));
  return{f,ls,punho:curva([q(-.42,-.72),q(-.5,0),q(-.42,.72),q(-.08,.86),q(.12,.6),q(.16,0),q(.12,-.6),q(-.08,-.86)],true,2)}}
const FATIA=curva([[-78,2],[0,5],[78,2],[99,-8],[101,-40],[95,-90],[93,-124],[108,-142],[124,-168],[122,-204],[98,-232],[56,-243],[16,-236],[-20,-234],[-58,-244],[-98,-233],[-122,-204],[-124,-168],[-108,-142],[-93,-124],[-95,-90],[-101,-40],[-99,-8]],true,3);
const DENTRO=curva([[-74,-10],[0,-8],[74,-10],[86,-18],[88,-44],[82,-92],[79,-128],[94,-148],[110,-172],[108,-198],[88,-219],[54,-229],[14,-222],[-20,-220],[-56,-230],[-88,-219],[-108,-198],[-110,-172],[-94,-148],[-79,-128],[-82,-92],[-88,-44],[-86,-18]],true,3);
const RACHA=[[16,-240],[4,-222],[27,-207],[-3,-184],[24,-166],[-10,-143],[17,-124],[-13,-101],[10,-84],[-7,-64],[2,-46]],HY=-46;
function miolo(Q,p,x_={}){
  if(typeof quantizaMiolo==='function'){p=quantizaMiolo(p);x_={...x_,cab:0,av:Math.round((x_.av||0)/8)*8,bib:Math.round((x_.bib||0)/4)*4}}
  luva.px=!!Q.px;if(Q.px)Q.extras=[...extrasDe(CM),'#24150b','#a2946c','#7a5512'];
  const C=CM,ti=C.tinta,w=5.6,H=470;
  const G=q=>{const alt=clamp(-q[1]/70,0,1),t=clamp(-q[1]/H,0,1.7);return[q[0]*(1+(p.sx-1)*smooth(0,1,alt))+p.curva*t*t,q[1]<0?q[1]*p.sy:q[1]]};
  const keep=(q,r)=>{for(const k of['c','k','s'])if(q[k]!=null)r[k]=q[k];if(q[2]!=null)r[2]=q[2];if(q[3]!=null)r[3]=q[3];return r};
  const B=q=>{const a=smooth(-150,-235,q[1]),b=smooth(-260,-430,q[1]);return keep(q,G([q[0]+p.quad[0]*a+p.peito[0]*b,q[1]+p.quad[1]*a+p.peito[1]*b]))};
  const novo=()=>{const c=new OffscreenCanvas(Q.c.width,Q.c.height),x=c.getContext('2d');x.setTransform(Q.x.getTransform());return x};
  const I=novo(),F=novo(),Vz=novo(),S=novo(),Gr=novo(),apaga=l=>{for(const X of[F,Vz]){X.save();X.globalCompositeOperation='destination-out';X.fill(p2d(...l));X.restore()}};
  const base={tinta:ti,w,rim:C.rim,rx:3.6,ry:2.8,rimA:.92};
  const nk=V.add(B([6,-452]),[p.cab.x+16,p.cab.y-16]).map(v=>typeof UM==='number'?Math.round(v/UM)*UM:v),rot=grau(p.cab.r+(x_.cab??0)),th=grau(Math.max(0,p.fenda*30+(x_.fenda??0)));
  const T=s=>q=>{const h=clamp((HY-q[1])/200,0,1.05),a=s*th*smooth(.06,.4,h);let v=V.rot([q[0],q[1]-HY],a);v[0]+=s*(p.bojo||0)*46*Math.sin(Math.PI*clamp(h,0,1))+s*th*8*smooth(0,.4,h);v[1]+=HY;return keep(q,V.add(nk,V.rot(v,rot)))};
  const TE=T(-1),TD=T(1);
  const perna=(o,qd,lado)=>{const e=lado==='L',y=-(o.y||0),q=B(qd),an=[o.x,y-34],jo=V.add(V.mix(q,an,.5),[-(o.j||0),(o.jy||0)]),t=tubo([q,jo,an],[17,15.5,13,12.5],{fade:.1}),pv=[o.x-18,y],f=a=>{const v=V.rot(V.sub(a,pv),grau(o.r||0));return keep(a,[pv[0]+v[0],pv[1]+v[1]])};
    const sap=curva([[o.x-27,y,.8],[o.x-31,y-20],[o.x-20,y-36],[o.x+6,y-38],[o.x+24,y-34],[o.x+50,y-36],[o.x+72,y-24],[o.x+75,y-8],[o.x+70,y,.8]].map(f),true,2.4),sola=curva([[o.x-31,y+1,1],[o.x-31,y-8],[o.x+10,y-7],[o.x+74,y-9],[o.x+76,y+1,1]].map(f),true,2.4);
    Q.grupo([t],{...base,cor:e?C.calcaS:C.calca,sombra:e?'#23240f':C.calcaS,sx:-5,sy:-2,rimA:e?.5:.92,pinta:x=>{const c=t.centro,n=c.length;
      for(let i=0;i<5;i++){const a=c[Math.floor(n*(.70+i*.062))],b=c[Math.min(n-1,Math.floor(n*(.70+i*.062)+n*.034))],Tn=V.norm(V.sub(b,a)),N=[-Tn[1]*26,Tn[0]*26];if(i===0){x.fillStyle=e?'#a2946c':C.meia;const z=c[n-1];x.fill(p2d([V.add(a,N),V.add(a,V.mul(N,-1)),V.add(V.add(z,V.mul(N,-1)),[0,30]),V.add(V.add(z,N),[0,30])]))}
        x.fillStyle=e?'#7a5512':C.most;x.fill(p2d([V.add(a,N),V.add(a,V.mul(N,-1)),V.add(b,V.mul(N,-1)),V.add(b,N)]))}
      Q.lua(x,p2d(t),-5,-2,ti,{a:.35})}});
    Q.grupo([sap],{...base,cor:e?C.sapatoS:C.sapato,sombra:e?'#22120a':C.sapatoS,sx:-3,sy:-9,rimA:e?.5:.9,linhas:[corda([[o.x+30,y-35],[o.x+34,y-24],[o.x+42,y-18]].map(f),1,.1),corda([[o.x-2,y-37],[o.x+4,y-28],[o.x+14,y-24]].map(f),1,.1)],
      pinta:x=>{x.fillStyle=ti;x.fill(p2d(sola));x.globalAlpha=.35;x.fillStyle=C.mioloL;x.fill(p2d(map(elipse(o.x+56,y-25,9,4,.35),f)));x.globalAlpha=1}});
    return{t,sap}};
  const braco=(o,s)=>{const m=B(o.m),v=V.sub(m,s),n=V.norm([-v[1],v[0]]),md=V.add(V.mix(s,m,.5),V.mul(n,o.b)),t=tubo([s,md,m],[21,18,15.5,14],{fade:.2}),g=o.g!=null?grau(o.g):t.dir;return{t,l:luva(o.t,m,g,36,o.v??1),m,g,s,md}};
  const desBraco=(b,lado)=>{const e=lado==='L',c=b.t.centro,n=c.length;
    Q.grupo([b.t],{...base,cor:e?C.mostS:C.most,sombra:e?'#5e3e08':C.mostS,sx:-5,sy:-6,rimA:e?.55:.95,linhas:[[.46,1],[.54,-1],[.50,1]].map(([s,k])=>{const i=Math.floor(n*s),a=c[i],Tn=V.norm(V.sub(c[i+1],a)),N=[-Tn[1]*k,Tn[0]*k];return corda([V.add(a,V.mul(N,17)),V.add(V.add(a,V.mul(N,8)),V.mul(Tn,3)),V.add(V.add(a,V.mul(N,1)),V.mul(Tn,1))],1,.1)}),
      pinta:x=>{x.fillStyle=C.mofo;x.globalAlpha=.75;const q=c[Math.floor(n*.28)];x.fill(p2d(elipse(q[0]+4,q[1]+6,9,7,.4)));x.globalAlpha=1}});
    Q.grupo(b.l.f,{...base,cor:e?'#cfc6ab':C.luva,sombra:e?'#8c805f':C.luvaS,sx:-6,sy:-8,rimA:e?.6:1,linhas:b.l.ls,pinta:x=>{const d=V.add(b.m,V.rot([26,8],b.g));x.globalAlpha=.6;x.fillStyle=C.mofo;x.fill(p2d(elipse(d[0],d[1],11,8,b.g)));x.fillStyle='#7c4a1c';const h=V.add(b.m,V.rot([34,-16],b.g));x.globalAlpha=.4;x.fill(p2d(elipse(h[0],h[1],9,6,b.g+.6)));x.globalAlpha=1}});
    Q.grupo([b.l.punho],{...base,cor:e?'#cfc6ab':C.luva,sombra:e?'#8c805f':C.luvaS,sx:-4,sy:-5,w:w*.92,rimA:.7});apaga([b.t,...b.l.f])};
  const ombN=B([-50,-418]),ombL=B([50,-414]),bL=braco(p.bL,ombL),bN=braco(p.bN,ombN);
  if(!p.bL.frente)desBraco(bL,'L');
  const L=perna(p.pL,[34,-226],'L'),N=perna(p.pN,[-30,-226],'N');
  const pesc=tubo([B([2,-425]),V.add(V.mix(B([2,-425]),nk,.5),[p.pesc??-9,0]),V.add(nk,V.rot([0,-6],rot))],[20,15,17],{fade:.02});
  Q.grupo([pesc],{...base,cor:C.casca,sombra:C.cascaS,sx:-6,sy:-4,linhas:[.35,.55,.75].map(s=>{const c=pesc.centro,a=c[Math.floor(c.length*s)];return corda([V.add(a,[-15,-2]),V.add(a,[0,3]),V.add(a,[15,-1])],.4,.2)})});
  const T0=map(curva([[-30,-446],[-56,-430],[-70,-396],[-80,-340],[-90,-286],[-88,-236],[-70,-210],[-10,-202],[60,-208],[86,-234],[90,-286],[80,-340],[70,-396],[56,-430],[28,-446]],true,3),B);
  Q.grupo([T0],{...base,cor:C.most,sombra:C.mostS,sx:-12,sy:-5,pinta:x=>{x.fillStyle=C.mostS;x.globalAlpha=.55;for(let i=-7;i<8;i++)x.fill(p2d([[i*15-3,-460],[i*15+2,-460],[i*17+2,-190],[i*17-3,-190]].map(B)));x.globalAlpha=1}});
  const av=[p.avental[0]+(x_.av??0),p.avental[1]],K=q=>{const h=smooth(-300,-150,q[1]);return keep(q,B([q[0]+av[0]*h*h,q[1]+av[1]*h]))};
  Q.grupo([tubo([[-30,-392],[-38,-425],[-22,-450]].map(B),[6,6,6],{}),tubo([[42,-392],[44,-425],[26,-450]].map(B),[6,6,6],{})],{...base,cor:C.avental,sombra:C.aventalS,w:w*.8,sx:-3,sy:-2,rimA:.5});
  const AV=curva([[-40,-396,.6],[4,-390],[50,-394,.6],[54,-350],[68,-308],[86,-280],[90,-232],[86,-180],[80,-146,.6],[60,-138],[38,-147],[14,-137],[-10,-148],[-34,-139],[-58,-149],[-78,-141,.6],[-86,-184],[-88,-236],[-80,-282],[-58,-308],[-46,-350]].map(K),true,3);
  Q.grupo([AV],{...base,cor:C.avental,sombra:C.aventalS,sx:-10,sy:-8,linhas:[[[-84,-282],[-40,-272],[20,-272],[84,-280]],[[-40,-250],[-44,-205],[-38,-160]],[[22,-262],[30,-215],[26,-165]],[[60,-262],[62,-215],[58,-175]]].map((l,i)=>corda(l.map(K),i?.3:1,i?.05:1)),pinta:x=>{
      const m=(X,Y,a,b,g,c,al)=>{x.globalAlpha=al;x.fillStyle=c;x.fill(p2d(map(curva(borrao(X,Y,a,b,g,rng(Math.abs(X*7|0)+11)),true,2),K)))};
      m(-52,-196,26,20,.3,'#8a5a26',.45);m(48,-214,20,15,-.4,'#8a5a26',.35);m(30,-172,30,20,.2,C.mofo,.8);m(34,-168,18,12,.2,C.mofoS,.8);m(-22,-330,13,9,.5,C.mofo,.75);
      for(const[a,b,r]of[[14,-184,2.4],[48,-184,2],[40,-158,2.6],[22,-162,1.8],[54,-168,2],[-28,-334,1.8],[-18,-326,2.2]]){x.globalAlpha=.9;x.fillStyle=C.mofoL;x.fill(p2d(map(elipse(a,b,r,r),K)))}
      if(!Q.px){x.globalAlpha=.9;x.fillStyle=C.most;x.fill(p2d(map(FATIA.map(q=>[8+q[0]*.2,-322+q[1]*.2]),K)));x.fillStyle=C.avental;x.fill(p2d(map(DENTRO.map(q=>[8+q[0]*.185,-323+q[1]*.185]),K)));x.fillStyle=C.mostS;for(const e of[-8,8])x.fill(p2d(map(elipse(8+e,-350,2.6,4),K)));x.fill(traco(map(corda([[-4,-337],[8,-330],[20,-337]],.4,.4),K),1.7,{fechada:false}));}
      x.globalAlpha=.4;x.fillStyle=C.aventalS;x.fill(p2d([[-90,-410],[90,-410],[70,-372],[0,-360],[-60,-368]].map(B)));x.globalAlpha=1}});
  if(Q.px){const[X,Y]=Q.cel(K([8,-338])),c=cor32(C.most),d=cor32(C.mostS);['.###.','#####','#####','.###.','.###.'].forEach((l,j)=>[...l].forEach((k,i)=>k==='#'&&Q.bota(X+i-2,Y+j-2,(j===1&&(i===1||i===3))?d:c)))}
  Q.grupo([curva([[-44,-258,.7],[-8,-255],[22,-258,.7],[20,-226],[10,-212],[-32,-212],[-42,-226]].map(K),true,2.5)],{...base,cor:C.avental,sombra:C.aventalS,w:w*.62,sx:-5,sy:-5,rimA:.35,linhas:[corda([[-43,-250],[-8,-247],[21,-250]].map(K),.7,.7)]});
  const gv=B([4,-440]),gf=q=>V.add(gv,V.rot(q,rot*.5));
  Q.grupo([curva([[0,-4],[-16,-16],[-38,-20],[-42,0],[-38,19],[-16,12],[0,5]].map(gf),true,2),curva([[0,-4],[16,-16],[38,-20],[42,0],[38,19],[16,12],[0,5]].map(gf),true,2)],{...base,cor:'#7e2f1c',sombra:'#4b170d',sx:-4,sy:-6,w:w*.85,linhas:[corda([[-10,0],[-22,-3],[-32,-9]].map(gf),1,.1),corda([[10,0],[22,-3],[32,-9]].map(gf),1,.1)]});
  Q.grupo([elipse(gv[0],gv[1],9,10)],{...base,cor:'#7e2f1c',sombra:'#4b170d',sx:-3,sy:-4,w:w*.8});
  if(p.bL.frente==='corpo')desBraco(bL,'L');
  if(!p.bN.cima)desBraco(bN,'N');
  // cabeca: corta a fatia pela rachadura
  const limpa=()=>{if(Q.px)Q.P.fill(0);Q.x.save();Q.x.setTransform(1,0,0,1,0,0);Q.x.clearRect(0,0,Q.c.width,Q.c.height);Q.x.restore()};if(p.so)limpa();
  const it=FATIA.length;let i0=0,md=1e9;FATIA.forEach((q,i)=>{const d=Math.hypot(q[0]-RACHA[0][0],q[1]-RACHA[0][1]);if(d<md){md=d;i0=i}});
  const rc=[];for(let i=0;i<RACHA.length-1;i++){const a=RACHA[i],b=RACHA[i+1];for(let j=0;j<8;j++){const q=V.mix(a,b,j/8);q.c=j===0&&i>0;q.k=lerp(1,.55,(i+j/8)/10);rc.push(q)}}{const q=RACHA.at(-1).slice();q.k=.5;rc.push(q)}
  const cont=[];for(let k=1;k<it;k++){const q=FATIA[(i0+k)%it],r=[q[0],q[1]];r.k=1;cont.push(r)}
  const metade=s=>{const l=(cont[0][0]*s>RACHA[0][0]*s)?cont:cont.slice().reverse(),o=[];for(const q of l){if(q[0]*s<0&&q[1]>HY)break;o.push(q)}
    const f=o.at(-1);for(const q of[[f[0],HY],[-s*20,HY]]){q.k=0;o.push(q)}for(const q of rc.slice().reverse())o.push(q);return o};
  const PE=metade(-1),PD=metade(1),PEl=[...cont.filter(q=>q[0]<-2),...[[-2,-2],[-8,-60],[-6,-226]].map(q=>{q.k=.6;return q})],FE=map(PE,TE),FD=map(PD,TD);
  const lomb=(P,f)=>[1,.84,.68,.52,.36,.2,.06].map(k=>map(P,q=>f([q[0]-46*k,q[1]-9*k])));
  const rosto=(f,claro)=>x=>{
      if(!claro){x.fillStyle=C.rosa;x.globalAlpha=.62;for(const s of[-1,1])x.fill(p2d(map(elipse(s*62+4,-88,17,14),f)));x.globalAlpha=.5;x.fillStyle=C.miolo;for(const[a,b]of[[-70,-93],[60,-82],[70,-95],[-56,-83]])x.fill(p2d(map(elipse(a,b,3.4,2),f)));x.globalAlpha=1}
      x.fillStyle=claro||'#24150b';for(const s of[-1,1])x.fill(p2d(map(elipse(s*46+5,-136,17,29,s*.05),f)));
      if(!claro){x.fillStyle=C.mioloL;for(const s of[-1,1]){x.fill(p2d(map(elipse(s*46+1,-149,5.5,8.5,.2),f)));x.fill(p2d(map(elipse(s*46+11,-122,2.6,3.6,.2),f)))}}
      else{x.save();x.globalCompositeOperation='destination-out';for(const s of[-1,1])x.fill(p2d(map(elipse(s*46+7,-131,6.5,11,.05),f)));x.restore()}
      x.fillStyle=claro||'#24150b';for(const s of[-1,1])x.fill(traco(map(corda([[s*46+5-19,-177],[s*46+5,-186],[s*46+5+19,-177]],.3,.3),f),3.4,{fechada:false}));
      x.fill(traco(map(corda([[-70,-80],[-52,-52],[-26,-35],[4,-29],[34,-35],[60,-52],[78,-80]],.8,.8),f),claro?6:5,{fechada:false}));
      for(const s of[-1,1])x.fill(traco(map(corda([[s*74+4-9-s*2,-85],[s*74+4,-79],[s*74+12,-84]],.4,.4),f),3,{fechada:false}))};
  const pintaCab=(f,face)=>x=>{x.save();x.clip(p2d(face));x.fillStyle=C.mioloS;x.fill(p2d(map(DENTRO,f)));x.save();x.clip(p2d(map(DENTRO,f)));x.fillStyle=C.miolo;x.fill(p2d(map(DENTRO,q=>f([q[0]-9,q[1]-9]))));
      {const a=f([-30,-190]),g=x.createRadialGradient(a[0],a[1],10,a[0],a[1],120);g.addColorStop(0,C.mioloL);g.addColorStop(1,C.mioloL+'00');x.globalAlpha=.7;x.fillStyle=g;x.fillRect(a[0]-300,a[1]-300,600,600);x.globalAlpha=1}
      const r=rng(77);x.fillStyle=C.mioloS;for(let i=0;i<46;i++){const X=(r()-.5)*190,Y=-12-r()*212,s=1.4+r()*3;x.globalAlpha=.55;x.fill(p2d(map(elipse(X,Y,s*1.3,s*.8,r()*3),f)))}x.globalAlpha=1;
      const mo=(X,Y,a,b,g,sd)=>{x.fillStyle=C.mofoS;x.fill(p2d(map(curva(borrao(X,Y,a*1.12,b*1.12,g,rng(sd)),true,2),f)));x.fillStyle=C.mofo;x.fill(p2d(map(curva(borrao(X-1.5,Y-1.5,a,b,g,rng(sd)),true,2),f)));x.fillStyle=C.mofoL;const q=rng(sd+5);for(let i=0;i<9;i++)x.fill(p2d(map(elipse(X+(q()-.5)*a*1.5,Y+(q()-.5)*b*1.5,1.2+q()*2,1.2+q()*2,0),f)))};
      mo(82,-34,30,24,.2,3);mo(94,-176,19,25,.3,8);mo(-74,-22,20,13,0,12);x.restore();
      rosto(f)(x);
      x.fillStyle=C.miolo;for(const[a,b,c,d]of[[-40,-41,4,2.5],[52,-46,3,4],[56,-146,3,3],[22,-31,3,2]])x.fill(p2d(map(curva(borrao(a,b,c,d,.4,rng(a+90)),true,1.5),f)));
      x.restore()};
  Q.grupo(lomb(PEl,TE),{...base,cor:C.casca,sombra:C.cascaS,sx:14,sy:-10,rx:5,ry:3.4,rimA:1,blur:1.5,pinta:x=>{x.globalAlpha=.55;x.fillStyle=C.cascaS;for(const k of[.2,.62])x.fill(traco(map(PE.filter(q=>q[0]<-40&&q[1]<-4),q=>TE([q[0]-46*k,q[1]-9*k])),1.4,{fechada:false}));x.globalAlpha=1}});
  const cE=map(rc,TE),cD=map(rc,TD),a0=cE[0],b0=cD[0],ab=V.len(V.sub(a0,b0)),fundo=V.add(V.mix(a0,b0,.5),V.rot([0,Math.min(70,ab*.42)],rot));
  {const x=Q.camada(),topo=curva([[b0[0],b0[1]],V.add(V.mix(b0,fundo,.6),[4,0]),fundo,V.add(V.mix(a0,fundo,.6),[-4,0]),[a0[0],a0[1]]],false,3);
    for(const X of[x,Vz]){X.fillStyle=X===x?C.vazio:'#fff';X.beginPath();[...cE,...cD.slice().reverse(),...topo.slice(1,-1)].forEach((q,i)=>i?X.lineTo(q[0],q[1]):X.moveTo(q[0],q[1]));X.closePath();X.fill()}
    Q.junta(x)}
  Q.grupo(lomb(PD,TD).slice(2),{...base,cor:C.corte,sombra:C.corteS,sx:12,sy:-6,rimA:0});
  if(th>.12){const y=Q.camada();for(const[i,j,s]of[[30,34,18],[54,58,8]]){const a=cE[i],b=cD[j],m=V.add(V.mix(a,b,.5),[0,s*(1+th)]),t=tubo([a,m,b],[5,2,5],{});y.fillStyle=ti;y.fill(traco(t,2,{var_:0}));y.fillStyle=C.mioloS;y.fill(p2d(t))}Q.junta(y)}
  Q.grupo([FE],{...base,cor:C.casca,sombra:C.cascaS,sx:-5,sy:-5,rimA:.8,pinta:pintaCab(TE,FE)});
  Q.grupo([FD],{...base,cor:C.casca,sombra:C.cascaS,sx:-5,sy:-5,rimA:.65,pinta:pintaCab(TD,FD)});
  if(Q.px)Q.recorte=p2d(map([[-36,HY-5],[-3,HY-5],[2,HY+1],[7,HY-5],[36,HY-5],[36,16],[-36,16]],TE));Q.x.save();Q.x.clip(p2d(map([[-36,HY-5],[-3,HY-5],[2,HY+1],[7,HY-5],[36,HY-5],[36,16],[-36,16]],TE)));{const f=map(FATIA,TE);Q.grupo([f],{...base,cor:C.casca,sombra:C.cascaS,sx:-5,sy:-5,rimA:.7,pinta:pintaCab(TE,f)})}Q.x.restore();Q.recorte=null;
  for(const l of[lomb(PD,TD).slice(2),[FE],[FD]]){Vz.save();Vz.globalCompositeOperation='destination-out';Vz.fill(p2d(...l));Vz.restore()}
  for(const[f,face,c]of[[TE,FE,cE],[TD,FD,cD]]){F.save();F.clip(p2d(face));rosto(f,'#f7ecc8')(F);F.restore();F.fillStyle='#f7ecc8';F.fill(traco(c.map(q=>{const r=[q[0],q[1]];r.k=.8;r.c=q.c;return r}),3.2,{fechada:false}))}
  {const g=grau(-10+p.bib+(x_.bib??0)),pv=[-66,-236],f=q=>keep(q,TE(V.add(pv,V.rot(V.sub(q,pv),g))));
    const tr=curva([[-128,-240],[-118,-268],[-84,-284,.4],[-44,-276],[-14,-256],[-8,-236],[-60,-226]].map(f),true,2.5),fr=curva([[-134,-226,.6],[-120,-252],[-86,-262,.3],[-46,-254],[-10,-232],[-2,-214,.6],[-62,-208]].map(f),true,2.5);
    Q.grupo([tr],{...base,cor:C.aventalS,sombra:'#7a6a45',sx:-5,sy:-7,w:w*.9});Q.grupo([fr],{...base,cor:C.avental,sombra:C.aventalS,sx:-8,sy:-8,w:w*.95,pinta:x=>{x.fillStyle=C.most;x.fill(traco(map(curva([[-140,-228],[-86,-236],[4,-219]],false,3),f),4.2,{fechada:false}));x.globalAlpha=.7;x.fillStyle=C.mofo;const q=f([-104,-240]);x.fill(p2d(elipse(q[0],q[1],8,6)));x.globalAlpha=1}})}
  if(!p.so&&p.bL.frente===true)desBraco(bL,'L');
  if(!p.so&&p.bN.cima)desBraco(bN,'N');
  const ctx={TE,TD,B,K,nk,rot,bN,bL,th,fundo};
  // campo de infeccao: nucleos presos as pecas do corpo; o desfoque vira a faixa de "tijolos faltando"
  const zona=(f,X,Y,a,b,g,al=1,bl=20)=>{I.save();I.globalAlpha=al;I.fillStyle='#fff';I.filter=`blur(${bl*Q.esc}px)`;I.fill(p2d(map(curva(borrao(X,Y,a,b,g,rng(Math.abs(X*3|0)+5)),true,4),f)));I.restore()};
  const gl=p.gl,cB=bN.t.centro;
  zona(TE,-140,-150,72*gl,104*gl,.05);zona(TE,-62,-142,34*gl,52*gl,.1,1,12);zona(TE,-104,-264,52*gl,40*gl,0,1,12);zona(TE,-120,-40,46*gl,52*gl,0);zona(TE,-60,-10,66*gl,22*gl,0,.85,14);
  I.save();I.strokeStyle='#fff';I.lineCap='round';I.lineWidth=62*gl;I.filter=`blur(${10*Q.esc}px)`;I.beginPath();cB.slice(0,Math.floor(cB.length*.72)).forEach((q,i)=>i?I.lineTo(q[0],q[1]):I.moveTo(q[0],q[1]));I.stroke();I.restore();
  zona(K,-86,-300,34*gl,80*gl,0);zona(K,-74,-172,58*gl,54*gl,.2);zona(q=>q,p.pN.x-6,-60,34*gl,84*gl,0,1,16);zona(B,-30,-200,46*gl,50*gl,0);
  // grupos: onde a borda ferve. Entre eles o contorno fica liso
  const grupo=(q,a,b,al=1)=>{Gr.save();Gr.globalAlpha=al;Gr.fillStyle='#fff';Gr.filter=`blur(${9*Q.esc}px)`;Gr.beginPath();Gr.ellipse(q[0],q[1],a,b,0,0,7);Gr.fill();Gr.restore()};
  grupo(TE([-96,-270]),62,46);grupo(TE([-172,-190]),30,40,.95);grupo(TE([-112,8]),64,30);grupo(TE([-140,-60]),20,24,.7);
  const cot=cB[Math.floor(cB.length*.45)],omb=cB[Math.floor(cB.length*.08)];grupo(cot,46,40);grupo([omb[0]-22,omb[1]-16],40,26,.9);grupo(V.add(bN.m,V.rot([44,0],bN.g)),40,34,.75);
  grupo(K([-70,-140]),54,34);grupo([p.pN.x-22,-86],30,30,.9);grupo([p.pN.x-30,-10],22,16,.7);
  return{C:Q.c,Gr:Gr.canvas,I:I.canvas,F:F.canvas,Vz:Vz.canvas,S:S.canvas,...ctx}}
