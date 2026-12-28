// Colagens escondidas ATRAS da gosma: so aparecem pelas janelinhas. Tudo desenho nosso.
function _rosto(x,X,Y,r,pele,cab,boca,g=0){x.save();x.translate(X,Y);x.rotate(g);x.fillStyle=cab;x.beginPath();x.ellipse(0,-r*.25,r*1.22,r*1.15,0,0,7);x.fill();x.fillStyle=pele;x.beginPath();x.ellipse(0,r*.1,r*.95,r*1.1,0,0,7);x.fill();
  x.fillStyle='#fff';for(const s of[-1,1]){x.beginPath();x.ellipse(s*r*.38,-r*.1,r*.27,r*.34,0,0,7);x.fill()}x.fillStyle='#0a0a12';for(const s of[-1,1]){x.beginPath();x.arc(s*r*.38,-r*.05,r*.12,0,7);x.fill()}
  x.fillStyle=boca;x.beginPath();x.ellipse(0,r*.62,r*.3,r*.24,0,0,7);x.fill();x.lineWidth=r*.09;x.strokeStyle='#0a0a12';x.beginPath();x.ellipse(0,r*.1,r*.95,r*1.1,0,0,7);x.stroke();x.restore()}
function _pao(x,X,Y,a,b,g,c,s){x.save();x.translate(X,Y);x.rotate(g);x.fillStyle=c;x.strokeStyle='#1a0c04';x.lineWidth=5;x.beginPath();x.ellipse(0,0,a,b,0,0,7);x.fill();x.stroke();x.strokeStyle=s;x.lineWidth=b*.2;for(const k of[-.5,0,.5]){x.beginPath();x.moveTo(a*k-b*.3,-b*.55);x.lineTo(a*k+b*.3,b*.5);x.stroke()}x.restore()}
function colagemMiolo(T=768){const c=new OffscreenCanvas(T,T),x=c.getContext('2d');x.fillStyle='#000';x.fillRect(0,0,T,T);
  // azulejo portugues azul/branco (canto inferior esquerdo e meio)
  for(let i=0;i<5;i++)for(let j=0;j<5;j++){const X=20+i*74,Y=390+j*74;x.fillStyle=(i+j)%2?'#1230e0':'#2a6bff';x.fillRect(X,Y,70,70);x.fillStyle='#fff';x.beginPath();x.arc(X+35,Y+35,20,0,7);x.fill();x.fillStyle='#0a18a8';for(let k=0;k<4;k++){x.beginPath();x.ellipse(X+35+16*Math.cos(k*Math.PI/2),Y+35+16*Math.sin(k*Math.PI/2),12,6,k*Math.PI/2,0,7);x.fill()}}
  // toalha xadrez verde + folhagem (direita, alto)
  for(let i=0;i<8;i++)for(let j=0;j<7;j++){x.fillStyle=(i+j)%2?'#23c81e':(i%2?'#0f7d18':'#8bf024');x.fillRect(470+i*38,40+j*38,38,38)}
  // toalha vermelha
  for(let i=0;i<6;i++)for(let j=0;j<6;j++){x.fillStyle=(i+j)%2?'#f01818':(i%2?'#fff4ea':'#ff7a1a');x.fillRect(20+i*36,30+j*36,36,36)}
  _pao(x,330,110,110,46,-.4,'#ffa51e','#ffe27a');_pao(x,330,235,96,44,.3,'#ffd21a','#fff3b0');_pao(x,600,640,130,56,-.2,'#ff8418','#ffd84a');_pao(x,470,350,80,40,.9,'#ffc21a','#fff');
  _rosto(x,640,430,74,'#ffc08a','#a126e8','#e0122a',.15);_rosto(x,470,520,62,'#9a5a2c','#18c4e8','#ff4fa8',-.2);_rosto(x,150,310,56,'#ffd9b0','#ff2fb4','#b0101c',.1);
  x.fillStyle='#17d6f0';x.fillRect(700,520,60,180);x.fillStyle='#ff36c4';x.beginPath();x.ellipse(430,690,70,44,.3,0,7);x.fill();x.fillStyle='#f4f6fa';for(let i=0;i<9;i++)x.fillRect(395+i*22,430,12,150-(i%3)*30);
  x.fillStyle='#fff';x.beginPath();x.ellipse(690,330,46,28,-.4,0,7);x.fill();x.fillStyle='#1b2ff0';x.fillRect(560,318,90,34);return c}
function colagemBicho(cfg,cores,T=768,br=1.35){const c=new OffscreenCanvas(T,T),x=c.getContext('2d');x.fillStyle='#000';x.fillRect(0,0,T,T);const r=rng(9);
  for(let i=0;i<34;i++){x.fillStyle=cores[Math.floor(r()*cores.length)];const w=50+r()*170,h=40+r()*130;x.save();x.translate(r()*T,r()*T);x.rotate((r()-.5)*.7);x.beginPath();x.ellipse(0,0,w/2,h/2,0,0,7);x.fill();x.restore()}
  const cara=(X,Y,e,op,g)=>{const Q=new Quadro(420,470,210,440,e);bicho(Q,cfg,sobre(sobre(POSE0,cfg.pose||{}),op),{});x.save();x.translate(X,Y);x.rotate(g);x.filter='saturate(1.5) brightness('+br+')';x.drawImage(Q.c,-Q.c.width/2,-Q.c.height*.36);x.restore()};
  cara(200,190,1.25,{boca:{tipo:'A',o:.9,w:1}},-.2);cara(585,230,1.35,{boca:{tipo:'O',o:.8,w:1}},.18);cara(230,570,1.4,{boca:{tipo:'E',o:.8,w:1.1}},.1);cara(600,620,1.2,{boca:{tipo:'dentes',o:.8,w:1.1}},-.25);return c}
