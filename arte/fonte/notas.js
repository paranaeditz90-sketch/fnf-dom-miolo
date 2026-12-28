// setas limpas do LM (desenho proprio). 160x160, seta aponta para CIMA e gira
const LANES=['Left','Down','Up','Right'],GIRO=[-90,180,0,90],COR=[['#b877e6','#7c3fb0','#e9c8ff'],['#3f8cff','#2356c4','#bfe0ff'],['#45c463','#1f8442','#c8f8c4'],['#f0503f','#ad2430','#ffc9ae']];
const SETA=()=>{const p=new Path2D();const P=[[0,-60],[60,2],[60,16],[46,26],[26,10],[26,52],[18,60],[-18,60],[-26,52],[-26,10],[-46,26],[-60,16],[-60,2]];const r=[13,9,9,8,3,9,9,9,9,3,8,9,9];
  const n=P.length;for(let i=0;i<n;i++){const a=P[(i+n-1)%n],b=P[i],c=P[(i+1)%n],u=V.sub(a,b),v=V.sub(c,b),k=r[i],q=V.add(b,V.mul(u,k/V.len(u))),s=V.add(b,V.mul(v,k/V.len(v)));i?p.lineTo(q[0],q[1]):p.moveTo(q[0],q[1]);p.quadraticCurveTo(b[0],b[1],s[0],s[1])}p.closePath();return p};
// modo: nota | static | press | confirm(f)   T = tamanho da tela
function seta(i,modo,f=0,T=160){const c=new OffscreenCanvas(T,T),x=c.getContext('2d'),S=SETA(),[a,b,l]=COR[i];x.translate(T/2,T/2);const e=modo==='press'?.9:modo==='confirm'?[1.12,1.06,1.02,1][f]:1;x.scale(e,e);x.lineJoin='round';
  if(modo==='confirm'){for(const[k,w]of[[.18,34],[.28,22],[.42,12]]){x.save();x.rotate(GIRO[i]*Math.PI/180);x.globalAlpha=k*[1,.9,.75,.6][f];x.strokeStyle=l;x.lineWidth=w+14;x.stroke(S);x.restore()}}
  x.save();x.rotate(GIRO[i]*Math.PI/180);x.strokeStyle='#160d1c';x.lineWidth=15;x.stroke(S);
  const g=x.createLinearGradient(0,-60,0,60);if(modo==='static'){x.fillStyle='#8b8296'}else if(modo==='press'){x.fillStyle=b}else if(modo==='confirm'){g.addColorStop(0,'#fff');g.addColorStop(1,l);x.fillStyle=g}else{g.addColorStop(0,a);g.addColorStop(1,b);x.fillStyle=g}x.fill(S);x.restore();
  // luz de cima e brilho, presos a tela (nao giram)
  x.save();x.rotate(GIRO[i]*Math.PI/180);x.clip(S);x.rotate(-GIRO[i]*Math.PI/180);x.globalCompositeOperation='source-atop';x.save();x.translate(0,5);x.rotate(GIRO[i]*Math.PI/180);x.restore();
  x.strokeStyle=modo==='static'?'#b9b1c2':modo==='press'?a:'#fff';x.globalAlpha=modo==='nota'?.6:.5;x.lineWidth=11;x.save();x.translate(2.5,3.5);x.rotate(GIRO[i]*Math.PI/180);const inv=new Path2D();inv.addPath(S);x.stroke(S);x.restore();
  x.globalAlpha=1;x.strokeStyle=modo==='static'?'#6d6478':modo==='press'?'#160d1c55':b;if(modo==='nota'||modo==='static'){x.lineWidth=8;x.save();x.translate(-2.5,-4);x.rotate(GIRO[i]*Math.PI/180);x.globalAlpha=.75;x.save();x.beginPath();x.rect(-90,-90,180,180);x.clip();x.stroke(S);x.restore();x.restore()}
  x.restore();
  // "3" risquinhos de luz no miolo da seta (as marcas da testa)
  if(modo==='nota'){x.save();x.rotate(GIRO[i]*Math.PI/180);x.strokeStyle=l;x.lineCap='round';x.lineWidth=6;x.globalAlpha=.95;for(const[p,q]of[[[0,-34],[0,-12]],[[-15,-22],[-11,-8]],[[15,-22],[11,-8]]]){x.beginPath();x.moveTo(...p);x.lineTo(...q);x.stroke()}x.restore()}
  return c}
// rabo: 8 colunas (corpo, ponta) x 4 direcoes; H alto, corpo emenda em si mesmo; ponta: corpo ate .5H, acaba em .82H
function rabo(W=52,H=128){const c=new OffscreenCanvas(W*8,H),x=c.getContext('2d');for(let i=0;i<4;i++){const[a,b,l]=COR[i];for(let k=0;k<2;k++){x.save();x.translate((i*2+k)*W,0);x.beginPath();x.rect(0,0,W,H);x.clip();const p=new Path2D();if(k)p.roundRect(8,-40,W-16,H*.80+40,[0,0,17,17]);else p.rect(8,-9,W-16,H+18);x.strokeStyle='#160d1c';x.lineWidth=9;x.stroke(p);x.fillStyle=a;x.fill(p);x.clip(p);x.fillStyle=l;x.fillRect(13,-9,6,k?H*.68+9:H+18);x.fillStyle=b;x.fillRect(W-18,-9,12,H+18);x.restore()}}return c}
function mascaras(){const c=new OffscreenCanvas(640,160),x=c.getContext('2d');for(let i=0;i<4;i++){x.save();x.translate(80+160*i,80);x.rotate(GIRO[i]*Math.PI/180);x.lineJoin='round';x.lineWidth=8;x.stroke(SETA());x.fill(SETA());x.restore()}return c}
