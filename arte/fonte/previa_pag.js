// compositor da previa: le SO os arquivos de mod/ (folhas, XML e JSON) e imita as regras do V-Slice que li no codigo (posicao, escala, scroll, hold/end, danceEvery)
const FPS=24,SM=60/170/4,BEAT=SM*4,IM={},XM={},TX={};let ST0,STE,CH={},N,CEN;
const NS={},LANE=['LEFT','DOWN','UP','RIGHT'],LL=['Left','Down','Up','Right'];
async function img(p){return IM[p]??=createImageBitmap(await(await fetch('/mod/images/'+p+'.png')).blob(),{premultiplyAlpha:'premultiply'})}
async function folha(p){if(XM[p])return;const d=new DOMParser().parseFromString(await(await fetch('/mod/images/'+p+'.xml')).text(),'text/xml'),o=[];for(const s of d.querySelectorAll('SubTexture')){const g=k=>+s.getAttribute(k);o.push({n:s.getAttribute('name'),x:g('x'),y:g('y'),w:g('width'),h:g('height'),fx:g('frameX'),fy:g('frameY'),W:g('frameWidth'),H:g('frameHeight')})}XM[p]=o;TX[p]=await img(p)}
const PC={};const quad=(p,pref)=>PC[p+'|'+pref]??=XM[p].filter(s=>s.n.startsWith(pref)).sort((a,b)=>parseInt(a.n.slice(pref.length))-parseInt(b.n.slice(pref.length)));
async function carrega(){const j=async p=>(await fetch('/mod/data/'+p+'.json')).json();ST0=await j('stages/padaria');STE=await j('stages/padaria-apagada');CEN=await j('cenas/silhuetas');N=await(await fetch('/tmp/notas.json')).json();
  for(const s of[ST0,STE])for(const p of s.props){if(p.animations)await folha(p.assetPath);else IM[p.assetPath]=await img(p.assetPath)}
  for(const c of['dom-miolo','lm','chaz','rilley','urso']){const d=CH[c]=await j('characters/'+c);d.A={};for(const a of d.animations){const s=a.assetPath??d.assetPath;await folha(s);d.A[a.name]={s,q:quad(s,a.prefix),pref:a.prefix}}const i=d.A.idle.q[0];d.W=i.W;d.H=i.H;d.t=linha(c)}
  for(const d of['miolo','chaz','rilley','lm','urso'])await folha('characters/dom-miolo-voz-'+d);for(const d of['miolo','chaz','rilley','lm'])await folha('silhueta/dom-miolo-neg-'+d);await folha('silhueta/riscos');await folha('silhueta/tv-apaga');
  for(const q of['lm','miolo']){NS[q]=(await j('notestyles/'+q)).assets;await folha('notas/'+q+'-notas');await folha('notas/'+q+'-receptores');IM['r'+q]=await img('notas/'+q+'-rabo');await folha('icons/icon-'+(q=='lm'?'lm':'dom-miolo'))}}
// linha do tempo: canta no tempo da nota; base -> -hold; fim da nota + singTime -> -end -> parado
const XTR={lm:[[3*16+8,'abertura-recarrega'],[6*16+12,'abertura-guarda'],[78*16+4,'mira'],[79*16,'atira'],[79*16+8,'recarrega'],[80*16,'abaixa']],urso:[[79*16,'baleado']]};
function linha(c){const k=c=='dom-miolo'?'miolo':c,ev=N[k].map(n=>({t:n.t,a:'sing'+LANE[n.l],fim:n.t+(n.d||0),v:n.v}));for(const[s,a]of XTR[k]??[])ev.push({t:s*SM,a,x:1,v:k});return ev.sort((a,b)=>a.t-b.t)}
function pose(c,t){const d=CH[c],ev=d.t;let e=null;for(const q of ev){if(q.t<=t+1e-6)e=q;else break}const fq=(a,s)=>Math.floor((t-s)*24+1e-6),st=CH[c].singTime*SM;
  if(e){const A=d.A[e.a],L=A.q.length,h=d.A[e.a+'-hold'],f=fq(0,e.t);if(e.x){if(f<L)return{a:e.a,f,v:e.v};if(h)return{a:e.a+'-hold',f:(f-L)%h.q.length,v:e.v};if(e.a!='abaixa'&&!e.a.startsWith('abertura'))return{a:e.a,f:L-1,v:e.v}}
    else{const fim=e.fim+st;if(t<fim){if(f<L)return{a:e.a,f,v:e.v};return h?{a:e.a+'-hold',f:(f-L)%h.q.length,v:e.v}:{a:e.a,f:L-1,v:e.v}}const E=d.A[e.a+'-end'];if(E){const g=fq(0,fim);if(g<E.q.length)return{a:e.a+'-end',f:g,v:e.v}}}}
  const b=Math.floor(t/BEAT/2+1e-6)*BEAT*2;const id=c=='lm'&&t<(6*16+12)*SM?'idle-arma':'idle',L=d.A[id].q.length;return{a:id,f:Math.min(L-1,Math.max(0,fq(0,b))),v:k0(c)}}
const k0=c=>c=='dom-miolo'?'miolo':c;
let x,cv,CAM={x:1050,y:600,z:.8,sx:0,sy:0,ang:0};
const mundo=(f,g=x)=>{const z=CAM.z;g.setTransform(z,0,0,z,640-z*640-z*(CAM.x-640)*f[0]+CAM.sx,360-z*360-z*(CAM.y-360)*f[1]+CAM.sy)};
const peca=(g,s,q,X,Y,e)=>g.drawImage(TX[s],q.x,q.y,q.w,q.h,X-q.fx*e,Y-q.fy*e,q.w*e,q.h*e);
function props(st,t,z0,z1,alfa={}){for(const p of st.props.slice().sort((a,b)=>a.zIndex-b.zIndex)){if(p.zIndex<z0||p.zIndex>=z1)continue;const al=alfa[p.name]??p.alpha;if(al<=0)continue;mundo(p.scroll);x.globalAlpha=al;x.globalCompositeOperation=p.blend=='add'?'lighter':'source-over';x.imageSmoothingEnabled=!p.isPixel;x.imageSmoothingQuality='medium';
  if(p.animations){const a=p.animations[0],q=quad(p.assetPath,a.prefix);peca(x,p.assetPath,q[Math.floor(t*a.frameRate+1e-6)%q.length],p.position[0],p.position[1],p.scale[0])}else x.drawImage(IM[p.assetPath],p.position[0],p.position[1],IM[p.assetPath].width*p.scale[0],IM[p.assetPath].height*p.scale[1]);x.globalAlpha=1;x.globalCompositeOperation='source-over'}}
let aux;
function boneco(c,pos,t,{tinta=null,ta=1,voz=null,neg=false,P=null,al=1}={}){const d=CH[c];P=P??pose(c,t);const A=d.A[P.a],q=A.q[P.f],X=pos[0]-d.W*d.scale/2,Y=pos[1]-d.H*d.scale;mundo([1,1]);x.imageSmoothingEnabled=!d.isPixel;x.globalAlpha=al;
  if(tinta&&ta>0){aux??=new OffscreenCanvas(1280,720);const g=aux.getContext('2d');g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';g.clearRect(0,0,1280,720);mundo([1,1],g);g.imageSmoothingEnabled=!d.isPixel;peca(g,A.s,q,X,Y,d.scale);g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-atop';g.globalAlpha=ta;g.fillStyle=tinta;g.fillRect(0,0,1280,720);g.globalAlpha=1;x.setTransform(1,0,0,1,0,0);x.drawImage(aux,0,0)}
  else peca(x,A.s,q,X,Y,d.scale);
  if(c=='dom-miolo'&&voz){const s=neg?'silhueta/dom-miolo-neg-'+voz:'characters/dom-miolo-voz-'+voz,o=quad(s,A.pref)[P.f];if(o){mundo([1,1]);x.imageSmoothingEnabled=false;peca(x,s,o,X,Y,d.scale)}}x.globalAlpha=1;return P}
// ---- interface
const VEL=.45*2.5*1000,XN=[84,84+0],TY=30,ESP=112;
function pista(lado,quem,estilo,t,opc={}){const x0=lado?1280-60-4*ESP:60,sr='notas/'+estilo+'-receptores',sn='notas/'+estilo+'-notas';x.setTransform(1,0,0,1,0,0);x.imageSmoothingEnabled=false;x.globalAlpha=opc.al??1;const e=NS[estilo].note.scale,er=NS[estilo].holdNote.scale;
  const ns=[].concat(...quem.map(k=>N[k])).filter(n=>n.t+n.d>t-.3&&n.t<t+1.1);
  for(let l=0;l<4;l++){const cx=x0+l*ESP+52,cy=TY+52;let a='static',f=Math.floor(t*24);const h=ns.filter(n=>n.l==l&&n.t<=t+1e-6&&t<Math.max(n.t+.166,n.t+n.d)).pop();if(h){a='confirm';f=Math.floor((t-h.t)*24+1e-6)}const q=quad(sr,a+LL[l]),s=q[f%q.length];peca(x,sr,s,cx-s.W*e/2,cy-s.H*e/2,e)}
  for(const n of ns){const cx=x0+n.l*ESP+52;if(n.d>0){const a=Math.max(n.t,t),y0=TY+52+(a-t)*VEL,y1=TY+52+(n.t+n.d-t)*VEL,R=IM['r'+estilo],W=R.width/8,H=R.height;if(y1>y0&&y0<740){const hp=H*er,wp=W*er,X=cx-wp/2,corpo=y1-hp;if(corpo>y0){x.save();x.beginPath();x.rect(X,y0,wp,corpo-y0);x.clip();for(let y=corpo-hp;y>y0-hp;y-=hp)x.drawImage(R,n.l*2*W,0,W,H,X,y,wp,hp);x.restore()}const c0=Math.max(0,y0-corpo)/er;x.drawImage(R,(n.l*2+1)*W,c0,W,H-c0,X,corpo+c0*er,wp,hp-c0*er)}}
    if(n.t>t){const y=TY+52+(n.t-t)*VEL,q=quad(sn,'note'+LL[n.l]),s=q[Math.floor(t*24)%q.length];peca(x,sn,s,cx-s.W*e/2,y-s.H*e/2,e)}}x.globalAlpha=1}
function vida(t,v){x.setTransform(1,0,0,1,0,0);const X=340,W=600,Y=656;x.fillStyle='#0b0a10';x.fillRect(X-5,Y-5,W+10,24);x.fillStyle='#d98a2b';x.fillRect(X,Y,W*(1-v),14);x.fillStyle='#8b6cc0';x.fillRect(X+W*(1-v),Y,W*v,14);const b=1+.16*Math.exp(-((t/BEAT)%1)*5),cx=X+W*(1-v);x.imageSmoothingEnabled=false;const ic=(i,l,k,fl)=>{const p='icons/icon-'+i,Q=quad(p,l?'losing':'idle'),q=Q[Math.floor(t*24)%Q.length],e=150*b/Math.max(q.W,q.H);x.save();x.translate(k,Y+7);if(fl)x.scale(-1,1);peca(x,p,q,-q.W*e/2,-q.H*e/2-6,e);x.restore()};ic('dom-miolo',v>.8,cx-62,0);ic('lm',v<.2,cx+62,1)}
// ---- cenas
const foco=(st,c,quem)=>{const p=st.characters[c],d=CH[quem];return[p.position[0]+p.cameraOffsets[0],p.position[1]-d.H*d.scale/2+p.cameraOffsets[1]]};
const vai=(a,b,k)=>a+(b-a)*k,ez=k=>1-Math.pow(1-clamp(k,0,1),3);
function camera(pts,t){let c=pts[0][1];let i=0;for(;i<pts.length&&pts[i][0]<=t;i++);const b=pts[Math.max(0,i-1)],a=pts[Math.max(0,i-2)];const k=ez((t-b[0])/.9);return b===a?b[1]:b[1].map((v,j)=>vai(a[1][j],v,k))}
const batida=t=>Math.exp(-((t/BEAT)%1)*6);
function branco(a){if(a>0){x.setTransform(1,0,0,1,0,0);x.globalAlpha=Math.min(1,a);x.fillStyle='#fff';x.fillRect(0,0,1280,720);x.globalAlpha=1}}
function cenaAbre(t){const D=foco(ST0,'dad','dom-miolo'),L=foco(ST0,'bf','lm'),b=B=>B*16*SM,m=[1050,600];const c=camera([[0,[1330,745,1]],[b(3),[1440,775,1.25]],[b(4),[...m,.75]],[b(8)-2*SM,[...D,.75]]],t);
  const k=[8,12].map(q=>t-b(3)-q*SM).filter(q=>q>=0&&q<.16).pop();CAM={x:c[0],y:c[1],z:c[2]*(1+(t>=b(4)?.02*batida(t):0)),sx:0,sy:0};if(k!=null){CAM.z*=1+.035*(1-k/.16);CAM.sy=5*(1-k/.16)}
  props(ST0,t,0,100);boneco('dom-miolo',ST0.characters.dad.position,t);boneco('lm',ST0.characters.bf.position,t);props(ST0,t,111,999);const ap=clamp((t-b(4))/.4,0,1);if(ap>0){x.globalAlpha=1;if(ap>=1)vida(t,.5);pista(0,['miolo'],'miolo',t,{al:ap});pista(1,['lm'],'lm',t,{al:ap})}
  if(t<b(4)){x.setTransform(1,0,0,1,0,0);const h=70*(1-ez((t-b(4)+.18)/.18));x.fillStyle='#000';x.fillRect(0,0,1280,h);x.fillRect(0,720-h,1280,h);const e=1-clamp(t/.7,0,1);if(e>0){x.globalAlpha=e;x.fillRect(0,0,1280,720);x.globalAlpha=1}}else branco((1-(t-b(4))/.35)*.9)}
function cenaRefrao(t){const D=foco(ST0,'dad','dom-miolo'),L=foco(ST0,'bf','lm'),b=B=>B*16*SM;const c=camera([[b(28),[...D,.75]],[b(32),[...L,.8]],[b(36),[...D,.75]],[b(80),[...D,.75]],[b(84),[...L,.8]]],t);CAM={x:c[0],y:c[1],z:c[2]*(1+.022*batida(t)),sx:0,sy:0};if(t<b(28))CAM={x:D[0],y:D[1],z:.75,sx:0,sy:0};
  props(ST0,t,0,100);const v=pose('dom-miolo',t);boneco('dom-miolo',ST0.characters.dad.position,t,{voz:v.v!='miolo'?v.v:null});boneco('lm',ST0.characters.bf.position,t);props(ST0,t,111,999);vida(t,.5+.05*Math.sin(t*.8));pista(0,['miolo'],'miolo',t);pista(1,['lm'],'lm',t);
  for(const B of[28,36,46,80])if(t>=b(B))branco(1-(t-b(B))/.35)}
function cenaSil(t){const b=B=>B*16*SM,X=[[540,980],[1490,984]];const c=camera([[b(44),[1040,590,.76]],[b(46),[960,565,.76]],[b(48),[1080,590,.8]],[b(50),[960,565,.76]],[b(52),[1080,590,.8]],[b(54),[960,565,.76]],[b(56),[650,560,.8]]],t);CAM={x:c[0],y:c[1],z:c[2]*(1+.03*batida(t)),sx:0,sy:0};
  let neg=false;for(const e of CEN.eventos)if(e.fundo&&e.ms/1000<=t+1e-6)neg=e.fundo=='preto';if(t>=b(58))neg=false;
  x.setTransform(1,0,0,1,0,0);x.fillStyle=neg?'#000':'#fff';x.fillRect(0,0,1280,720);
  const q=quad('silhueta/riscos','riscos');mundo([1,1]);x.imageSmoothingEnabled=false;if(neg)x.filter='invert(1)';peca(x,'silhueta/riscos',q[Math.floor(t*24+1e-6)%12],-350,872,4);x.filter='none';x.imageSmoothingEnabled=true;
  const tin=neg?'#fff':'#000',g=ez((t-b(44))/.4),cz=neg?'#fff':`rgb(${Math.round(150*(1-g))},${Math.round(150*(1-g))},${Math.round(154*(1-g))})`;const P=pose('dom-miolo',t);let v=P.v;if(P.a=='idle'||P.a.endsWith('-end')){v='miolo';if(P.a.endsWith('-end')){P.a='idle';P.f=0}}
  boneco('dom-miolo',X[0],t,{tinta:cz,voz:v,neg:neg&&!P.a.endsWith('-hold'),P});const dir=t<b(48)?'chaz':t<b(52)?'rilley':t<b(56)?'lm':null;if(dir){const sai=t>=b(56)-.2;boneco(dir,X[1],t,{tinta:cz})}
  pista(0,['miolo'],'miolo',t);pista(1,['lm','chaz','rilley'],'lm',t);
  const off=b(59)+9*SM;if(t>=off){const f=Math.floor((t-off)*24+1e-6),k=quad('silhueta/tv-apaga','tv apaga');x.setTransform(1,0,0,1,0,0);if(f<k.length&&t<b(59)+12.5*SM)peca(x,'silhueta/tv-apaga',k[f],0,0,4);else{x.fillStyle='#000';x.fillRect(0,0,1280,720)}}
  if(t<b(46))branco(1-(t-b(44))/.3);else if(t<b(56))for(const B of[46,50,54])if(t>=b(B))branco(0)}
function cenaUrso(t){const b=B=>B*16*SM,D=foco(STE,'dad','urso'),L=foco(STE,'bf','lm'),T0=79*16*SM;const c=camera([[b(60),[D[0]-190,D[1]+20,.98]],[b(78),[(D[0]+L[0])/2,D[1],.8]],[T0,[960,D[1]+10,.8]],[T0+4*SM,[915,D[1]+8,.82]]],t),k=t-T0;CAM={x:c[0],y:c[1],z:c[2],sx:0,sy:0};if(k>=0&&k<.35){const f=Math.floor(k*24),a=26*(1-k/.35);CAM.sx=[a,-a,a*.5][f%3];CAM.sy=[-a*.5,a*.6,a*.3][f%3];CAM.z*=1+.05*(1-k/.35)}
  const lz=t<b(78)?1:.80;let esc=lz;if(k>=0&&k<.09)esc=.12;else if(k>=0)esc=vai(.45,.78,clamp((k-.09)/.5,0,1));
  props(STE,t,0,100);boneco('urso',STE.characters.dad.position,t);if(t>=b(76))boneco('lm',STE.characters.bf.position,t);props(STE,t,111,300);props(STE,t,300,400,{escuro:esc});
  // contraluz do LM para nao sumir no escuro
  if(t>=b(76)&&(k<0||k>=.09)){boneco('lm',STE.characters.bf.position,t,{al:.62*clamp((t-b(77.5))/.5,0,1)})}
  if(k<0)pista(1,['urso'],'lm',t,{al:clamp((t-b(62))/.3+1,0,1)});if(k>=0&&k<.05)branco(.8);}
const SEG=[[0,10,t=>t<8*16*SM?cenaAbre(t):cenaRefrao(t)],[28,36,cenaRefrao],[43,50,(t)=>t<44*16*SM?cenaRefrao(t):cenaSil(t)],[56,60.35,cenaSil],[62,64,cenaUrso],[78,82,(t)=>t<80*16*SM?cenaUrso(t):cenaRefrao(t)]].map(([a,z,f])=>({a:a*16*SM,z:z*16*SM,f}));
const DUR=SEG.reduce((s,q)=>s+q.z-q.a,0);
function quadroPrevia(n){const c=cv??=new OffscreenCanvas(1280,720);x=c.getContext('2d');x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.filter='none';x.fillStyle='#000';x.fillRect(0,0,1280,720);let u=(n+.5)/FPS;for(const s of SEG){if(u<s.z-s.a){s.f(s.a+u);return[c,s.a+u]}u-=s.z-s.a}return[c,-1]}
function noTempo(t){for(const s of SEG)if(t>=s.a&&t<s.z){const c=cv??=new OffscreenCanvas(1280,720);x=c.getContext('2d');x.setTransform(1,0,0,1,0,0);x.fillStyle='#000';x.fillRect(0,0,1280,720);s.f(t);return c}}
