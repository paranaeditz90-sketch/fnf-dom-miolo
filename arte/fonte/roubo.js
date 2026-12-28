// Voz roubada: a gosma imita o DONO da voz (orelhas, laco, rabo, tufo) saindo da cabeca de pao, e os olhos dele piscam dentro da rachadura.
const ROUBO={
 chaz:{iris:'#8350e8',irisS:'#6336bd',S(D){const{e,d,k}=D;
   e([[-90,-222],[-140,-250],[-196,-226],[-222,-150],[-226,-50],[-204,20],[-170,14],[-150,-50],[-140,-130],[-108,-180]]);
   d([[86,-226],[140,-256],[200,-228],[230,-146],[236,-34],[214,44],[178,34],[160,-50],[148,-140],[112,-184]]);
   e([[-56,-232,.4],[-62,-300],[-34,-348,1],[-20,-300],[4,-322,1],[14,-276],[20,-232,.4]]);
   e([[-128,-300],[-170,-372],[-226,-386],[-248,-334],[-216,-296],[-160,-286]]);e([[-128,-304],[-112,-376],[-134,-436],[-180,-430],[-182,-376],[-152,-316]]);e([[-152,-282],[-138,-318],[-108,-306],[-112,-270]])}},
 rilley:{iris:'#8350e8',irisS:'#6336bd',S(D){const{e,d,k,tubo_}=D;
   e([[-122,-200,.6],[-150,-300],[-150,-392,1],[-92,-332],[-26,-236,.6]]);d([[24,-236,.6],[78,-320],[156,-410,1],[158,-300],[122,-196,.6]]);
   e([[-116,-120,.5],[-196,-112,1],[-130,-86],[-190,-60,1],[-104,-52,.5]]);d([[100,-112,.5],[178,-104,1],[116,-80],[172,-48,1],[96,-44,.5]]);
   tubo_([[-50,-196],[-150,-170],[-232,-214],[-250,-318],[-200,-392],[-262,-452]],[26,23,21,20,19,16])}},
 lm:{iris:'#c79be0',irisS:'#926da2',S(D){const{e,d,tubo_}=D;
   e([[-90,-218],[-144,-244],[-200,-214],[-226,-130],[-222,-30],[-196,36,1],[-168,-30],[-148,-120],[-108,-178]]);
   d([[88,-222],[146,-250],[206,-216],[236,-126],[232,-14],[206,58,1],[176,-24],[156,-126],[112,-182]]);
   e([[-96,-226,.5],[-124,-340],[-112,-428,1],[-52,-338],[-26,-296,.8],[8,-404,1],[34,-306],[36,-226,.5]]);
   tubo_([[-50,-196],[-140,-176],[-214,-206],[-250,-290],[-236,-384]],[24,36,44,38,8])}},
 urso:{iris:'#26150b',irisS:'#0d0603',S(D){const{e,d,bola}=D;bola(-1,-116,-270,62,58);bola(1,118,-276,66,62);
   e([[-110,-60,.4],[-170,-84],[-196,-50],[-170,-14],[-104,-10,.4]]);d([[96,-60,.4],[160,-88],[190,-50],[164,-8],[96,-10,.4]])}}};
function rouba(Q,r,dono,desenho,som){                                                                 // devolve [S,E]: silhueta roubada e olhos
  const novo=()=>{const c=new OffscreenCanvas(Q.c.width,Q.c.height),x=c.getContext('2d');x.setTransform(Q.x.getTransform());return x},S=novo(),E=novo(),R=ROUBO[dono];S.fillStyle='#fff';
  const est=[1+.05*Math.sin(desenho*1.9),1+.07*Math.cos(desenho*1.3)],inc=q=>{const v=[(q[0])*est[0]*1.02+(-236-q[1])*-.05,-200+(q[1]+200)*est[1]];return q[2]!=null?[...v,q[2]]:v};   // torta e alta demais, muda a cada desenho
  const D={e:l=>S.fill(p2d(map(curva(l.map(inc),true,3),r.TE))),d:l=>S.fill(p2d(map(curva(l.map(inc),true,3),r.TD))),bola:(s,X,Y,a,b)=>S.fill(p2d(map(elipse(X,Y,a*est[0],b*est[1]),s<0?r.TE:r.TD))),
    tubo_:(l,R_)=>S.fill(p2d(tubo(l.map((q,i)=>r.K([q[0]+(i>2?8*Math.sin(desenho*1.7+i):0),q[1]])),R_,{})))};R.S(D);
  if(r.th>.12){const pisca=desenho%5===3,m=V.mix(r.TE([4,-186]),r.TD([4,-186]),.5),lar=V.len(V.sub(r.TE([4,-176]),r.TD([4,-176]))),k=clamp(lar/80,.42,1.5),C0=V.add(m,V.rot([0,14],r.rot));E.save();E.translate(C0[0],C0[1]);E.rotate(r.rot);E.scale(k,k);
    for(const s of[-1,1]){E.save();E.translate(s*21,0);if(pisca){E.strokeStyle='#f2e4e8';E.lineWidth=4;E.beginPath();E.moveTo(-15,0);E.quadraticCurveTo(0,7,15,0);E.stroke()}else{E.beginPath();E.ellipse(0,0,17,dono==='urso'?14:17,0,0,7);E.clip();E.fillStyle='#f7ecf2';E.fillRect(-20,-20,40,40);E.fillStyle=R.iris;E.beginPath();E.arc(4,2,10.5,0,7);E.fill();E.fillStyle='#160a1e';E.beginPath();E.arc(5,2,5,0,7);E.fill();E.fillStyle='#fff';E.beginPath();E.arc(1,-2,2.8,0,7);E.fill();E.fillStyle='#07060b';E.fillRect(-20,-22,40,12+(s*2));}E.restore()}E.restore()}
  return[S.canvas,E.canvas]}
