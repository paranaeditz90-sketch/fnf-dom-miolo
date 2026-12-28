// poses da cena de morte: node morte_poses.js PASTA -> um PNG 150x110 (pe em 75,104) por desenho; _c = so o corpo, _k = so a cabeca
const abre=require('./pagina.js'),fs=require('fs');const[,,pasta]=process.argv;
(async()=>{fs.mkdirSync(pasta,{recursive:true});const{b,p,png}=await abre(['motor.js','bicho.js','elenco.js','miolo.js','arma.js','anima.js','poses.js','roubo.js','pixel.js']);
await p.evaluate(()=>{
  const MED={olho:{abre:1,ang:-.5},boca:{tipo:'dentes',o:.45,w:.9,canto:-.6}},HOR={olho:{abre:1,ang:-.6},boca:{tipo:'O',o:.9,w:.9}},GRITO={olho:{abre:1,ang:-.5},boca:{tipo:'A',o:1,w:1.1}};
  const MORTO={olho:{abre:.38,ang:-.2,iy:.5},boca:{tipo:'fechada',o:0,w:.8,canto:-.5}},DOR={olho:{fecha:'aperta',abre:.5},boca:{tipo:'dentes',o:.8,w:1.1,canto:-.3}};
  const m=(C,o)=>sobre(mistura(C.base,C.base,0),o),P={};
  const treme=(C,n,cara,o={})=>{for(let i=0;i<4;i++){const q=m(C,{sx:1.03,sy:.965-.012*(i%2),curva:8+2*(i>1),corpo:[4+[0,1.5,0,-1.5][i],4],cab:{x:3+[0,2,0,-2][i],y:9+[0,1,2,1][i],r:4,pit:.15},...cara,orN:-26,orL:16,rabo:-22,...o});P[n+'-medo'+i]=[C,q]}};
  // ---- LM
  treme(CLM,'lm',MED,{bN:{m:[30,-104],b:18,t:'punho',cima:true},bL:{m:[-44,-104],b:-18,t:'punho'}});
  const pe={sx:1.02,sy:.98,curva:6,corpo:[2,2],cab:{x:2,y:5,r:3,pit:0},orN:-18,orL:10,rabo:-14};
  P['lm-corte']=[CLM,m(CLM,{...pe,...HOR,bN:{m:[52,-78],b:18,t:'aberta',g:70},bL:{m:[-66,-78],b:-16,t:'aberta',g:110}})];
  const braco=(a,c)=>({bN:{m:a,b:26,t:'aberta',g:-80,cima:true},bL:{m:c,b:-26,t:'aberta',g:250,frente:true}});
  P['lm-pe0']=[CLM,m(CLM,{...pe,...HOR,bN:{m:[66,-92],b:18,t:'aberta',g:60},bL:{m:[-80,-92],b:-16,t:'aberta',g:120}})];
  P['lm-pe1']=[CLM,m(CLM,{...pe,...braco([40,-196],[-46,-190])})];P['lm-pe2']=[CLM,m(CLM,{...pe,curva:12,...braco([34,-206],[-38,-200])})];
  P['lm-joelho0']=[CLM,m(CLM,{sx:1.08,sy:.84,curva:-8,corpo:[-4,8],bN:{m:[58,-70],b:16,t:'solta',g:80},bL:{m:[-70,-68],b:-14,t:'solta',g:100},rabo:-24})];
  P['lm-joelho1']=[CLM,m(CLM,{sx:1.13,sy:.7,curva:-22,corpo:[-12,14],bN:{m:[44,-48],b:14,t:'solta',g:90},bL:{m:[-86,-46],b:-12,t:'solta',g:100},rabo:-32})];
  P['lm-mole']=[CLM,m(CLM,{sx:1,sy:.98,curva:-10,corpo:[-3,2],bN:{m:[46,-70],b:10,t:'solta',g:90},bL:{m:[-62,-68],b:-10,t:'solta',g:92},rabo:-34})];
  // cabecas do LM: no ar, no chao, e a que volta
  const reta={sx:1,sy:1,curva:0,corpo:[0,0],cab:{x:0,y:0,r:0,yaw:0,pit:0}};
  P['lm-voa']=[CLM,m(CLM,{...reta,...HOR,orN:-26,orL:18})];P['lm-chao']=[CLM,m(CLM,{...reta,...MORTO,orN:-30,orL:22})];P['lm-pisca']=[CLM,m(CLM,{...reta,...MORTO,olho:{fecha:'dorme',abre:.2},orN:-30,orL:22})];
  P['lm-ri0']=[CLM,m(CLM,{...reta,olho:{abre:1,ang:.9},boca:{tipo:'dentes',o:.7,w:1.25,canto:.7},orN:-14,orL:10})];P['lm-ri1']=[CLM,m(CLM,{...reta,olho:{abre:.85,ang:1.1},boca:{tipo:'dentes',o:.95,w:1.3,canto:.8},orN:-20,orL:14})];
  P['lm-berra']=[CLM,m(CLM,{...reta,olho:{abre:1,ang:1.2},boca:{tipo:'A',o:1,w:1.35},orN:-28,orL:20})];
  for(let i=0;i<4;i++)P['lm-boneco'+i]=[CLM,m(CLM,{sx:1,sy:.985+[0,.012,0,-.012][i],curva:-6+[0,5,1,-5][i],corpo:[-2+[0,2,0,-2][i],2],peito:.3,bN:{m:[50+[0,3,1,-2][i],-72+[0,-2,0,2][i]],b:10,t:'solta',g:88},bL:{m:[-66+[0,3,1,-2][i],-74+[0,2,0,-2][i]],b:-10,t:'solta',g:94},rabo:-30+[0,8,2,-8][i]})];
  // ---- Rilley: olha o chao, sobe espetada, a cabeca cai
  treme(CRI,'ri',MED,{bN:{m:[36,-104],b:18,t:'punho',cima:true},bL:{m:[-50,-100],b:-18,t:'punho'}});
  P['ri-olha']=[CRI,m(CRI,{sx:1.05,sy:.9,curva:-4,corpo:[0,8],cab:{x:-4,y:16,r:-4,pit:.8},...HOR,olho:{abre:1,ang:-.5,iy:.5},bN:{m:[78,-96],b:18,t:'aberta',g:40},bL:{m:[-92,-96],b:-16,t:'aberta',g:140},orN:-20,orL:14,rabo:-20})];
  const pend={pN:{x:16,y:-10,r:14},pL:{x:-22,y:-10,r:14}};
  P['ri-fura']=[CRI,m(CRI,{sx:.95,sy:1.1,curva:-14,corpo:[-3,-4],peito:.8,cab:{x:6,y:-6,r:24,yaw:0,pit:-1},...GRITO,bN:{m:[112,-160],b:16,t:'aberta',g:-20},bL:{m:[-124,-156],b:-16,t:'aberta',g:200},orN:20,orL:20,rabo:30})];
  P['ri-treme']=[CRI,m(CRI,{sx:.97,sy:1.06,curva:-10,corpo:[-2,-2],peito:.5,cab:{x:4,y:-3,r:16,yaw:0,pit:-.6},...DOR,bN:{m:[92,-104],b:16,t:'aberta',g:30},bL:{m:[-104,-100],b:-16,t:'aberta',g:150},orN:10,orL:14,rabo:10})];
  P['ri-cai']=[CRI,m(CRI,{sx:.98,sy:1.03,curva:-6,corpo:[-2,2],cab:{x:-4,y:12,r:-8,yaw:.1,pit:.6},...MORTO,bN:{m:[54,-60],b:8,t:'solta',g:90},bL:{m:[-66,-58],b:-8,t:'solta',g:92},orN:-20,orL:-10,rabo:-34})];
  P['ri-morta']=[CRI,m(CRI,{sx:.98,sy:1.02,curva:-4,corpo:[-2,3],cab:{x:-6,y:17,r:-14,yaw:.15,pit:.9},...MORTO,bN:{m:[50,-54],b:6,t:'solta',g:90},bL:{m:[-62,-52],b:-6,t:'solta',g:92},orN:-26,orL:-16,rabo:-38})];
  // ---- Chaz: grita para a Rilley, e agarrado, esticado, partido
  treme(CCH,'ch',MED,{bN:{m:[34,-104],b:18,t:'punho',cima:true},bL:{m:[-46,-104],b:-18,t:'punho'}});
  P['ch-grita']=[CCH,m(CCH,{sx:1.02,sy:.99,curva:-26,corpo:[-10,2],peito:-.6,cab:{x:-8,y:4,r:-6,yaw:.4,pit:0},...GRITO,bN:{m:[60,-84],b:18,t:'aberta',g:60},bL:{m:[-132,-150],b:-12,t:'aberta',g:176},orN:-14,orL:-18,rabo:20})];
  P['ch-preso']=[CCH,m(CCH,{sx:.97,sy:1.05,curva:0,corpo:[0,0],cab:{x:2,y:0,r:4,pit:-.4},...GRITO,bN:{m:[86,-150],b:16,t:'aberta',g:-30},bL:{m:[-98,-150],b:-16,t:'aberta',g:210},orN:10,orL:14,rabo:20})];
  for(let i=0;i<2;i++)P['ch-estica'+i]=[CCH,m(CCH,{sx:.9-.02*i,sy:1.16+.03*i,curva:3-6*i,corpo:[0,-4],cab:{x:2-3*i,y:-4,r:3-6*i,pit:-.6},...(i?DOR:GRITO),bN:{m:[92,-176+6*i],b:14,t:'aberta',g:-50},bL:{m:[-104,-170-6*i],b:-14,t:'aberta',g:230},orN:16,orL:16,rabo:26})];
  P['ch-metade']=[CCH,m(CCH,{...reta,cab:{x:-3,y:10,r:-10,yaw:.1,pit:.5},...MORTO,bN:{m:[50,-92],b:8,t:'solta',g:90},bL:{m:[-64,-90],b:-8,t:'solta',g:92},orN:-22,orL:-12,rabo:-20})];
  // ---- Urso
  for(let i=0;i<4;i++)P['ur-medo'+i]=[CUR,soma(CUR.base,{sy:.97-.01*(i%2),corpo:[[0,2,0,-2][i],3],cab:{x:[0,2,0,-2][i],y:5+(i%2)}})];
  P['ur-olha']=[CUR,sobre(soma(CUR.base,{sy:.93,corpo:[0,6],cab:{y:10}}),{boca:{tipo:'O',o:.8,w:1}})];
  globalThis._P=P});
const l=await p.evaluate(()=>Object.keys(_P));
for(const n of l)for(const q of['','_c','_k'])await png(`(a)=>{const[C,p0]=_P[a.n],p=sobre(p0,{});for(const k in p0)p[k]=p0[k];if(a.q==='_c')p.semCab=1;if(a.q==='_k')p.so=1;const Q=new Grade(150,110,75,104);desenha(Q,C,p,{orN:0,orL:0,rabo:0,rabo2:0,tufo:0});return Q.saida()}`,{n,q},`${pasta}/${n}${q}.png`);
await b.close();console.log(l.length,'poses')})()
