"""Padaria na hora da briga: as MESMAS camadas do cenario, repintadas com luz de verdade (referencia: o mod do Bob Esponja que o dono mandou).
Tres luzes: o clarao atras do Miolo (forte, quente), a boca do forno (laranja) e a TV (fria). Cada objeto joga sombra para longe do clarao e ganha um fio dourado do lado da luz.
Tudo assado na imagem, em degraus com reticula 4x4: no jogo custa o mesmo que o cenario de sempre.
uso: python3 cenario_luz.py  ->  ../mod/images/padaria/{parede,prateleiras,balcao,chao}-acesa.png"""
import numpy as np,os
from PIL import Image
from scipy import ndimage as nd
AQ=os.path.dirname(os.path.abspath(__file__));D=AQ+'/../mod/images/padaria/';E=8
B4=(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])+.5)/16
POS=dict(parede=(-200,-100),prateleiras=(736,120),balcao=(920,424),chao=(-200,804))          # onde a camada aparece com a camera no centro
CL=np.array([450.,400.]);FO=np.array([1464.,440.]);TV=np.array([1810.,270.])                      # clarao, forno, tv (mundo)
AMB=np.array([.33,.30,.43]);CC=np.array([1.12,.76,.44]);CF=np.array([1.35,.56,.20]);CT=np.array([.30,.52,.72])
def grade(a,x0,y0):h,w=a.shape[:2];yy,xx=np.mgrid[0:h,0:w];return x0+(xx+.5)*E,y0+(yy+.5)*E
def deg(v,n,mole=.8):h,w=v.shape;b=np.tile(B4,(h//4+1,w//4+1))[:h,:w];q=v*n;f=np.floor(q);return np.clip(f+(q-f>.5+(b-.5)*mole),0,None)/n
def luzes(X,Y,sombra,chao=False):
    k=1. if not chao else .55                                                                      # no chao a luz se espalha deitada
    d=np.hypot(X-CL[0],(Y-CL[1])*k);c=np.clip(1.22-d/1240,0,1)**1.2*1.1
    raio=np.arctan2((Y-CL[1]),X-CL[0]);c=c*(1+.13*np.sin(raio*17+.6)+.07*np.sin(raio*41))          # raios
    f=np.clip(1-np.hypot(X-FO[0],(Y-FO[1])*(.75 if not chao else .5))/430,0,1)**1.4;t=np.clip(1-np.hypot(X-TV[0],Y-TV[1])/330,0,1)**1.5*.8
    c=c*(1-.82*sombra);return deg(np.clip(c,0,1.2),9),deg(f,6),deg(t,5)
def fio(a,vazio_conta=True):                                                                       # beirada virada para a luz: pixel cujo vizinho da esquerda (ou de cima) e contorno/vazio
    o=a[...,3]>0;l=a[...,:3].astype(float)@[.3,.59,.11];esc=(l<44)|~o;ch=o&~esc;e=np.zeros(o.shape,bool);e[:,1:]=ch[:,1:]&esc[:,:-1];c=np.zeros(o.shape,bool);c[1:]=ch[1:]&esc[:-1];b=np.zeros(o.shape,bool)
    if vazio_conta:b[:,1:]=(o&esc)[:,1:]&~o[:,:-1]                                                  # o proprio contorno, na silhueta da peca
    return e,c,b
def sat(a,k):l=(a@[.3,.59,.11])[...,None];return l+(a-l)*k
def pinta(nome,sombra,forca=1.,chao=False,extra=None):
    a=np.array(Image.open(D+nome+'.png').convert('RGBA'));X,Y=grade(a,*POS[nome]);o=a[...,3]>0;s=sombra(X,Y);c,f,t=luzes(X,Y,s,chao)
    b=a[...,:3].astype(float);b=sat(b,1.12)*(.9);L=AMB+c[...,None]*CC*forca+f[...,None]*CF+t[...,None]*CT;r=b*L
    r=255*(1-np.exp(-r/255*1.25))/(1-np.exp(-1.25))                                                 # segura o estouro: claro satura para creme, nao para branco chapado
    if not chao:
        e,g,z=fio(a);fo=np.array([255,206,112.]);fr=np.array([255,126,44.])
        k=np.clip(c*1.15,0,1);r=np.where(e[...,None],r+(fo-r)*(k*.85)[...,None],r);r=np.where((g&~e)[...,None],r+(fo-r)*(k*.35)[...,None],r)
        r=np.where((z&(c>.12))[...,None],np.array([255,190,96.])*np.clip(k*1.2+.25,0,1)[...,None],r)
        k=np.clip(f*1.1,0,1);r=np.where(g[...,None],r+(fr-r)*(k*.45)[...,None],r)
    if extra:r=extra(r,X,Y,c,f,t,s,a)
    a[...,:3]=np.clip(r,0,255);a[~o]=0;Image.fromarray(a).save(D+nome+'-acesa.png',optimize=True);return a
def mascara(nome):a=np.array(Image.open(D+nome+'.png').convert('RGBA'))[...,3]>0;return a
def projeta(lista,alc,desce):                                                                      # sombra que as pecas jogam na parede: a silhueta arrastada para longe do clarao
    x0,y0=POS['parede'];h,w=117,325;M=np.zeros((h,w),bool)
    for m,(x,y) in lista:
        i,j=int(round((x-x0)/E)),int(round((y-y0)/E));H,W=m.shape;Z=np.zeros((h,w),bool);H2=min(H,h-j);W2=min(W,w-i);Z[j:j+H2,i:i+W2]=m[:H2,:W2]
        cx=x+W*4;cy=y+H*4;v=np.array([cx,cy])-CL;v=v/np.abs(v).max()
        for k in range(1,alc+1):
            dx,dy=int(round(v[0]*k)),int(round(v[1]*k*.6+desce*k));q=np.zeros_like(Z);q[max(0,dy):h+min(0,dy),max(0,dx):w+min(0,dx)]=Z[max(0,-dy):h-max(0,dy),max(0,-dx):w-max(0,dx)];M|=q
    return M
def forno_m():                                                                                    # o forno e desenhado na propria parede: silhueta dele, para jogar sombra tambem
    m=np.zeros((117,325),bool);m[12:75,182:233]=1;m[0:12,200:215]=1;m[12:19,182:188]=0;m[12:19,227:233]=0;return m
def principal():
    P=mascara('prateleiras');Bc=mascara('balcao');SP=projeta([(P,POS['prateleiras'])],9,.25);SF=projeta([(forno_m(),POS['parede'])],16,.12);SV=projeta([(forno_m()*0,POS['parede'])],1,0)
    # moldura da vitrine e letreiro: sombra curta
    W=np.zeros((117,325),bool);W[30:81,55:109]=1;SJ=projeta([(W,POS['parede'])],4,.3);Q=np.zeros((117,325),bool);Q[30:64,274:316]=1;SQ=projeta([(Q,POS['parede'])],5,.3);BB=projeta([(Bc,POS['balcao'])],10,.0)
    S=(SP|SF&~forno_m()|SJ&~W|SQ&~Q|BB).astype(float);S=np.maximum(S,nd.uniform_filter(S,3)*.55)
    def para(x,y):i=((x+200)//E).astype(int);j=((y+100)//E).astype(int);return S[np.clip(j,0,116),np.clip(i,0,324)]
    # teto escurece para a borda, para fechar o quadro
    def teto(r,X,Y,c,f,t,s,a):k=deg(np.clip((60-Y)/190,0,1)*.6+np.clip((X-1700)/900,0,1)*.45,6);r=r*(1-k[...,None]);return r
    pinta('parede',para,.92,extra=teto)
    pinta('prateleiras',lambda x,y:np.where(y>470,.45,.16)*1.,.72)
    def bal(r,X,Y,c,f,t,s,a):
        # tampo pega a luz de raspao; a frente fica na sombra, com o clarao subindo do chao e a vitrine acesa por dentro
        tampo=(Y>528)&(Y<560);r=np.where(tampo[...,None]&(a[...,3:]>0),r+(np.array([255,214,140.])-r)*(np.clip(c*1.3+f*.6,0,1)*.6)[...,None],r)
        vi=(Y>560)&(Y<712)&(X>960)&(X<2140);r=np.where(vi[...,None],np.maximum(r,a[...,:3]*np.array([.80,.66,.44])),r);baixo=Y>=712;k=deg(np.clip((Y-712)/190,0,1)*.5+.12,5);r=np.where(baixo[...,None],r*(1-k[...,None]),r);return r
    pinta('balcao',lambda x,y:np.where(y>712,.35,.1)*1.,.95,extra=bal)
    def piso(r,X,Y,c,f,t,s,a):
        k=np.zeros(X.shape)
        for x0,x1 in((-128,16),(40,184),(284,464),(480,652)):                                       # porta e vitrine deitadas no piso, com a cruz dos caixilhos
            v=(Y-812)/456;e=(X-CL[0])/(1+v*1.5)+CL[0];k=np.maximum(k,((e>x0)&(e<x1)&(v>.06)&(v<.98))*(1-.62*v)*(1-.8*s))
        k=deg(np.clip(k,0,1),6);r=r+(np.array([255,226,150.])-r)*(k*.42)[...,None]
        # brilho do forno molhado no piso, mais comprido que largo
        g=np.clip(1-np.hypot((X-1470)/330,(Y-900)/330),0,1);g=deg(g*(.75+.25*np.sin(Y/9.)),5);r=r+np.array([120,46,12.])*(g*.8)[...,None]
        # linha clara na beirada de cima de cada peca que esta na luz
        l=a[...,:3].astype(float)@[.3,.59,.11];bo=np.zeros(l.shape,bool);bo[1:]=(l[:-1]-l[1:]>12);r=np.where((bo&(c>.3))[...,None],r*1.18,r)
        fim=deg(np.clip((Y-1090)/200,0,1)*.65+np.clip((X-1750)/900,0,1)*.4,6);return r*(1-fim[...,None])
    def somb_chao(x,y):                                                                            # balcao: sombra em leque para a frente e para a direita
        v=(y-872)/396;m=(y>868)&(x>960+v*420)&(x<2300+v*900)&(v<.50+.12*np.sin(x/90));return np.where(m,.95,np.where(y<872,.55,0.))
    pinta('chao',somb_chao,1.05,True,piso)
if __name__=='__main__':
    principal();print('cenario aceso')
