// Padaria brasileira antiga, madrugada, luz quente estourada entrando pela ESQUERDA. Mundo 2600x1350 com origem em (-200,-100). Pes dos personagens em y=960.
const CW=2600,CH=1350,OX=200,OY=100,TI='#1c120d';
function tela(w=CW,h=CH,e=1,ox=OX,oy=OY){const c=new OffscreenCanvas(w*e,h*e),x=c.getContext('2d');x.scale(e,e);x.translate(ox,oy);x.lineJoin='round';x.lineCap='round';return x}
const pol=(...l)=>{const p=new Path2D();l.forEach((q,i)=>i?p.lineTo(q[0],q[1]):p.moveTo(q[0],q[1]));p.closePath();return p};
const ret=(X,Y,w,h,r=0)=>{const p=new Path2D();r?p.roundRect(X,Y,w,h,r):p.rect(X,Y,w,h);return p};
const oval=(X,Y,a,b,g=0)=>{const p=new Path2D();p.ellipse(X,Y,a,b,g,0,7);return p};
function O(x,p,cor,som,{w=4,sx=-7,sy=-7,luz,la=.5,ti=TI,pinta}={}){x.save();x.strokeStyle=ti;x.lineWidth=w*2;if(w)x.stroke(p);x.fillStyle=som??cor;x.fill(p);x.clip(p);x.save();x.translate(sx,sy);x.fillStyle=cor;x.fill(p);x.restore();if(pinta)pinta(x);if(luz){x.globalAlpha=la;x.globalCompositeOperation='source-atop';x.strokeStyle=luz;x.lineWidth=9;x.save();x.translate(3,2);const q=new Path2D();x.stroke(p);x.restore()}x.restore()}
const grad=(x,a,b,...c)=>{const g=x.createLinearGradient(...a,...b);c.forEach(([t,k])=>g.addColorStop(t,k));return g};
const mancha=(x,X,Y,a,b,cor,al,r)=>{const l=[];for(let i=0;i<11;i++){const t=i/11*Math.PI*2,k=.65+.6*r();l.push([X+Math.cos(t)*a*k,Y+Math.sin(t)*b*k])}x.save();x.globalAlpha=al;x.fillStyle=cor;x.fill(p2d(curva(l,true,4)));x.restore()};
// ---- pecas de pao
function frances(x,X,Y,s=1,g=0,m=0,r=rng(1)){x.save();x.translate(X,Y);x.rotate(g);x.scale(s,s);O(x,p2d(curva([[-34,2],[-26,-13],[0,-18],[26,-13],[34,2],[24,12],[0,14],[-24,12]],true,3)),'#d9973f','#9a5c22',{w:3,sx:-3,sy:-5,luz:'#ffdc8c',la:.35,pinta:c=>{c.fillStyle='#f3cf86';c.fill(p2d(curva([[-20,-6],[0,-12],[20,-7],[0,-3]],true,3)));if(m){mancha(c,10,2,14,10,'#5f7a34',.95,r);mancha(c,12,2,8,5,'#a9bb5e',.8,r)}}});x.restore()}
function baguete(x,X,Y,L,g,m,r=rng(2)){x.save();x.translate(X,Y);x.rotate(g);O(x,p2d(curva([[-L/2,0],[-L/2+12,-13],[0,-16],[L/2-12,-13],[L/2,0],[L/2-12,12],[0,14],[-L/2+12,12]],true,3)),'#c98535','#8a4f1c',{w:3,sx:-2,sy:-5,luz:'#ffdc8c',la:.35,pinta:c=>{c.strokeStyle='#f0c677';c.lineWidth=6;for(let i=-2;i<=2;i++){c.beginPath();c.moveTo(i*L*.18-9,-9);c.lineTo(i*L*.18+9,6);c.stroke()}if(m)mancha(c,L*.2,0,22,11,'#5f7a34',.95,r)}});x.restore()}
function forma(x,X,Y,s,m,r=rng(3)){x.save();x.translate(X,Y);x.scale(s,s);O(x,p2d(map(FATIA,q=>[q[0]*.42-14,q[1]*.40-4])),'#a9682a','#6c3c15',{w:3,sx:-4,sy:-4});O(x,p2d(map(FATIA,q=>[q[0]*.42,q[1]*.40])),'#c57d33','#8a4f1c',{w:3,sx:-3,sy:-3,luz:'#ffdc8c',la:.3,pinta:c=>{c.fillStyle='#efd9a4';c.fill(p2d(map(DENTRO,q=>[q[0]*.41,q[1]*.39])));if(m){mancha(c,18,-24,22,17,'#5f7a34',.95,r);mancha(c,20,-22,12,8,'#a9bb5e',.7,r);mancha(c,-22,-66,14,12,'#5f7a34',.9,r)}}});x.restore()}
function sonho(x,X,Y,s=1){x.save();x.translate(X,Y);x.scale(s,s);O(x,p2d(curva([[-24,0],[-20,-15],[0,-20],[20,-15],[24,0],[16,10],[-16,10]],true,3)),'#d89a4c','#9b6227',{w:3,sx:-3,sy:-4,pinta:c=>{c.fillStyle='#ffe9a8';c.fillRect(-30,-5,60,6);c.fillStyle='#fffaf0';c.globalAlpha=.85;c.fill(oval(0,-19,16,5))}});x.restore()}
function pudim(x,X,Y){O(x,pol([X-30,Y],[X-20,Y-28],[X+20,Y-28],[X+30,Y]),'#e0a53c','#a66c1c',{w:3,pinta:c=>{c.fillStyle='#7c3f12';c.fillRect(X-30,Y-30,60,9)}})}
function azulejo(x,X,Y,t,r){const v=r();x.fillStyle=v<.5?'#e6dfc8':v<.85?'#ddd4ba':'#cfc6ac';x.fillRect(X,Y,t,t);x.save();x.translate(X+t/2,Y+t/2);x.strokeStyle=x.fillStyle='#3a6295';x.globalAlpha=.8;x.lineWidth=t*.035;
  for(let k=0;k<4;k++){x.save();x.rotate(k*Math.PI/2);x.beginPath();x.ellipse(0,-t*.2,t*.065,t*.15,0,0,7);x.fill();x.beginPath();x.arc(t/2,t/2,t*.3,Math.PI,Math.PI*1.5);x.stroke();x.beginPath();x.arc(t/2,t/2,t*.15,Math.PI,Math.PI*1.5);x.fill();x.restore()}x.fillStyle='#d9a63a';x.beginPath();x.arc(0,0,t*.065,0,7);x.fill();x.restore();
  x.strokeStyle='#8c8570';x.globalAlpha=.65;x.lineWidth=2;x.strokeRect(X,Y,t,t);x.globalAlpha=1;if(v>.93){x.strokeStyle='#5a5342';x.lineWidth=1.6;x.beginPath();x.moveTo(X+t*.2,Y);x.lineTo(X+t*.45,Y+t*.4);x.lineTo(X+t*.35,Y+t*.7);x.lineTo(X+t*.6,Y+t);x.stroke()}}
// ---- 1 parede (com janela, porta, forno, quadro de precos)
function parede(){const x=tela(),r=rng(5);x.fillStyle=grad(x,[-200,0],[2400,0],[0,'#e3bf7e'],[.3,'#c9b083'],[.62,'#9d9676'],[1,'#5e6252']);x.fillRect(-200,-100,2600,920);
  for(let i=0;i<46;i++)mancha(x,r()*2600-200,r()*560-80,30+r()*110,20+r()*70,r()<.5?'#7d7450':'#efdca6',.10+.10*r(),r);
  // reboco descascado com tijolo
  for(const[X,Y,a,b]of[[700,60,90,44],[2280,90,80,70],[1190,20,70,40]]){const l=[];for(let i=0;i<13;i++){const t=i/13*Math.PI*2,k=.7+.5*r();l.push([X+Math.cos(t)*a*k,Y+Math.sin(t)*b*k])}O(x,p2d(curva(l,true,4)),'#a4573a','#7d3d28',{w:2.5,sx:5,sy:7,ti:'#5a4a30',pinta:c=>{c.strokeStyle='#c8a883';c.lineWidth=3;for(let j=-4;j<5;j++){c.beginPath();c.moveTo(X-150,Y+j*20);c.lineTo(X+150,Y+j*20);c.stroke();for(let i=-6;i<7;i++){c.beginPath();c.moveTo(X+i*44+(j&1)*22,Y+j*20);c.lineTo(X+i*44+(j&1)*22,Y+j*20+20);c.stroke()}}}})}
  // azulejo ate meia parede
  const t=62;for(let j=0;j<5;j++)for(let i=0;i<43;i++)azulejo(x,-200+i*t,500+j*t,t,r);
  x.fillStyle=grad(x,[-200,0],[2400,0],[0,'#ffb34a55'],[.35,'#0000'],[.6,'#1d221c40'],[1,'#141a1aa8']);x.fillRect(-200,500,2600,320);
  O(x,ret(-220,482,2640,22),'#39614a','#24402f',{w:3,sx:0,sy:-7});O(x,ret(-220,786,2640,30),'#6b4a2c','#432c18',{w:3,sx:0,sy:-9});
  O(x,ret(-220,-110,2640,34),'#6b4a2c','#432c18',{w:3,sx:0,sy:-10});
  // letreiro pintado
  x.save();x.translate(1010,92);x.textAlign='center';x.font='900 92px "DejaVu Serif",serif';x.lineWidth=12;x.strokeStyle='#4b2a14';const N='PADARIA',R0=1500;[...N].forEach((c,i)=>{const a=(i-3)*.056;x.save();x.translate(Math.sin(a)*R0,R0-Math.cos(a)*R0);x.rotate(a);x.globalAlpha=.9;x.strokeText(c,0,0);x.fillStyle='#a5331f';x.fillText(c,0,0);x.fillStyle='#e8a94a';x.globalAlpha=.55;x.fillText(c,-3,-4);x.restore()});x.restore();
  // porta de loja (esquerda) e vitrine, estouradas de luz
  const fora=(X,Y,w,h)=>{x.fillStyle=grad(x,[X,Y],[X,Y+h],[0,'#ffe9b0'],[.45,'#fffdf0'],[1,'#ffc468']);x.fillRect(X,Y,w,h);x.save();x.beginPath();x.rect(X,Y,w,h);x.clip();x.globalAlpha=.30;x.fillStyle='#e08a3a';x.fillRect(X,Y+h*.62,w*.5,h);x.fillRect(X+w*.62,Y+h*.52,w*.22,h);x.strokeStyle='#d07a30';x.lineWidth=8;x.beginPath();x.moveTo(X+w*.7,Y);x.lineTo(X+w*.7,Y+h);x.moveTo(X+w*.6,Y+h*.18);x.lineTo(X+w*.8,Y+h*.18);x.stroke();x.lineWidth=3;for(const k of[.18,.24]){x.beginPath();x.moveTo(X,Y+h*(k-.05));x.quadraticCurveTo(X+w*.4,Y+h*(k+.08),X+w,Y+h*(k-.03));x.stroke()}x.restore()};
  const mad=['#7a4a26','#4d2b13'];O(x,ret(-150,96,356,712),...mad,{w:5});fora(-128,122,312,676);for(const X of[20])O(x,ret(X,122,18,676),...mad,{w:4});for(const Y of[300,560])for(const[a,b]of[[-128,148],[38,146]])O(x,ret(a,Y,b,12),...mad,{w:3});O(x,ret(-132,640,152,160),...mad,{w:4});O(x,ret(38,640,146,160),...mad,{w:4});for(const a of[-114,56])O(x,ret(a,664,112,112),'#6a3f1f','#4d2b13',{w:3,sx:5,sy:5});O(x,oval(50,590,9,9),'#e8b64a','#a6741e',{w:3});
  O(x,ret(262,130,412,402),...mad,{w:5});fora(284,152,368,358);x.save();x.translate(468,250);x.scale(-1,1);x.textAlign='center';x.font='900 54px "DejaVu Serif",serif';x.globalAlpha=.62;x.fillStyle='#b5481c';x.fillText('PÃO QUENTE',0,0);x.font='bold 27px "DejaVu Serif",serif';x.fillText('TODA HORA',0,42);x.restore();
  O(x,ret(458,152,16,358),...mad,{w:4});O(x,ret(284,376,368,12),...mad,{w:3});O(x,ret(246,526,444,26),'#8a5730','#53300f',{w:4});
  O(x,ret(-170,60,400,44),'#8a5730','#53300f',{w:4,sy:-12});
  // forno a lenha
  const FX=1300;O(x,pol([FX-40,500],[FX-22,150],[FX+30,96],[FX+300,96],[FX+350,150],[FX+368,500]),'#8a4a33','#5c2d1f',{w:5,sx:-10,pinta:c=>{c.strokeStyle='#40201699';c.lineWidth=3.5;for(let j=0;j<18;j++){const Y=98+j*24;c.beginPath();c.moveTo(FX-60,Y);c.lineTo(FX+400,Y);c.stroke();for(let i=0;i<9;i++){const X=FX-40+i*52+(j&1)*26;c.beginPath();c.moveTo(X,Y);c.lineTo(X,Y+24);c.stroke()}}c.fillStyle='#d98c54';c.globalAlpha=.22;for(let i=0;i<22;i++){const j=Math.floor(r()*16);c.fillRect(FX-40+Math.floor(r()*8)*52+(j&1)*26+3,98+j*24+3,46,18)}}});
  O(x,ret(FX+118,-110,92,212),'#7a4230','#4d251a',{w:5,sx:-8});
  const arc=(s,d=0)=>{const p=new Path2D();p.moveTo(FX+164-s,452+d);p.lineTo(FX+164-s,330);p.arc(FX+164,330,s,Math.PI,0);p.lineTo(FX+164+s,452+d);p.closePath();return p};
  O(x,arc(128,8),'#b9744e','#7a4430',{w:5});x.save();x.clip(arc(100));x.fillStyle='#160805';x.fillRect(FX,200,400,300);const g=x.createRadialGradient(FX+164,452,8,FX+164,440,150);g.addColorStop(0,'#fff0a0');g.addColorStop(.22,'#ffae30');g.addColorStop(.55,'#d2450e');g.addColorStop(1,'#d2450e00');x.fillStyle=g;x.fillRect(FX,200,400,300);x.restore();x.strokeStyle=TI;x.lineWidth=5;x.stroke(arc(100));for(let i=0;i<4;i++)frances(x,FX+100+i*42,440,.8,.1*(i-1.5),0);
  O(x,ret(FX+44,450,240,22),'#6b6660','#403c38',{w:4});
  // quadro de precos
  O(x,ret(2010,150,270,250,4),'#7a4a26','#4d2b13',{w:5});O(x,ret(2028,168,234,214),'#22382e','#1a2b23',{w:3,sx:6,sy:6});x.fillStyle='#d9ddcc';x.font='bold 25px "DejaVu Sans",sans-serif';x.textAlign='left';x.globalAlpha=.86;[['PÃO','0,75'],['SONHO','5,00'],['CAFÉ','3,00'],['PUDIM','6,50'],['MIOLO','?????']].forEach(([a,b],i)=>{x.fillStyle=i==4?'#e06a4a':'#d9ddcc';x.textAlign='left';x.fillText(a,2044,206+i*37);x.textAlign='right';x.fillText(b,2248,206+i*37)});x.globalAlpha=1;
  // suporte da TV
  O(x,pol([1700,360],[1930,360],[1930,376],[1830,376],[1822,430],[1808,430],[1800,376],[1700,376]),'#4a4a4e','#2b2b30',{w:4});
  // escurece a direita
  x.fillStyle=grad(x,[900,0],[2400,0],[0,'#0f141c00'],[.55,'#0f141c38'],[1,'#0b1018a0']);x.fillRect(900,-100,1500,930);return x.canvas}
// ---- 2 prateleiras de pao
function prateleiras(){const x=tela(560,440,1,-740,-120),r=rng(21);const X0=780,L=450;
  for(const X of[X0,X0+L-14])O(x,ret(X,140,14,372),'#6e4324','#43260f',{w:4});
  x.fillStyle='#3b2a1c';x.globalAlpha=.55;x.fillRect(X0+14,150,L-28,350);x.globalAlpha=1;
  [250,370,490].forEach((Y,j)=>{if(j===0){for(let i=0;i<4;i++)forma(x,X0+66+i*102,Y-3,.78,i===2||i===0,rng(30+i))}
    if(j===1){for(let i=0;i<5;i++)frances(x,X0+58+i*82,Y-14,1.05,(r()-.5)*.3,i===1||i===4,rng(40+i));for(let i=0;i<4;i++)frances(x,X0+98+i*82,Y-40,1.0,(r()-.5)*.4,i===2,rng(50+i))}
    if(j===2){O(x,pol([X0+34,Y],[X0+22,Y-58],[X0+196,Y-58],[X0+184,Y]),'#b98a4a','#7d5626',{w:3.5,pinta:c=>{c.strokeStyle='#6b451c';c.lineWidth=3;for(let k=0;k<9;k++){c.beginPath();c.moveTo(X0+20+k*22,Y-60);c.lineTo(X0+32+k*20,Y);c.stroke()}for(const k of[16,34]){c.beginPath();c.moveTo(X0+10,Y-k);c.lineTo(X0+210,Y-k);c.stroke()}}});x.save();x.beginPath();x.rect(X0,0,L,Y-56);x.clip();for(let i=0;i<5;i++)baguete(x,X0+52+i*30,Y-88,120,-1.25+i*.16,i===3,rng(60+i));x.restore();for(let i=0;i<3;i++)forma(x,X0+262+i*70,Y-3,.62,i===1,rng(70+i))}
    O(x,ret(X0-14,Y,L+28,16),'#8a5730','#53300f',{w:4,sx:0,sy:-6})});
  x.globalCompositeOperation='source-atop';x.fillStyle=grad(x,[X0,0],[X0+L,0],[0,'#ffb14a40'],[.4,'#0000'],[1,'#10141c55']);x.fillRect(700,0,700,700);return x.canvas}
// ---- 3 balcao de vidro (atras dos personagens)
function balcao(){const x=tela(1260,460,1,-920,-430),r=rng(31);const A=960,B=2140,Y0=560,Y1=868;
  O(x,ret(A,Y0+150,B-A,Y1-Y0-150),'#9c9a8c','#6c6b62',{w:5,sx:0,sy:-20,pinta:c=>{for(let i=0;i<9;i++){c.strokeStyle='#5a594f';c.lineWidth=3;c.beginPath();c.moveTo(A+i*132,Y0+150);c.lineTo(A+i*132,Y1);c.stroke();for(const q of[12,120]){c.fillStyle='#55544b';c.fill(oval(A+i*132+q,Y0+174,3.5,3.5));c.fill(oval(A+i*132+q,Y1-22,3.5,3.5))}}c.fillStyle='#00000030';c.fillRect(A,Y1-26,B-A,30)}});
  O(x,pol([A+18,Y0+4],[B-18,Y0+4],[B,Y0+156],[A,Y0+156]),'#e9d7a2','#e9d7a2',{w:5,sx:0,sy:0,pinta:c=>{c.fillStyle=grad(c,[0,Y0],[0,Y0+156],[0,'#fff3c4'],[.5,'#e6cf95'],[1,'#b99a5e']);c.fillRect(A,Y0,B-A,160)}});
  O(x,ret(A+14,Y0+78,B-A-28,8),'#c9d8d4','#8fa3a0',{w:2.5});
  for(let i=0;i<9;i++){const X=A+70+i*118;if(i%3===0)for(const d of[-22,24])sonho(x,X+d,Y0+66,.95);else if(i%3===1)pudim(x,X,Y0+76);else for(const d of[-26,18])frances(x,X+d,Y0+62,.8,.1,i===5,rng(80+i))}
  for(let i=0;i<8;i++){const X=A+80+i*134;if(i%2)baguete(x,X,Y0+132,112,-.06,i===3,rng(90+i));else for(const d of[-34,6,46])frances(x,X+d,Y0+134,.78,(r()-.5)*.3,i===4&&d===6,rng(100+i+d))}
  x.save();x.clip(pol([A+18,Y0+4],[B-18,Y0+4],[B,Y0+156],[A,Y0+156]));x.globalAlpha=.30;x.fillStyle='#fff';for(const X of[A+120,A+470,A+820])x.fill(pol([X,Y0],[X+66,Y0],[X-24,Y0+160],[X-90,Y0+160]));x.globalAlpha=.42;for(const X of[A+206,A+556])x.fill(pol([X,Y0],[X+14,Y0],[X-76,Y0+160],[X-90,Y0+160]));x.restore();
  for(const X of[A+394,A+788])O(x,ret(X,Y0+2,8,156),'#8b8d86','#5d5f59',{w:2.5});
  O(x,ret(A-18,Y0-20,B-A+36,26,5),'#d8d2c2','#a49d8b',{w:5,sx:0,sy:-10,pinta:c=>{c.strokeStyle='#8f897a';c.lineWidth=2;c.globalAlpha=.6;for(let i=0;i<16;i++){const X=A+r()*(B-A);c.beginPath();c.moveTo(X,Y0-20);c.quadraticCurveTo(X+20,Y0-10,X+14+r()*30,Y0+6);c.stroke()}}});
  // caixa registradora e pote de bala
  O(x,pol([1880,540],[1890,462],[2010,462],[2024,540]),'#7d3a30','#52221b',{w:4.5});O(x,ret(1902,434,96,34,4),'#caa04a','#8a6420',{w:4});x.fillStyle='#1d2a20';x.fillRect(1912,442,76,18);x.fillStyle='#7cff8a';x.font='bold 16px monospace';x.fillText('0,00',1928,457);for(let j=0;j<3;j++)for(let i=0;i<5;i++)O(x,oval(1906+i*21+j*2,482+j*18,6.5,5),'#e8dfc6','#a69c80',{w:2,sx:-1,sy:-1});
  O(x,p2d(curva([[1108,540],[1100,500],[1112,476],[1150,476],[1162,500],[1154,540]],true,3)),'#cfe0d6','#9db5ab',{w:3.5,pinta:c=>{const k=['#d8342c','#e8b23a','#3f8f5c','#d870a0'];for(let i=0;i<22;i++){c.fillStyle=k[i%4];c.fill(oval(1112+r()*40,500+r()*38,6,5))}}});O(x,ret(1106,464,50,13,4),'#a5331f','#6d1d10',{w:3.5});
  x.globalCompositeOperation='source-atop';x.fillStyle=grad(x,[A,0],[B,0],[0,'#ffb14a48'],[.3,'#ffb14a00'],[.6,'#0f141c20'],[1,'#0b101890']);x.fillRect(A-60,300,B-A+120,700);return x.canvas}
// ---- 4 chao xadrez em perspectiva
function chao(){const x=tela(2600,460,1,200,-808),FX=1100,Y0=812,Y1=1260;x.fillStyle='#caa878';x.fillRect(-200,808,2600,460);const py=j=>Y0+(Y1-Y0)*Math.pow(j/9,1.55),px=(i,Y)=>FX+(i*112)*(1+(Y-Y0)/(Y1-Y0)*.95);
  for(let j=0;j<9;j++)for(let i=-16;i<17;i++){const a=py(j),b=py(j+1),k=(i+j)&1,r=rng(i*31+j*7+99)();x.fillStyle=k?(r<.5?'#7a3a29':'#713324'):(r<.5?'#c9b184':'#c0a779');x.fill(pol([px(i,a),a],[px(i+1,a),a],[px(i+1,b),b],[px(i,b),b]))}
  x.strokeStyle='#3e211899';for(let j=1;j<9;j++){x.lineWidth=1.5+j*.3;x.beginPath();x.moveTo(-200,py(j));x.lineTo(2400,py(j));x.stroke()}x.lineWidth=2.4;for(let i=-16;i<18;i++){x.beginPath();x.moveTo(px(i,Y0),Y0);x.lineTo(px(i,Y1),Y1);x.stroke()}
  const r=rng(8);for(let i=0;i<14;i++)mancha(x,r()*2400-100,850+r()*360,30+r()*60,6+r()*12,'#3a1f14',.16,r);
  for(let i=0;i<26;i++){x.fillStyle=r()<.5?'#e0b264':'#b57a33';const X=r()*2200,Y=850+r()*330;x.fill(oval(X,Y,3+r()*4,2+r()*2))}
  x.fillStyle=grad(x,[-200,0],[2400,0],[0,'#ffb04a70'],[.32,'#ffa84018'],[.55,'#0f141c30'],[1,'#080c14b8']);x.fillRect(-200,808,2600,460);x.fillStyle=grad(x,[0,808],[0,1268],[0,'#1a0d0878'],[.12,'#1a0d0800'],[1,'#0a060890']);x.fillRect(-200,808,2600,460);return x.canvas}
// ---- 5 frente desfocada
function frente(){const e=.5,x=tela(2900,1450,e,350,150),f=tela(2900,1450,e,350,150);
  const c=f;c.fillStyle='#1a0f0b';
  O(c,pol([-350,1300],[-350,1050],[-60,1010],[210,1060],[250,1300]),'#4a2a16','#2a150a',{w:0,sx:-20,sy:-26});for(let i=0;i<5;i++)baguete(c,-190+i*72,985-(i%2)*30,300,-1.15+i*.17,0);O(c,pol([-350,1300],[-350,1080],[-60,1046],[200,1090],[230,1300]),'#5a3419','#2c170b',{w:0,sx:-16,sy:-22});
  O(c,pol([2060,1300],[2090,1090],[2550,1050],[2550,1300]),'#30302f','#1a1b1e',{w:0,sx:0,sy:-30});O(c,ret(2170,930,74,170,14),'#8d9aa0','#4b555c',{w:0,sx:-12,sy:0});O(c,ret(2300,980,90,90,6),'#7a5a3a','#3c2b1c',{w:0,sx:-10,sy:-10});
  O(c,ret(1660,-150,10,150),'#17120f','#17120f',{w:0});O(c,pol([1590,70],[1632,-6],[1698,-6],[1740,70]),'#3d5a4a','#1f3127',{w:0,sx:-18,sy:-14});
  x.setTransform(1,0,0,1,0,0);x.filter='blur(7px)';x.drawImage(f.canvas,0,0);return x.canvas}
// ---- 6 luz (somar) e escuro
const LH=(x,X,Y,R,c,a)=>{const g=x.createRadialGradient(X,Y,0,X,Y,R);g.addColorStop(0,c);g.addColorStop(1,c.slice(0,7)+'00');x.globalAlpha=a;x.fillStyle=g;x.fillRect(X-R,Y-R,2*R,2*R);x.globalAlpha=1};
const LB=(x,pts,a,k=.75)=>{x.save();x.filter='blur(7px)';x.globalAlpha=a;const g=x.createLinearGradient(pts[0][0],pts[0][1],pts[2][0],pts[2][1]);g.addColorStop(0,'#ffcf7a');g.addColorStop(k,'#ff9a3a');g.addColorStop(1,'#ff8a2a00');x.fillStyle=g;x.fill(pol(...pts));x.restore()};
const FEIXES=[[290,376,152,.17],[392,456,152,.12],[476,560,152,.17],[572,650,152,.12]];
// luz de tras (atras dos personagens): halo da porta/janela, feixes e recortes no chao
function luz(){const x=tela(2600,1350,.25);x.globalCompositeOperation='lighter';LH(x,-20,400,700,'#ffa648',.44);LH(x,440,320,430,'#ffb050',.26);
  for(const[a,c,d,s]of FEIXES)LB(x,[[a,d],[c,d+10],[c+760,1230],[a+560,1230]],s);for(const[a,c]of[[-128,16],[42,184]])LB(x,[[a,150],[c,160],[c+700,1240],[a+430,1240]],.24);
  for(const[a,w]of[[250,150],[440,150],[660,150],[850,150]]){x.save();x.filter='blur(4px)';x.globalAlpha=.34;x.fillStyle='#ffbe62';x.fill(pol([a,872],[a+w,872],[a+w+170,1070],[a+120,1070]));x.restore()}return x.canvas}
// feixe da frente (por cima dos personagens): fraco, so para banhar
function feixe(){const x=tela(2600,1350,.25);x.globalCompositeOperation='lighter';LH(x,-120,380,480,'#ff9a3c',.13);for(const[a,c,d,s]of FEIXES)LB(x,[[a,d],[c,d+10],[c+760,1230],[a+560,1230]],s*.36);return x.canvas}
function escuro(){const x=tela(2900,1500,.25,350,150);x.fillStyle='#04050a';x.globalAlpha=.94;x.fillRect(-350,-150,2900,1500);x.globalAlpha=1;x.globalCompositeOperation='destination-out';x.save();x.translate(640,790);x.scale(1,1.12);const g=x.createRadialGradient(0,0,60,0,0,430);g.addColorStop(0,'#000000d8');g.addColorStop(.45,'#00000090');g.addColorStop(1,'#0000');x.fillStyle=g;x.fillRect(-500,-500,1000,1000);x.restore();
  x.filter='blur(9px)';x.globalAlpha=.42;x.fill(pol([585,-150],[695,-150],[960,980],[320,980]));return x.canvas}
// ---- 7 TV de tubo com chuvisco (4 quadros) e poeira (8 quadros)
function tv(f){const x=tela(270,230,1,-1690,-150),r=rng(700+f);O(x,ret(1712,176,212,184,14),'#5b4632','#362718',{w:5,sx:-8,sy:-8});O(x,ret(1728,192,150,136,22),'#1a1c20','#0e0f12',{w:3.5});x.save();x.clip(ret(1734,198,138,124,18));x.fillStyle='#8a97a0';x.fillRect(1730,190,160,140);for(let j=0;j<31;j++)for(let i=0;i<35;i++){const v=r();x.fillStyle=v<.36?'#10141a':v<.68?'#e8eef2':'#7c8a94';x.fillRect(1734+i*4,198+j*4,4,4)}x.fillStyle='#ffffffb0';x.fillRect(1730,198+((f*37)%124),160,10);x.fillStyle='#0008';x.fillRect(1730,198+((f*37+60)%124),160,16);
  if(f===2){x.fillStyle='#0a0c10';x.fill(p2d(map(FATIA,q=>[1803+q[0]*.34,302+q[1]*.38])));x.fillStyle='#e8eef2';for(const s of[-1,1])x.fill(oval(1803+s*15,252,5,9));x.strokeStyle='#e8eef2';x.lineWidth=4;x.beginPath();x.arc(1803,266,24,.2,Math.PI-.2);x.stroke()}
  const g=x.createRadialGradient(1803,260,30,1803,260,100);g.addColorStop(0,'#0000');g.addColorStop(1,'#000a');x.fillStyle=g;x.fillRect(1730,190,160,140);x.restore();for(const Y of[214,244])O(x,oval(1900,Y,9,9),'#a88f6a','#6e5a3e',{w:2.5});x.fillStyle=TI;for(let i=0;i<5;i++)x.fillRect(1889,276+i*9,22,4);x.strokeStyle=TI;x.lineWidth=5;x.beginPath();x.moveTo(1800,176);x.lineTo(1756,156);x.moveTo(1826,176);x.lineTo(1880,154);x.stroke();return x.canvas}
function poeira(f,N=12){const x=tela(2000,1000,.25,150,-100),r=rng(41);for(let i=0;i<110;i++){const a=r()*6.28,R=8+r()*26,t=a+f/N*6.283,X=r()*1700-100,Y=130+r()*850,s=(2.2+r()*r()*8),k=.25+.6*r()*(.6+.4*Math.sin(t*1+i));x.globalAlpha=k*clamp(1.25-X/1500,.15,1);x.fillStyle=r()<.6?'#ffe2a0':'#ffc46a';x.beginPath();x.arc(X+Math.cos(t)*R,Y+Math.sin(t)*R*.6,s,0,7);x.fill()}return x.canvas}
