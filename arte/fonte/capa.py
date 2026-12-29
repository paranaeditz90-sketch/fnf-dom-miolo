"""Capa do disco no Freeplay (262x262) e o titulo animado que vai por cima dela.
Os rostos (capa/*.png) sao do LM, feitos por IA a partir dos sprites do mod; aqui eles ja estao no tamanho real do pixel, limpos e olhando para a frente.
1 pixel dos rostos = 4 px da capa. A gosma e a mesma do jogo (gosma.infecta), so que fechando em roda em volta dos tres."""
import os,sys,json,numpy as np
from PIL import Image
from scipy import ndimage as nd
import gosma
from efeitos_gosma import esfria
AQ=os.path.dirname(os.path.abspath(__file__));MOD=os.path.join(AQ,'../mod');K=4;T=262;N=66;CX,CY,R=32.5,31.,29.
yy,xx=np.mgrid[0:N,0:N];BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.;by=np.tile(BAY,(N//4+1,N//4+1))[:N,:N]
# (desenho, x, y, luz de tras): na ordem do poster, cada um cobre um pedaco de quem esta a esquerda
GENTE=[('rilley',-1,15,(255,140,64)),('lm',13,10,(255,178,88)),('chaz',43,8,(255,160,84))]
def degrau(v,n):return np.clip(np.floor(v*n+by)/n,0,1)
def fundo():
    a=Image.new('RGBA',(325,200));a.paste(Image.open(f'{MOD}/images/padaria/parede-acesa.png').convert('RGBA'),(0,0));a.alpha_composite(Image.open(f'{MOD}/images/padaria/prateleiras-acesa.png').convert('RGBA'),(117,27))
    b=np.array(a.crop((151,20,151+N,20+N)).convert('RGB')).astype(float);d=np.hypot((xx-33)/34.,(yy-16)/30.);luz=degrau(np.clip(1.2-d,0,1),6)[...,None]
    return np.clip((b*(.5+.7*luz)+np.array((150,78,24))*luz**1.5*.8)*np.clip(1.25-np.maximum(yy-24,0)/16.,.12,1)[...,None],0,255)
def base():
    f=fundo();dono=np.zeros((N,N),int)
    for i,(n,x,y,q) in enumerate(GENTE,1):
        s=np.array(Image.open(f'{AQ}/capa/{n}.png')).astype(int);c=np.zeros((N,N,4),int);h,w=s.shape[:2];x0,x1,y1=max(0,x),min(N,x+w),min(N,y+h);c[y:y1,x0:x1]=s[:y1-y,x0-x:x1-x];m=c[...,3]>0;o=c[...,:3].astype(float)
        if i>1:                                                            # sombra em quem esta atras
            for dx,dy,k in((-1,1,.5),(-2,2,.72)):
                z=nd.shift(m.astype(int),(dy,dx),order=0)>0;z&=~m&(dono>0);f[z]*=k
        fora=~m;cima=nd.shift(fora.astype(int),(1,0),order=0,cval=1)>0;esq=nd.shift(fora.astype(int),(0,1),order=0,cval=1)>0;dirr=nd.shift(fora.astype(int),(0,-1),order=0,cval=1)>0
        a=m&cima&(yy<30);o[a]=np.array(q)*.92;a=m&(esq|dirr)&~cima&(yy<24);o[a]=o[a]*.5+np.array(q)*.38          # forno por tras: fio de luz no contorno, como no jogo
        f[m]=o[m];dono[m]=i
    faixa=lambda v,n:np.floor(np.clip(v,0,1)*n+.5)/n                         # nos rostos a sombra vai em faixas lisas; pontilhado so no fundo
    g=dono>0;v=(yy-44)/20.;esc=np.where(g,faixa(v,5),degrau(np.clip(v,0,1),5))[...,None]*.7;f=f*(1-esc)+np.array((8,8,18))*esc
    v=(np.hypot(xx-CX,yy-CY)-(R-6))/9.;v=np.where(g,faixa(v,4)*.5,degrau(np.clip(v,0,1),4)*.75)[...,None];f=f*(1-v)+np.array((6,5,12))*v
    return np.repeat(np.repeat(np.clip(f,0,255).astype(np.uint8),K,0),K,1)[:T,:T]
COL=esfria(np.array(Image.open(AQ+'/colagens/miolo.png').convert('RGB')))
M=26;H=T+2*M;UX,UY=np.meshgrid((np.arange(H)-M+.5)/K,(np.arange(H)-M+.5)/K);ANG=np.arctan2(UY-CY,UX-CX);RAIO=np.hypot(UX-CX,UY-CY);DENTRO=(UX>0)&(UX<T/K)&(UY>0)&(UY<T/K)
def aro(q,n,folga=0.,forca=.6,seed=77):
    """gosma em roda (com M px de sobra em volta): solida fora do circulo; a borda ferve para dentro e, embaixo e dos lados, escorre para fora da capa"""
    rr=R+folga+.9*np.sin(ANG*5+1)+.8*np.sin(ANG*9+2.2)+.5*np.sin(ANG*14);S=((RAIO>rr)&DENTRO).astype(float)
    G=np.where(DENTRO,.07+.55*np.abs(np.sin(ANG))**1.5,np.where(UY>T/K,.75,np.clip((UY-14)/40.,0,1)*.5));Z=np.zeros((H,H));C=np.zeros((H,H,4),np.uint8)       # dos lados ferve pouco: respeita os olhos
    return gosma.infecta(C,Z,Z,Z,G,COL,q=q,n=n,seed=seed,S=S,forca=forca,dens=1.5,ris=3,seg=1)[0]
# ---- nome: letras no mesmo pixel dos rostos; o "O" e o LED girando (homenagem ao letreiro de Detroit: Become Human)
LE=dict(R='11110 11011 11011 11110 11110 11011 11011',E='11111 11000 11000 11110 11000 11000 11111',A='01110 11011 11011 11111 11011 11011 11011',S='01111 11000 11000 01110 00011 00011 11110',N='11011 11011 11111 11111 11111 11011 11011',I='11 11 11 11 11 11 11',G='01111 11000 11000 11011 11011 11011 01111')
def nome(q,n):
    P='REASONING';w=sum(28 if c=='O' else len(LE[c].split()[0])*K for c in P)+K*(len(P)-1);h=7*K;m=np.zeros((h,w),bool);x=0
    for c in P:
        if c=='O':ox=x+14;x+=28+K;continue
        b=np.array([[int(v) for v in l] for l in LE[c].split()],bool);b=np.repeat(np.repeat(b,K,0),K,1);m[:,x:x+b.shape[1]]=b;x+=b.shape[1]+K
    o=np.zeros((H,H,4),np.uint8);y0,x0=M+221,M+(T-w)//2;r=np.random.default_rng(900+q)
    def bota(mk,dx,c):
        ys,xs=np.nonzero(mk);o[y0+ys,x0+xs+dx]=c
    torto=np.zeros(h,int)
    if q in(4,5):                                                             # erro de TV: uma ou duas fatias escorregam
        for _ in range(2):a=int(r.integers(0,6))*4;torto[a:a+int(r.integers(1,3))*4]=int(r.choice([-6,-4,4,6]))
    ys,xs=np.nonzero(m);X=x0+xs+torto[ys];Y=y0+ys;cheio=np.zeros((H,H),bool);cheio[Y,X]=True
    yy2,xx2=np.mgrid[0:H,0:H];d=np.hypot((xx2//2*2+1)-(x0+ox),(yy2//2*2+1)-(y0+14));an=np.arctan2(yy2//2*2+1-(y0+14),xx2//2*2+1-(x0+ox));anel=(d<14.2)&(d>7.6);disco=d<14.2
    o[nd.binary_dilation(cheio|disco,np.ones((3,3)),iterations=4)]=(7,6,12,255)
    if q in(4,5):
        o[Y,np.clip(X-4,0,H-1)]=(255,40,60,255);o[Y,np.clip(X+4,0,H-1)]=(30,220,255,255)
    o[cheio]=(246,244,250,255);o[cheio&((yy2-y0)>=20)]=(204,200,222,255)
    v=(an/(2*np.pi)-q/n)%1.;v2=np.minimum(v,1-v);o[anel]=(22,92,176,255);o[anel&(v2<.36)]=(44,160,250,255);o[anel&(v2<.16)]=(170,236,255,255);return o
# ---- a capa aparece torta no Freeplay: esta e a conta medida no jogo (tela 1280x720), da capa para a tela
MT=np.array([[.9833,-.1781,967.743],[.1784,.9834,252.674]]);TX,TY=925,500                                                                                # TX,TY: onde o jogo poe o titulo
c=np.array([(-M,-M),(T+M,-M),(-M,T+M),(T+M,T+M)],float);c=c@MT[:,:2].T+MT[:,2];X0,Y0=np.floor(c.min(0)).astype(int);X1,Y1=np.ceil(c.max(0)).astype(int)
def entorta(im,desce=0,ss=4):
    f=(np.arange(ss)+.5)/ss;x=(np.arange(X0,X1)[:,None]+f).ravel();y=(np.arange(Y0,Y1)[:,None]+f).ravel()-desce;X,Y=np.meshgrid(x,y);I=np.linalg.inv(MT[:,:2]);a,b=X-MT[0,2],Y-MT[1,2]
    u=np.floor(I[0,0]*a+I[0,1]*b).astype(int)+M;v=np.floor(I[1,0]*a+I[1,1]*b).astype(int)+M;ok=(u>=0)&(v>=0)&(u<H)&(v<H);p=np.zeros(X.shape+(4,));p[ok]=im[v[ok],u[ok]];p[...,:3]*=p[...,3:]/255.
    p=p.reshape(Y1-Y0,ss,X1-X0,ss,4).mean((1,3));al=p[...,3:];p[...,:3]=np.where(al>0,p[...,:3]*255/np.maximum(al,1),0);p=np.clip(np.round(p),0,255).astype(np.uint8);p[p[...,3]<6]=0;return p
ESTRELA=M+20                                                               # daqui para cima ficam as estrelas de dificuldade: a folha animada nao passa por cima delas
OLHOS=[(6,34,14,41),(24,30,43,37),(50,25,59,32)]                          # em volta dos olhos de cada um (pixels dos rostos): com a capa aberta a gosma nao encosta
def limpa_olhos(a,m=0):
    for x0,y0,x1,y1 in OLHOS:a[m+y0*K:m+y1*K,m+x0*K:m+x1*K]=0
    return a
def camada(q,n,folga=0.,forca=.6,letra=True):
    a=aro(q,n,folga,forca)
    if folga>-3:limpa_olhos(a,M)
    if letra:b=nome(q,n);m=b[...,3]>0;a[m]=b[m]
    a[:ESTRELA]=0;return a
def capa():                                                                # a arte parada: a gosma dela fica um pouco atras da animada
    b=base();a=limpa_olhos(aro(0,N1,.7)[M:M+T,M:M+T].copy());return np.where(a[...,3:]>0,a[...,:3],b)
N1=12
def folha():
    par=[(entorta(camada(q,N1)),2) for q in range(N1)]                      # 12 desenhos por segundo, em ciclo
    ab=[(-25,.5,8,0),(-22,.7,8,0),(-16,.9,0,1),(-10,.9,0,1),(-5,.8,0,1),(-2,.7,0,1)];ent=[(entorta(camada((q-6)%N1,N1,f,k,l),d),1 if q<2 else 2) for q,(f,k,d,l) in enumerate(ab)]   # ao escolher a musica: a gosma cobre tudo e abre feito iris
    return [('switch',ent),('idle',par)]
if __name__=='__main__':
    from folha import empacota
    D=MOD+'/images/capa/';os.makedirs(D,exist_ok=True);Image.fromarray(capa()).save(D+'dom-miolo.png',optimize=True);f=folha();empacota(f,D+'dom-miolo-text');json.dump(dict(version='1.0.0',name='Dom Miolo',artists=['LM'],albumArtAsset='freeplay/albumRoll/dom-miolo',albumTitleAsset='freeplay/albumRoll/dom-miolo-text',albumTitleOffsets=[int(X0-TX),int(Y0-TY)],albumOSTName='DOM MIOLO'),open(MOD+'/data/capa.json','w'),indent=1);print('capa',Image.open(D+'dom-miolo-text.png').size)
    if len(sys.argv)>1:                                                    # amostra: como fica na tela
        b=np.zeros((H,H,4),np.uint8);b[M:M+T,M:M+T,:3]=capa();b[M:M+T,M:M+T,3]=255;b=entorta(b);qs=[]
        for im,_ in [f[0][1][i] for i in(0,2,4)]+[f[1][1][i] for i in(0,4,8)]:
            z=np.zeros(b.shape[:2]+(3,))+np.array((30,20,70));
            for p in(b,im):al=p[...,3:]/255.;z=z*(1-al)+p[...,:3]*al
            qs.append(z.astype(np.uint8))
        i=Image.fromarray(np.concatenate([np.concatenate(qs[:3],1),np.concatenate(qs[3:],1)]));i.resize((i.width*2,i.height*2),0).save(sys.argv[1]);print(i.size)
