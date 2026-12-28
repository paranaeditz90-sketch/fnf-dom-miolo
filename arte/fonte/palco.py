# JSONs do palco (com paralaxe compensada para a camera no centro C0) + recursos e roteiro da cena de silhuetas
import sys,os,json;sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from PIL import Image;from folha import empacota,le,quadro
T=sys.argv[1];AQ=os.path.dirname(os.path.abspath(__file__));M=AQ+'/../mod/';P=json.load(open(T+'/cen/pos.json'));C0=(1050,600)
def prop(nome,x,y,z,sc=(1,1),scale=1,anim=None,px=False,alpha=1.,blend='',fps=24):
    x=x-(C0[0]-640)*(1-sc[0]);y=y-(C0[1]-360)*(1-sc[1])
    d=dict(name=nome,assetPath='padaria/'+nome,position=[round(x,1),round(y,1)],zIndex=z,scale=[scale,scale],scroll=list(sc),alpha=alpha,isPixel=px,danceEvery=0)
    if blend:d['blend']=blend
    if anim:d['animType']='sparrow';d['animations']=[dict(name='idle',prefix=anim,offsets=[0,0],frameRate=fps,looped=True)];d['startingAnimation']='idle'
    return d
F=(.85,.97);B=(.94,.99);U=(1,1)   # quanto cada camada anda com a camera: quanto menor, mais longe
G=lambda n,z,sc,fps=12:prop(n,*P[n],z,sc,2,n,True,fps=fps)
def props(esc):                                                             # camadas em pixel art: 1 pixel da imagem = 8 do jogo (o tamanho de pixel dos bonecos); so a gosma tem grade menor
    X=lambda n,x,y,z,sc,anim=None,**k:prop(n,x,y,z,sc,8,anim,True,**k)
    l=[X('parede',-200,-100,10,F),X('tv',1688,144,12,F,'tv chuvisco'),X('prateleiras',736,120,14,F),G('gosma-parede',16,F),G('gosma-porta',17,F),X('chao',-200,804,20,U),*([] if esc else [X('parede-acesa',-200,-100,11,F),X('prateleiras-acesa',736,120,15,F),X('chao-acesa',-200,804,21,U),X('balcao-acesa',920,424,31,B)]),X('balcao',920,424,30,B),G('gosma-balcao',32,B),G('riscos-chao',34,U,24),
       X('luz',-200,-100,40,F,blend='add'),G('gosma-poca',50,U),X('feixe',-200,-100,200,U,blend='add'),X('poeira',-152,96,210,(1.05,1),'poeira',blend='add'),X('frente',-352,-152,220,(1.4,1.15)),X('escuro',-352,-152,300,U,alpha=1. if esc else 0.)]
    if esc:l=[p for p in l if p['name'] not in('feixe','luz','tv')]
    return l
ch=lambda x,y,z,c:dict(zIndex=z,position=[x,y],scale=1,cameraOffsets=c,scroll=[1,1])
base=dict(version='1.0.2',name='Padaria do Miolo',cameraZoom=.75,directory='shared',props=props(0),characters=dict(bf=ch(1590,984,110,[-300,-104]),dad=ch(520,980,100,[320,90]),gf=ch(1190,984,90,[0,-60])))
esc=dict(base,name='Padaria do Miolo (apagada, solo do Urso)',props=props(1),characters=dict(base['characters'],dad=ch(690,984,100,[320,-94])))
os.makedirs(M+'data/stages',exist_ok=True);json.dump(base,open(M+'data/stages/padaria.json','w'),indent=2,ensure_ascii=False);json.dump(esc,open(M+'data/stages/padaria-apagada.json','w'),indent=2,ensure_ascii=False)
# ---- silhuetas: riscos do chao (preto no branco, mudam todo quadro), TV apagando, negativo das vozes roubadas
S=M+'images/silhueta/';os.makedirs(S,exist_ok=True);R=[];o=[]
for q in range(12):
    r=np.random.default_rng(1500+q);w,h=700,130;a=np.zeros((h,w,4),np.uint8);bl=np.random.default_rng(77).random((9,2));bl=np.c_[bl[:,0]*w,6+bl[:,1]*(h-60)]       # punhados: centros fixos, tracos novos
    for k in range(330):
        if r.random()<.72:cx,cy=bl[r.integers(9)];x=cx+r.normal()*46;y=cy+r.normal()*9
        else:x,y=r.random()*w,r.random()**.7*h
        x,y=int(x),int(np.clip(y,0,h-3));l=int((6+34*r.random())*(.5+y/h));e=1 if y<h*.55 or r.random()<.7 else 2;x0=max(0,x);x1=min(w,x+l)
        if x1>x0:a[y:y+e,x0:x1]=(8,7,11,255)
    o.append((a,1))
R.append(empacota([('riscos',o)],S+'riscos'))
W,H=320,180;tv=[];yy,xx=np.mgrid[0:H,0:W]
for sy,sx,br in((.55,1.02,1.),(.16,1.02,1.),(.035,1.,1.),(.012,.98,1.),(.012,.6,1.),(.012,.22,1.),(.014,.05,1.),(.010,.015,.7)):       # 1a imagem ja comeca a achatar; fica a linha; a linha vira ponto
    a=np.zeros((H,W,4),np.uint8);a[...,3]=255;dy=np.abs(yy+.5-H/2)/(H*sy/2);dx=np.abs(xx+.5-W/2)/(W*sx/2);n=(dy<=max(1,1.2/(H*sy/2)))&(dx<=1);g=np.clip(1.9-dy,0,1)*np.clip(1.25-dx,0,1)*(.45 if sy<.05 else 0)
    v=np.maximum(n*1.,g)*br;a[...,:3]=(v[...,None]*np.array([255,255,255])).astype(np.uint8);a[n,3]=0 if sy>.1 else 255;tv.append((a,1))
R.append(empacota([('tv apaga',tv)],S+'tv-apaga'))
J=json.load(open(T+'/px/campos/lista.json'))['l'];NO=dict(LEFT='esquerda',DOWN='baixo',UP='cima',RIGHT='direita')
def nega(a):
    b=a.astype(int);mx=b[...,:3].max(-1);mn=b[...,:3].min(-1);cz=(mx-mn<58)|(mx<62);l=(255-b[...,:3].mean(-1))
    o=a.copy();o[cz,:3]=np.where(l[...,None]>120,np.clip(l[...,None]+8,0,255),np.clip(l[...,None]-60,0,255)).astype(np.uint8).repeat(3,-1)[cz] if False else np.repeat(np.where(l>120,np.clip(l+8,0,255),np.clip(l-60,0,255)).astype(np.uint8)[...,None],3,-1)[cz];return o
for d in('miolo','chaz','rilley','lm','urso'):
    if d=='urso':continue
    A=[]
    for n in(['idle'] if d=='miolo' else [])+['sing'+k for k in NO]:
        A.append(('Miolo parado' if n=='idle' else 'Miolo canta '+NO[n[4:]],[(nega(np.array(Image.open(f'{T}/px/q/{d}/{n}_{x["i"]}.png').convert('RGBA'))),x['d']) for x in J if x['n']==n]))
    R.append(empacota(A,S+'dom-miolo-neg-'+d))
for r in R:print(r)
# ---- roteiro: tempos da cena em ms (170 BPM), tirados da partitura v11
sys.path.insert(0,next(p for p in(AQ+'/../../musica/fonte',AQ+'/../../v11') if os.path.exists(p+'/partitura.py')));import partitura as pt
st=60000/170/4;ms=lambda s:round(s*st,1);ev=[dict(ms=ms(44*16),faz='clarao branco; fundo branco; entram as sombras, cinza -> preto em 400 ms')]
for a,z,q,v in((44,46,'direita','chaz'),(46,48,'miolo','chaz'),(48,50,'direita','rilley'),(50,52,'miolo','rilley'),(52,54,'direita','lm'),(54,56,'miolo','lm')):ev.append(dict(ms=ms(a*16),ate=ms(z*16),canta=q,forma=v))
for i in range(8):ev.append(dict(ms=ms((56*4+i)*4),fundo='preto' if i%2==0 else 'branco',pisca=True))
tr={'ril':'rilley'}
for (s,m,d),v in sorted(pt.MI):
    if 56*16<=s<60*16:ev.append(dict(ms=ms(s),forma=tr.get(v,v)))
ev+=[dict(ms=ms(59*16+9),faz='freia e apaga como TV de tubo (silhueta/tv-apaga, 8 quadros)'),dict(ms=ms(59*16+12.5),faz='tudo preto e silencio ate o compasso 60')]
os.makedirs(M+'data/cenas',exist_ok=True);json.dump(dict(nota='roteiro para o script da cena; eventos com pisca=true sao os clarões de tela cheia: basta pular todos eles para desligar (o fundo fica branco)',eventos=sorted(ev,key=lambda e:e['ms'])),open(M+'data/cenas/silhuetas.json','w'),indent=1,ensure_ascii=False)
# ---- linha do tempo de notas para a previa (direcao = desenho melodico; so para a previa, o chart de verdade e outro arquivo)
def faixa(ns):
    ns=sorted(ns);o=[];j=[]
    for k,(s,m,d,v) in enumerate(ns):
        viz=sorted({x[1] for x in ns if abs(x[0]-s)<=24});r=viz.index(m)/max(1,len(viz)-1);l=min(3,int(r*3.999)) if len(viz)>1 else 1
        if o and s-ns[k-1][0]<8 and m!=ns[k-1][1] and o[-1]['l']==l:l=(l+1 if m>ns[k-1][1] else l-1)%4
        o.append(dict(t=s*st/1000,l=l,d=d*st/1000 if d>=4 else 0,f=max(d,1)*st/1000,v=v))
    return o
N=dict(miolo=faixa([(s,m,d,tr.get(v,v)) for (s,m,d),v in pt.MI+pt.FA]),lm=faixa([(s,m,d,'lm') for s,m,d in pt.LM]),chaz=faixa([(s,m,d,'chaz') for s,m,d in pt.CZ]),rilley=faixa([(s,m,d,'rilley') for s,m,d in pt.RI]),urso=faixa([(s,m,d,'urso') for s,m,d in pt.UR]))
json.dump(N,open(T+'/notas.json','w'));print({k:len(v) for k,v in N.items()})
