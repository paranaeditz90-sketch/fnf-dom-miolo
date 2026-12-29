"""Capa do disco no Freeplay (262x262) e o titulo animado que vai por cima dela.
1 pixel do desenho = 2 px. A gosma e a mesma do jogo (gosma.infecta), so que fechando em roda em volta dos tres rostos."""
import os,sys,json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
import gosma
from capa_rostos import Tela,rilley,lm,chaz,rgba
from efeitos_gosma import esfria
AQ=os.path.dirname(os.path.abspath(__file__));MOD=os.path.join(AQ,'../mod');N=131;CX,CY,R=65.5,63.,57.
yy,xx=np.mgrid[0:N,0:N];BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.;by=np.tile(BAY,(N//4+1,N//4+1))[:N,:N]
def degrau(v,n):return np.clip(np.floor(v*n+by)/n,0,1)               # degraus com pontilhado, como a luz do cenario
def fundo():
    a=Image.new('RGBA',(325,200));p=Image.open(f'{MOD}/images/padaria/parede-acesa.png').convert('RGBA');a.paste(p,(0,0));q=Image.open(f'{MOD}/images/padaria/prateleiras-acesa.png').convert('RGBA');a.alpha_composite(q,(117,27))
    b=np.array(a.crop((112,2,112+N,2+N)).convert('RGB')).astype(float)
    d=np.hypot((xx-66)/62.,(yy-40)/54.);luz=degrau(np.clip(1.15-d,0,1),6)[...,None]
    return np.clip(b*(.45+.75*luz)+np.array((150,78,24))*luz**1.5*.85,0,255)
def gente():
    t=Tela(N,N);rilley(t,27,68,.92,-2,.8);lm(t,66,61,.98,0,.62);chaz(t,117,57,1.06,2,.62);return rgba(t)
def ilumina(c,d):
    """luz quente por tras (contorno de cima) e fria da gosma pela frente e de baixo"""
    o=c[...,:3].astype(float)
    for i,q in((1,(255,150,70)),(2,(255,176,84)),(3,(255,150,70))):
        m=d==i;fora=~m;cima=nd.shift(fora.astype(int),(1,0),order=0,cval=1)>0;esq=nd.shift(fora.astype(int),(0,1),order=0,cval=1)>0;dirr=nd.shift(fora.astype(int),(0,-1),order=0,cval=1)>0
        livre=nd.binary_dilation(fora&(d<i),iterations=1);f=m&cima&livre&(yy<62);o[f]=np.array(q)*(.95 if i==2 else .75)
        f=m&(esq|dirr)&~cima&livre&(yy<48);o[f]=o[f]*.45+np.array(q)*.4
        # sombra que um faz no outro
        if i>1:
            s=nd.shift(nd.binary_dilation(m,iterations=1).astype(int),(1,-3),order=0)>0;s&=(d<i)&(d>0);o[s]*=.62
    esc=degrau(np.clip((yy-78)/40.,0,1)*.75,5)[...,None];return o*(1-esc)+np.array((8,8,18))*esc
def aro(q,n,seed=77,folga=0.,tam=2*N,m=0):
    """gosma em roda: S = tudo fora do circulo (com degraus), a borda ferve para dentro"""
    H=tam+2*m;Y,X=np.mgrid[0:H,0:H];X=(X-m)/2.;Y=(Y-m)/2.;a=np.arctan2(Y-CY,X-CX);r=np.hypot(X-CX,Y-CY)
    rr=R+folga+3.4*np.sin(a*5+1)+2.6*np.sin(a*9+2.2)+1.6*np.sin(a*14);S=(r>rr).astype(float)
    if m:S*=((X>-1)&(X<N+1)&(Y>-1)&(Y<N+1))
    Z=np.zeros((H,H));C=np.zeros((H,H,4),np.uint8);col=esfria(np.array(Image.open(AQ+'/colagens/miolo.png').convert('RGB')))
    return gosma.infecta(C,Z,Z,Z,np.ones((H,H))*.62,col,q=q,n=n,seed=seed,S=S,forca=.62,dens=1.25,ris=3,seg=1)[0]
def base():
    f=fundo();c,d=gente();g=ilumina(c,d);m=d>0;f[m]=g[m]
    r=np.hypot(xx-CX,yy-CY);v=degrau(np.clip((r-(R-22))/26.,0,1),6)[...,None];f=f*(1-.8*v)+np.array((6,5,12))*.8*v;return np.repeat(np.repeat(np.clip(f,0,255).astype(np.uint8),2,0),2,1)
if __name__=='__main__':
    b=base();Image.fromarray(b).resize((1048,1048),0).save(sys.argv[1]+'base.png');a=aro(0,8);print(a.shape,a[...,3].mean()/255);m=a[...,3:]>0;o=np.where(m,a[...,:3],b);Image.fromarray(o).save(sys.argv[1]+'capa.png');Image.fromarray(o).resize((1048,1048),0).save(sys.argv[1]+'capa4.png')
