"""Barra de vida: reta, de borda preta. O lado do LM e cor chapada (pintada no jogo), o do Miolo e creme manchado com a mesma gosma do corpo dele, pingando.
uso: python3 barra.py [previa.png]   ->  ../mod/images/barra/{base.png, gosma.png, gosma.xml}
1 px de arte = 3 px na tela (igual aos icones). 'gosma' = lado do Miolo na barra inteira (o jogo corta na vida), 'borda' = a frente que come o lado do LM.
16 desenhos = 2 batidas: o jogo escolhe o desenho pela musica, no mesmo balanco do corpo do Miolo."""
import numpy as np,sys,os
from multiprocessing import Pool
from PIL import Image
import gosma
from folha import empacota
W,H=214,17;B=2                                                              # B = borda preta
ME,MC,MB=12,12,21                                                           # sobra em px de arte: lados, em cima, embaixo (para pingar)
N=16;MEIO=34                                                                # desenhos; meia largura da folha 'borda'
PRETO=(9,8,13);CREME=[(255,250,230),(247,236,204),(241,223,178),(214,186,138)]
def trilho(cores):
    o=np.zeros((H,W,4),np.uint8);o[...,3]=255;o[...,:3]=PRETO
    for y in range(B,H-B):
        t=(y-B)/(H-2*B-1);o[y,B:W-B,:3]=cores[0 if y==B else 1 if t<.5 else 2 if t<.88 else 3]
    for y in range(B,H-B):                                                  # troca de tom em xadrez, sem degrade liso
        if .38<(y-B)/(H-2*B-1)<.5:o[y,B+y%2:W-B:2,:3]=cores[2]
    for a in((0,0),(0,-1),(-1,0),(-1,-1)):o[a]=0                            # canto cortado
    return o
CINZA=[(255,255,255),(236,236,236),(205,205,205),(158,158,158)]
r=np.random.default_rng(12);MAN=[];x=4.
while x<W-2:                                                                # manchas saindo da borda de cima e da de baixo, como na referencia
    c=len(MAN)%2;MAN.append((x,H-1. if c==0 else 0.,r.uniform(6,12) if c==0 else r.uniform(3.5,7),r.uniform(5,8.5) if c==0 else r.uniform(3.5,6),r.random()*6.28));x+=r.uniform(9,17)
PTS=[(r.uniform(4,W-4),r.uniform(5,H-5),r.uniform(.8,1.7)) for _ in range(26)]
def campo(xs,ys,q):                                                         # onde tem gosma no creme (0..1, passa de .5 = tomado)
    f=2*np.pi*q/N;I=np.zeros_like(xs)
    for cx,cy,rx,ry,p in MAN:I=np.maximum(I,1-.5*(((xs-cx-.6*np.sin(ys*.7+p))/(rx*(1+.08*np.sin(f+p))))**2+((ys-cy)/(ry*(1+.14*np.sin(f+p))))**2))
    for cx,cy,s in PTS:I=np.maximum(I,1-.5*((xs-cx)**2+(ys-cy)**2)/s**2)
    return np.clip(I,0,1)
def quadro(q):
    p=trilho(CREME);c=np.zeros((H+MC+MB,W+2*ME,4),np.uint8);c[MC:MC+H,ME:ME+W]=p;C=np.repeat(np.repeat(c,6,0),6,1);h,w=C.shape[:2];A=C[...,3]>0;ys,xs=np.mgrid[0:h,0:w]/6.
    col=np.array(Image.open('colagens/miolo.png').convert('RGB'));z=np.zeros((h,w));I=campo(xs-ME,ys-MC,q)*A
    baixo=np.zeros_like(I);
    for cx,cy,rx,ry,_ in MAN:baixo=np.maximum(baixo,np.clip(1.5-np.abs(xs-ME-cx)/rx,0,1)*(1. if cy>0 else .3))
    a,_=gosma.infecta(C,I,z,z,baixo*A,col,q=q,n=N,seed=41,forca=1.5);a=a[::2,::2]
    L=np.repeat(np.repeat(campo(*np.meshgrid(np.arange(0,w/6.,2)+1-ME,np.arange(0,h/6.,2)+1-MC),q)<.30,6,0),6,1)[:a.shape[0],:a.shape[1]];K=C[::2,::2];L&=(K[...,3]>0)&(K[...,:3]!=PRETO).any(-1);a=a.copy();a[L]=K[L]        # longe das manchas o creme fica limpo
    pt=trilho(CINZA);c[MC:MC+H,ME:ME+W]=pt;C=np.repeat(np.repeat(c,6,0),6,1);m=(W+2*ME)/2;k=slice(int((m-MEIO)*6),int((m+MEIO)*6))
    fr=m+2.6*np.sin(ys*.9+q*np.pi/8)+1.6*np.sin(ys*1.9+1-q*np.pi/8);I=np.clip(.5+(fr-xs)/9.,0,1)*A;G=np.clip((fr+8-xs)/8.,0,1)*A
    b,_=gosma.infecta(C[:,k],I[:,k],z[:,k],z[:,k],G[:,k],col,q=q,n=N,seed=43,forca=.8);b=b[::2,::2].copy();b[(b==C[:,k][::2,::2]).all(-1)]=0
    X=np.arange(b.shape[1])/3.;ruim=np.repeat(gosma.ruido1(np.arange(b.shape[0]//6+1)*1.7,77),6)[:b.shape[0]]*9            # atras da frente a gosma acaba em dentes, para o creme aparecer
    b[X[None,:]<(MEIO-17+ruim[:,None])]=0;return a,b
if __name__=='__main__':
    os.makedirs('../mod/images/barra',exist_ok=True);base=trilho(CINZA);Image.fromarray(base).save('../mod/images/barra/base.png',optimize=True)
    with Pool(3) as P:Q=P.map(quadro,range(N))
    print(empacota([('gosma',[(a,2) for a,_ in Q]),('borda',[(b,2) for _,b in Q])],'../mod/images/barra/gosma'))
    if len(sys.argv)>1:
        L=(W+2*ME)*3;a=(H+MC+MB)*3;v=Image.new('RGB',(L+40,(a+10)*4),(74,60,66))
        for j,(vida,q,cor) in enumerate(((.5,0,(176,138,206)),(.85,5,(60,72,236)),(.15,9,(196,36,58)),(.5,13,(176,138,206)))):
            Y=j*(a+10);x=int((ME+W*(1-vida))*3);t=base.copy();t[...,:3]=(t[...,:3]/255.*np.array(cor)).astype(np.uint8);t[(base[...,:3]==PRETO).all(-1),:3]=PRETO;t=Image.fromarray(t).resize((W*3,H*3),0);v.paste(t,(20+ME*3,Y+MC*3),t)
            g=Image.fromarray(Q[q][0]).crop((0,0,x-12,a));v.paste(g,(20,Y),g);b=Image.fromarray(Q[q][1]);v.paste(b,(20+x-MEIO*3,Y),b)
        v.save(sys.argv[1])
