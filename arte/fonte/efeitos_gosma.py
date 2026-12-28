"""A gosma que toma a padaria na batalha final (compassos 80 a 96), feita com a MESMA funcao do Miolo e do cenario (gosma.infecta).
uso: python3 efeitos_gosma.py   ->  ../mod/images/efeitos/toma.png/.xml
Uma folha so, 8 desenhos em ciclo, 1 texel = 4 px do mundo (o degrau da gosma). 'cNN' = colunas da cortina que desce do teto, 'pNN' = colunas do piso que sobe.
As colunas sao recortes da mesma imagem, entao dividir em pedacos nao gasta memoria: cada uma escorre no proprio tempo e no fim todas se encaixam."""
import numpy as np,os
from PIL import Image
import gosma
from folha import empacota,le,quadro
AQ=os.path.dirname(os.path.abspath(__file__));D=os.path.join(AQ,'../mod/images/efeitos/');N=8
def esfria(c):                                                            # a mesma mistura de cores da gosma do cenario (cenario_gosma.py)
    r=np.random.default_rng(12);o=c.astype(float);B=64
    for y in range(0,c.shape[0],B):
        for x in range(0,c.shape[1],B):
            k=r.random();p=o[y:y+B,x:x+B];R,Gg,Bb=p[...,0].copy(),p[...,1].copy(),p[...,2].copy();q=(R>Bb+50)
            if k<.38:n=np.dstack([Bb*.6,Gg*.55+30,R])
            elif k<.66:n=np.dstack([Bb*.5+20,R*.9,Bb*.5+Gg*.25])
            else:continue
            p[q]=n[q]
    return np.clip(o,0,255).astype(np.uint8)
def roda(S,G,seed,forca,dens,chao=None,ris=2.):                           # S e G a 2 px do mundo por ponto, como no cenario; sai a 4 px do mundo
    col=esfria(np.array(Image.open(AQ+'/colagens/miolo.png').convert('RGB')));h,w=S.shape;Z=np.zeros((h,w));C=np.zeros((h,w,4),np.uint8)
    return [gosma.infecta(C,Z,Z,Z,G,col,q=q,n=N,seed=seed,S=S,forca=forca,dens=dens,chao=chao,ris=ris,seg=2)[0][::2,::2] for q in range(N)]
# ---- cortina: teto, parede, prateleiras, forno e balcao; da cabeca para baixo fica limpo de x=1090 em diante
CX,CY,CW,CH=-256,0,2624,896;SEM=58
def cortina():
    w,h=CW//2,CH//2;S=np.zeros((h,w));r=np.random.default_rng(8)
    px=[-256,0,150,300,420,560,700,800,900,1000,1060,1100,1200,1400,1650,1900,2150,2368];pb=[890,870,800,700,640,590,610,650,640,560,430,320,270,240,225,250,290,330];x=0
    while x<w:
        l=int(r.integers(10,30));mx=CX+2*(x+l/2);b=np.interp(mx,px,pb)+(r.random()-.5)*(70 if mx<1050 else 36);S[:int((b-CY)/2),x:x+l]=1;x+=l
    # rombos: a gosma rasga em lascas deitadas e por ali a luz de tras estoura; mais perto do Miolo (520,430), nenhum perto do teto
    bh=6;y=0
    while y<h:
        x=-int(r.integers(0,12))
        while x<w:
            bw=int(r.choice([8,10,12,16,22,30]));X,Y=CX+2*(x+bw/2),CY+2*(y+bh/2);k=np.exp(-(((X-455)/400)**2+((Y-470)/290)**2)**1.5);v=gosma.ruido2(np.array([X/120.]),np.array([Y/52.]),91)[0]
            if v>.98-.95*k and Y>110:S[y:y+bh,max(0,x):x+bw]=0
            x+=bw
        y+=bh
    xx=CX+2*np.arange(w);G=np.tile(np.interp(xx,[-256,900,1100,2368],[1.,.95,.5,.6]),(h,1))
    return roda(S,G,SEM,1.05,.62)
# ---- piso: na esquerda cobre tudo, na direita so a beirada de baixo, na frente dos pes
PX,PY,PW,PH=-256,928,2624,256
def piso():
    w,h=PW//2,PH//2;S=np.zeros((h,w));r=np.random.default_rng(3);x=0
    while x<w:
        l=int(r.integers(12,34));mx=PX+2*(x+l/2);t=np.interp(mx,[-256,900,1060,1200,2100,2368],[976,980,1050,1078,1074,1040])+(r.random()-.5)*18;S[int((t-PY)/2):,x:x+l]=1;x+=l
    xx=PX+2*np.arange(w);G=np.tile(np.interp(xx,[-256,850,1050,2368],[.8,.6,.26,.30]),(h,1));return roda(S,G,83,1.,.78,ris=4)
def cortes(w,seed,a,b):                                                   # larguras das colunas, em texels
    r=np.random.default_rng(seed);o=[];x=0
    while x<w:
        l=int(r.integers(a,b))
        if w-x-l<a:l=w-x
        o.append((x,l));x+=l
    return o
def folha():
    A,B=cortina(),piso();print(empacota([('c',[(a,1) for a in A]),('p',[(a,1) for a in B])],D+'toma',larg=(1024,2048)));F,o=le(D+'toma');xm=[];n=[]
    for pf,X,cs in(('c',A,cortes(CW//4,21,18,40)),('p',B,cortes(PW//4,22,30,60))):
        n.append(len(cs))
        for i,(x,l) in enumerate(cs):
            yy=np.nonzero(np.any([a[:,x:x+l,3].any(1) for a in X],0))[0];y0,y1=int(yy[0]),int(yy[-1])+1   # so a altura que esta coluna usa: menos ponto vazio para o celular pintar
            for q in range(N):
                _,s=o[f'{pf}{q:04d}'];fx,fy=-s['frameX'],-s['frameY'];a,b=max(x,fx),min(x+l,fx+s['width']);c,d=max(y0,fy),min(y1,fy+s['height'])
                xm.append(f'\t<SubTexture name="{pf}{i:02d}-{q:04d}" x="{s["x"]+a-fx}" y="{s["y"]+c-fy}" width="{b-a}" height="{d-c}" frameX="{-a}" frameY="{-c}" frameWidth="{s["frameWidth"]}" frameHeight="{s["frameHeight"]}"/>')
    open(D+'toma.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<TextureAtlas imagePath="toma.png">\n'+'\n'.join(xm)+'\n</TextureAtlas>\n');print('colunas',n)
    G,o=le(D+'toma')                                                      # confere: as colunas juntas tem que dar exatamente o desenho inteiro
    for pf,X,k in(('c',A,n[0]),('p',B,n[1])):
        for q in range(N):
            j=np.zeros_like(X[q])
            for i in range(k):m=quadro(o[f'{pf}{i:02d}-{q:04d}']);j=np.where(m[...,3:]>0,m,j)
            z=X[q].copy();z[z[...,3]==0]=0;assert (j==z).all(),(pf,q)
    print('colunas conferidas')
if __name__=='__main__':folha()
