// Escopeta de ferrolho (pump), apontando para a ESQUERDA. Local: punho em (0,0), cano para -x. s = ferrolho (0 frente, 1 atras)
const ARMA={aco:'#4a5263',acoS:'#272c38',acoL:'#8792a8',mad:'#93502a',madS:'#5a2c14',tinta:'#0e0a12'};
const armaPt=(g,q)=>V.add([g.x,g.y],V.rot([q[0]*.96,q[1]*.96],grau2(g.a)));
const grau2=a=>a*Math.PI/180;
const ARMA2={...ARMA,mad:'#5c4a78',madS:'#36294e'},cano=g=>g.serrada?46:0;
function escopeta(Q,g){const A=g.serrada?ARMA2:ARMA,K=cano(g),P=q=>{const r=armaPt(g,q);if(q[2]!=null)r[2]=q[2];if(q[3]!=null)r[3]=q[3];return r},b={tinta:A.tinta,w:4.6,rim:'#ffcf94',rx:2.6,ry:2.2,rimA:.85},s=(g.s||0)*40,L=l=>curva(l.map(P),true,2.2);
  Q.grupo([L([[-232+K,-17,.9],[-60,-17],[-58,-1],[-232+K,-1,.9]]),L([[-244+K,-19,.8],[-226+K,-19,.8],[-226+K,1,.8],[-244+K,1,.8]])],{...b,cor:A.aco,sombra:A.acoS,sx:-1,sy:-5});
  Q.grupo([L([[-204+K*.6,1,.7],[-50,1],[-50,15],[-204+K*.6,15,.7]])],{...b,cor:'#3a4150',sombra:A.acoS,sx:-1,sy:-5,rimA:.3});
  Q.grupo([L([[30,-16,.6],[62,-12],[112,-4],[150,-2,.7],[153,34,.7],[108,28],[66,17],[34,20,.5]])],{...b,cor:A.mad,sombra:A.madS,sx:-2,sy:-8,linhas:[corda([[70,2],[100,8],[138,12]].map(P),.6,.1)]});
  Q.grupo([L([[143,-3,.8],[153,-3,.8],[156,35,.8],[146,34,.8]])],{...b,cor:'#2b2730',sombra:'#17141b',sx:-2,sy:-4,rimA:.3});
  Q.grupo([curva([[-22,16],[-20,34],[-2,38],[12,30],[14,16],[8,16],[6,26],[-4,31],[-14,28],[-15,16]].map(P),true,2)],{...b,w:3.4,cor:A.acoS,sombra:A.acoS,sx:0,sy:0,rimA:.3});
  Q.grupo([L([[-64,-22,.8],[20,-22,.5],[38,-16],[40,18,.5],[-10,20],[-64,17,.8]])],{...b,cor:A.aco,sombra:A.acoS,sx:-2,sy:-9,extra:['#d8a22c'],pinta:x=>{x.fillStyle=A.tinta;x.fill(p2d(L([[-40,-13,.6],[-4,-13,.6],[-4,-3,.6],[-40,-3,.6]])));if(s>4){x.fillStyle='#d8a22c';x.fill(p2d(L([[-40+s*.3,-12,.6],[-14+s*.2,-12,.6],[-14+s*.2,-4,.6],[-40+s*.3,-4,.6]])))}},linhas:[corda([[-56,6],[-20,8],[28,7]].map(P),.2,.2)]});
  Q.grupo([L([[-168+s,-3,.4],[-96+s,-3,.4],[-90+s,8],[-96+s,21,.4],[-168+s,21,.4],[-174+s,8]])],{...b,cor:A.mad,sombra:A.madS,sx:-1,sy:-8,linhas:[-156,-144,-132,-120,-108].map(k=>corda([[k+s,1],[k+s,17]].map(P),.6,.6))});
  return P}
const boca_=g=>armaPt(g,[-246+cano(g),-9]);
function clarao(Q,g,k,sd=1){const x=Q.camada(),c=boca_(g),d=V.norm(V.sub(armaPt(g,[-300+cano(g),-9]),c)),r=rng(sd),an=Math.atan2(d[1],d[0]);
  const est=(R0,cor,n,f,fr)=>{const l=[];for(let i=0;i<n*2;i++){const t=i/(n*2)*Math.PI*2,fw=.55+.75*Math.max(0,Math.cos(t)),R=(i%2?R0*f:R0*(.8+.4*r()))*fw*(fr||1);l.push([...V.add(V.add(c,V.mul(d,R0*.35)),V.rot([Math.cos(t)*R,Math.sin(t)*R*.72],an)),1])}x.fillStyle=cor;x.fill(p2d(curva(l,true,3)))};
  est(150*k,'#0e0a12',9,.44,1.05);est(144*k,'#ff7a18',9,.42);r();est(108*k,'#ffc62e',8,.42);est(70*k,'#fffbe6',7,.5);Q.junta(x)}
function fumaca(Q,c,R,al,sd){if(Q.px){const r=rng(sd),F=[];for(let i=0;i<5;i++)F.push(elipse(c[0]+(r()-.5)*R*1.6,c[1]+(r()-.5)*R*.9,R*(.4+.3*r()),R*(.36+.26*r())));Q.alfa=al;Q.grupo(F,{cor:'#d9d3d0',sombra:'#a49aa0',tinta:'#4a4048',sx:-5,sy:-6});Q.alfa=1;return}const x=Q.camada(),r=rng(sd);const F=[];for(let i=0;i<5;i++)F.push(elipse(c[0]+(r()-.5)*R*1.6,c[1]+(r()-.5)*R*.9,R*(.4+.3*r()),R*(.36+.26*r())));Q.junta(x);Q.x.save();Q.x.globalAlpha=al;Q.grupo(F,{cor:'#d9d3d0',sombra:'#a49aa0',tinta:'#4a4048',w:3,sx:-5,sy:-6,rimA:0});Q.x.restore()}
function cartucho(Q,c,a){const f=q=>V.add(c,V.rot(q,a));Q.grupo([curva([[-15,-7,.7],[10,-7,.7],[10,7,.7],[-15,7,.7]].map(f),true,2)],{cor:'#d22a26',sombra:'#8a1414',tinta:'#0e0a12',w:3.4,sx:-1,sy:-3,rim:'#ffcf94',rimA:.8});Q.grupo([curva([[8,-8,.7],[17,-8,.7],[17,8,.7],[8,8,.7]].map(f),true,2)],{cor:'#e2b03a',sombra:'#9a6c14',tinta:'#0e0a12',w:3.4,sx:-1,sy:-3,rimA:0})}

// ---- empunhadura (pixel): a arma passa INTEIRA na frente do peito. Mao de tras no punho, com o cotovelo aberto para fora; mao da frente
// por baixo do guarda-mao, com as pontas dos dedos aparecendo por cima. Patas com o MESMO pelo e tamanho das patas dele (pedido do LM); so o contorno e os riscos dos dedos separam da arma.
const PATA_FRENTE=['.TTTTT.','TaTaTaT','TaTaTaT','TaaaaaT','TsaaasT','.TTTTT.'],PATA_TRAS=['.TTTTT.','TaaaaaT','TTTaaaT','TaaaaaT','TTTaasT','.TTTTT.'];
function pataPx(Q,C,q,L,cx,cy){const[X,Y]=Q.cel(q),c={T:cor32(C.tinta),a:cor32(C.pelo),s:cor32(C.sombra)};L.forEach((l,j)=>[...l].forEach((k,i)=>{if(c[k])Q.bota(X+i-cx,Y+j-cy,c[k])}))}
function empunha(Q,g,C,k){const{ombN,ombL}=k,s=(g.s||0)*40,pf=armaPt(g,[-134+s,13]),pt=armaPt(g,[43,9]),w={cor:C.pelo,sombra:C.sombra,tinta:C.tinta,sx:-4,sy:-5,rx:2,ry:2,rimA:0};
  const br=(a,co,m,r,o)=>Q.grupo([tubo([a,co,m],r,{fade:.25})],{...w,...o});
  if(!g.solta){const co=V.add(V.mix(ombL,pf,.5),[g.cl?.[0]??4,g.cl?.[1]??30]);br(ombL,co,V.add(pf,[3,7]),[16,17,14],{cor:C.longe,sombra:C.longeS??C.sombra})}
  escopeta(Q,g);
  if(!g.solta)pataPx(Q,C,pf,PATA_FRENTE,3,2);
  const cn=V.add(V.mix(ombN,pt,.5),[g.cn?.[0]??40,g.cn?.[1]??4]);br(ombN,cn,V.add(pt,[9,-1]),[17,18.5,14]);pataPx(Q,C,pt,PATA_TRAS,3,3)}
