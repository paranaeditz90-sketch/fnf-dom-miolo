// node icones_px.js PASTA -> cabecas em pixel art no tamanho real (normal e perdendo). Os do jogador olham para a DIREITA no arquivo (o jogo espelha); Miolo sai com as camadas da gosma ao lado
const abre=require('./pagina.js');const P=process.argv[2];(async()=>{const{b,png}=await abre(['motor.js','bicho.js','elenco.js','miolo.js','arma.js','anima.js','poses.js','roubo.js','pixel.js']);
const f=(r,ab,c)=>[{olho:{abre:ab,ang:.35},boca:{tipo:'fechada',o:0,w:1.2,canto:c},cab:{r}},0];
const D={lm:['LM','CLM',1,{orN:-22,orL:18,tufo:-1.1},.9],chaz:['CHAZ','CCH',1,{orN:-20,orL:16},.95],rilley:['RIL','CRI',1,{orN:-14,orL:12},.8],urso:['URSO','CUR',0,{},.7]};
for(const[n,[cfg,c,fl,pe,ab]]of Object.entries(D))for(let i=0;i<2;i++){const U=n==='urso';
 const p=i?(U?{olho:{rosto:'aperta'},cab:{r:-10,pit:.5}}:{olho:{abre:.5,fecha:'aperta'},boca:{tipo:'dentes',o:.7,w:1.1,canto:-.5},cab:{r:9,pit:.35},...pe}):(U?{olho:{abre:.7,ang:-.8},cab:{r:0}}:{olho:{abre:ab,ang:.35},boca:{tipo:'fechada',o:0,w:1.2,canto:.5},cab:{r:-3}});
 await png(`(p)=>{const Q=new Grade(110,100,55,95);p=sobre(${c}.base,p);p.so=1;p.sx=p.sy=1;p.semSacola=1;bicho(Q,${cfg},p,{});const s=Q.saida();if(!${fl})return s;const c=new OffscreenCanvas(110,100),x=c.getContext('2d');x.imageSmoothingEnabled=false;x.translate(110,0);x.scale(-1,1);x.drawImage(s,0,0);return c}`,p,`${P}/${n}${i}.png`)}
const mi=[{fenda:.1,cab:{r:4}},{fenda:.85,cab:{r:-6},gl:1.25,bib:-14}];
for(let i=0;i<2;i++)await png(`(p)=>{const ox=[25,26][${i}],oy=[100,100][${i}];p=sobre(MB,p);p.so=1;p.curva=0;p.quad=[0,0];p.peito=[0,0];const Q=new Quadro(400,400,ox*8,oy*8,1.5),r=miolo(Q,p,{}),G=new Grade(50,50,ox,oy,UM,5),g=miolo(G,p,{});
 const c=new OffscreenCanvas(300*7,300),x=c.getContext('2d');x.imageSmoothingQuality='high';[r.I,r.F,r.Vz,r.Gr].forEach((m,j)=>x.drawImage(m,(j+1)*300,0,300,300));x.imageSmoothingEnabled=false;x.drawImage(G.saida(),0,0,300,300);
 [g.F,g.Vz].forEach((m,j)=>{const o=G.le(m.getContext('2d'),[-1e6,-1e6,1e6,1e6]),A=new Uint32Array(2500),li=(j?.5:.42)*G.s*G.s;o.n.forEach((v,k)=>{if(v>=li)A[k]=0xffffffff});const t=new OffscreenCanvas(50,50);t.getContext('2d').putImageData(new ImageData(new Uint8ClampedArray(A.buffer),50,50),0,0);x.drawImage(t,(5+j)*300,0,300,300)});return c}`,mi[i],`${P}/mi${i}.png`);
await b.close()})()
