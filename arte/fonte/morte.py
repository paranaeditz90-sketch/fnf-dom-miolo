"""Cena de morte em pixel art.  uso: python3 morte.py PASTA_DAS_POSES [lm rilley chaz urso]   (poses: node morte_poses.js PASTA)
Cada personagem vira arte/mod/images/morte/NOME.png/.xml com 'antes' (tremendo), 'morre' (uma vez), 'fica' (repete) e, no LM, 'volta' (tentar de novo).
1 px de arte = 3 px da folha = 8 do mundo. O pe fica sempre em (FX, CHAO) do quadro. Quem apodrece com gosma aqui e so quem ja foi infectado: LM no fim. Nos outros a gosma e a do Miolo, por fora."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from PIL import Image;from scipy import ndimage as nd;from multiprocessing import Pool;from folha import empacota;import gosma
AQ=os.path.dirname(os.path.abspath(__file__));D=AQ+'/../mod/images/morte/';P=sys.argv[1]
COL={n:np.array(Image.open(f'{AQ}/colagens/{n}.png').convert('RGB')) for n in('miolo','lm')}
S0,S1,S2,OS=(92,8,22),(176,16,38),(255,70,72),(244,232,210);GO=(14,11,18);K=(22,8,16)
TAM={'lm':(196,118,86,106),'rilley':(130,134,64,122),'chaz':(130,176,64,164),'urso':(132,122,64,110)}      # largura, altura, pe x, chao y
class Q:                                                                    # um quadro em obra: desenho, onde a gosma come, onde ferve, tracos que brilham, e o que vai por cima de tudo
    def __init__(s,quem):s.W,s.H,s.X,s.Y=TAM[quem];s.o=np.zeros((s.H,s.W,4),np.uint8);s.I=np.zeros((s.H,s.W));s.F=np.zeros((s.H,s.W));s.c=np.zeros((s.H,s.W,4),np.uint8);s.yy,s.xx=np.mgrid[0:s.H,0:s.W].astype(float)
    def poe(s,im,dx=0,dy=0,onde=None,I=None,F=None):                        # im 150x110 com pe em (75,104)
        o=s.o if onde is None else onde;h,w=im.shape[:2];x=s.X-75+int(round(dx));y=s.Y-104+int(round(dy));a0,b0=max(0,-y),max(0,-x);a1,b1=min(h,s.H-y),min(w,s.W-x)
        if a1<=a0 or b1<=b0:return
        r=im[a0:a1,b0:b1];m=r[...,3]>0;al=o[y+a0:y+a1,x+b0:x+b1];al[m]=r[m];k=s.I[y+a0:y+a1,x+b0:x+b1];k[m]=0 if I is None else I[a0:a1,b0:b1][m];f=s.F[y+a0:y+a1,x+b0:x+b1];f[m]=0 if F is None else F[a0:a1,b0:b1][m]
    def pinta(s,m,c,cima=False):(s.c if cima else s.o)[m]=c+(255,);(None if cima else s.I.__setitem__(m,0))
    def goma(s,m):s.o[m]=GO+(255,);s.I[m]=1;s.F[m]=0
    def bloco(s,x,y,l,a,c,cima=True):
        x,y=int(round(s.X+x)),int(round(s.Y+y));x0,y0=max(0,x),max(0,y)
        if x+l>x0 and y+a>y0 and x0<s.W and y0<s.H:(s.c if cima else s.o)[y0:y+a,x0:x+l]=c+(255,);(None if cima else s.I[y0:y+a,x0:x+l].fill(0))
_c={}
def le(n):
    if n not in _c:_c[n]=np.array(Image.open(f'{P}/{n}.png').convert('RGBA'))
    return _c[n]
def meio(a):ys,xs=np.nonzero(a[...,3]);return (ys.min()+ys.max())/2,(xs.min()+xs.max())/2
def cresce2(a):                                                             # Scale2x: borda limpa antes de girar
    p=np.pad(a,((1,1),(1,1),(0,0)),'edge').astype(np.int64);k=(p[...,0]<<24)|(p[...,1]<<16)|(p[...,2]<<8)|p[...,3];E,B,C_,D_,H=k[1:-1,1:-1],k[:-2,1:-1],k[1:-1,2:],k[1:-1,:-2],k[2:,1:-1];r=np.repeat(np.repeat(a,2,0),2,1);ok=(B!=H)&(D_!=C_)
    v=lambda m,x:x[m];pc=lambda z:p[1:-1,1:-1] if z=='e' else {'b':p[:-2,1:-1],'c':p[1:-1,2:],'d':p[1:-1,:-2],'h':p[2:,1:-1]}[z]
    for (i,j),m,z in(((0,0),ok&(D_==B),'d'),((0,1),ok&(B==C_),'c'),((1,0),ok&(D_==H),'d'),((1,1),ok&(H==C_),'c')):r[i::2,j::2][m]=pc(z)[m]
    return r
def gira(a,g,cy,cx,ny=None,nx=None):                                        # gira g graus (relogio) em volta de (cy,cx) e leva esse ponto para (ny,nx)
    ny=cy if ny is None else ny;nx=cx if nx is None else nx;h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w].astype(float);r=np.radians(g);c,s=np.cos(r),np.sin(r);dy,dx=y-ny,x-nx;u=dx*c+dy*s+cx;v=-dx*s+dy*c+cy
    m=a.ndim==2;b=a if m else cresce2(cresce2(a));k=1 if m else 4;i=np.round((v+.5)*k-.5).astype(int);j=np.round((u+.5)*k-.5).astype(int);ok=(i>=0)&(i<h*k)&(j>=0)&(j<w*k);o=np.zeros_like(a);o[ok]=b[i[ok],j[ok]];return o
# ---------------------------------------------------------------- sangue: jorros que caem, mancham o chao e juntam poca
class Sangue:
    G=.40
    def __init__(s,seed):s.r=np.random.default_rng(seed);s.p=[]
    def jorra(s,t,x,y,n,vx,vy,ab=.35,f=.35,dur=1):                          # n gotas por quadro, na direcao (vx,vy)
        for k in range(dur):
            for _ in range(n):a=1+s.r.normal()*f;s.p.append((t+k+s.r.random(),x+s.r.normal()*.8,y+s.r.normal()*.8,vx*a+s.r.normal()*ab*abs(vy or vx),vy*a+s.r.normal()*ab*.4*abs(vy),s.r.random()))
    def desenha(s,q,t,seca=0,ate=None):
        for t0,x,y,vx,vy,k in s.p:
            d=t-t0
            if d<0:continue
            dc=(-vy+np.sqrt(max(0,vy*vy-2*s.G*y)))/s.G if y<0 else 0          # hora em que chega no chao (y=0)
            c=S2 if k>.82 else S1 if k>.3 else S0
            if d<dc:
                X=x+vx*d;Y=y+vy*d+.5*s.G*d*d;v=vy+s.G*d;l=1+(k>.35)+(k>.8);q.bloco(X,Y,l,l+(abs(v)>2.2)+(abs(v)>4),c)
            elif d<dc+3:X=x+vx*dc;q.bloco(X-1,-1-(d-dc<1),1,1,c);q.bloco(X+2,-1-(d-dc<1),1,1,c);q.bloco(X-1,0,3,1,S1)
            else:X=x+vx*dc;q.bloco(X-1,int(k*5)-1,2+int(k*3),1,S0 if k<.6 else S1,cima=False)
def jato(q,x,y,h,k,w=3,incl=0.):                                            # coluna de sangue saindo da veia, com a pulsacao
    for j in range(int(h)):
        l=w-(j>h*.55)-(j>h*.8);X=x+incl*j+.9*np.sin(j*.7-k*1.6);q.bloco(X-l/2,y-j,max(1,l),1,S1 if (j+k)%4 else S0);(q.bloco(X-l/2+1,y-j,1,1,S2) if (j*3+k)%5<2 else None)
def poca(q,x,rx,c=(S0,S1,S2),seed=1,ry=None):
    if rx<1:return
    ry=max(1.2,rx*.15) if ry is None else ry;a=np.arctan2(q.yy-q.Y-1,q.xx-q.X-x);f=1+.10*np.sin(a*3+seed)+.07*np.sin(a*7+seed*2);d=np.hypot((q.xx-q.X-x)/rx,(q.yy-q.Y-1.5)/ry)/f
    q.pinta(d<1,c[0]);q.pinta(d<.8,c[1]);q.pinta((np.abs(q.yy-q.Y-1.5+ry*.45)<.6)&(np.abs(q.xx-q.X-x+rx*.25)<rx*.28),c[2])
# ---------------------------------------------------------------- gosma
def risco(q,pts,w0,w1):                                                     # tentaculo: linha grossa por pontos, afinando
    m=np.zeros((q.H,q.W),bool);n=60;pts=np.array(pts,float);u=np.linspace(0,1,n);k=np.linspace(0,1,len(pts));from scipy.interpolate import PchipInterpolator as C;X=C(k,pts[:,0])(u);Y=C(k,pts[:,1])(u)
    for i in range(n):m|=np.hypot(q.xx-q.X-X[i],q.yy-q.Y-Y[i])<(w0+(w1-w0)*u[i])/2
    return m
def pronto(a):
    q,cor,k,n,seed,forca=a
    if (q.I>0).any():
        g=lambda v:np.repeat(np.repeat(v,6,0),6,1);A=q.o[...,3]>0;I=q.I*A;z=np.zeros((q.H*6,q.W*6));Gr=np.clip(nd.gaussian_filter(nd.maximum_filter(I,3),1)*1.3,0,1)
        r,_=gosma.infecta(g(q.o).copy(),g(I),g(q.F),z,g(Gr),COL[cor],q=k,n=n,seed=seed,forca=forca,alcance=6,chao=(q.Y+5)*6);r=r[::2,::2]
    else:r=np.repeat(np.repeat(q.o,3,0),3,1)
    c=np.repeat(np.repeat(q.c,3,0),3,1);m=c[...,3]>0;r[m]=c[m];r[r[...,3]==0]=0;return r
rng=lambda i,s=0:np.random.default_rng(1000*s+i)
RU=gosma.ruido2(np.mgrid[0:110,0:150][1]/7.,np.mgrid[0:110,0:150][0]/7.,77)
# ================================================================ LM
def lm():
    A={};corpo=lambda n:le(f'lm-{n}_c');cab=lambda n:le(f'lm-{n}_k');A['antes']=[]
    for i in range(4):q=Q('lm');q.poe(le(f'lm-medo{i}'),[0,1,0,-1][i]);A['antes'].append((q,2,'lm',0,1,1,1.))
    b=corpo('corte');ny=np.nonzero(b[:,70:80,3].any(1))[0].min()+1;nx=75;NY=ny-104;san=Sangue(5);M=[]           # pescoco
    cy,cx=meio(cab('voa'));alt=np.ptp(np.nonzero(cab('voa')[...,3])[0])/2;RX,RY=nx+45,104-alt+3                 # onde a cabeca para
    def toco(q,x,y,p=1):q.pinta((np.hypot((q.xx-q.X-x)/4.6,(q.yy-q.Y-y)/2.2)<1),K);q.pinta((np.hypot((q.xx-q.X-x)/3.6,(q.yy-q.Y-y)/1.5)<1),S1);q.bloco(x-1,y-1,2,1,OS,cima=False)
    def add(q,d,k=0,n=1,f=1.,s=1):M.append((q,d,'lm',k,n,s,f))
    q=Q('lm');q.poe(le('lm-corte'));q.bloco(-86,NY-1,70,1,(255,255,255));add(q,1)
    q=Q('lm');q.poe(le('lm-corte'));q.bloco(-86,NY-2,196,3,(255,255,255));q.bloco(-60,NY-3,120,5,(255,255,255));add(q,1)
    q=Q('lm');q.poe(le('lm-corte'));q.bloco(-20,NY-1,130,1,(255,255,255));add(q,1)
    q=Q('lm');q.poe(le('lm-corte'));q.bloco(-6,NY-1,12,1,S1);add(q,6)
    hk=cab('corte');kcy,kcx=meio(hk);T=0                                                                      # T conta quadros de 1/24 s
    san.jorra(2,0,NY,7,.1,-3.4,.34,.35,3);san.jorra(6,0,NY,11,.15,-4.7,.30,.35,5);san.jorra(12,0,NY,8,-.1,-4.1,.34,.35,4);san.jorra(18,0,NY+3,7,-.2,-3.2,.36,.35,4);san.jorra(24,-3,NY+9,6,-1.0,-2.2,.4,.35,5)
    def corpo_em(t):                                                        # (pose, giro)
        if t<5:return 'pe0',0
        if t<16:return ('pe1','pe2')[t//2%2],0
        if t<21:return 'pe0',0
        if t<24:return 'joelho0',0
        if t<27:return 'joelho1',0
        return 'mole',[-42,-70,-90,-84,-90][min(4,(t-27)//2)]
    def cabeca_em(t):                                                       # (x,y,giro) do centro, no quadro 150x110
        if t<3:return kcx+t,kcy-t*.4,t*3
        if t<17:u=(t-3)/14;return kcx+3+(RX-10-kcx-3)*u,kcy-1+(RY-kcy+1)*u*u*1.0-30*4*u*(1-u)*.8,9+u*261
        if t<24:u=(t-17)/7;return RX-10+7*u,RY-7*4*u*(1-u),270+u*60
        if t<28:u=(t-24)/4;return RX-3+3*u,RY-1.5*4*u*(1-u),330+u*18
        return RX,RY,348
    def solta(q,t,cb,ca,I=None,F=None):
        pose,g=corpo_em(t);im=corpo(pose);py=np.nonzero(im[:,68:82,3].any(1))[0].min()+1;pr=0
        if g:im=gira(im,g,101,75,101-(2 if g>-80 else 0),75+(-g/90)*4);r=np.radians(g);tx,ty=(-(py-101))*np.sin(r)+75+(-g/90)*4,(py-101)*np.cos(r)+101
        else:tx,ty=75,py
        q.poe(im);(toco(q,tx-75,ty-104) if g>-60 else (q.pinta(np.hypot((q.xx-q.X-tx+75)/2.2,(q.yy-q.Y-ty+104)/4.4)<1,K),q.pinta(np.hypot((q.xx-q.X-tx+75)/1.4,(q.yy-q.Y-ty+104)/3.4)<1,S1),q.bloco(tx-75,ty-105,1,2,OS,cima=False)))
        x,y,a=cabeca_em(t);c0,c1=meio(cab(cb));q.poe(gira(cab(cb),a,c0,c1,y,x));return tx-75
    for t in range(0,34):
        q=Q('lm');poca(q,-2,min(16,max(0,(t-8)*.9)),seed=2);poca(q,45,max(0,(t-17)*.7) if t<34 else 11,seed=5)
        if 6<t<17:x,y,_=cabeca_em(t);san.p+=[(t+.1,x-75,y-104+8,rng(t).normal()*.5,-.4,.5)]
        san.desenha(q,t);solta(q,t,'corte' if t<3 else 'voa',0)
        pose,g=corpo_em(t);h=[0,0,4,9,13,11,8,14,16,13,9,6,11,14,11,7,5,9,11,8,5,4,7,8,5,3,5,4][min(t,27)]
        if g==0 and h:im=corpo(pose);jato(q,0,np.nonzero(im[:,68:82,3].any(1))[0].min()-104,h,t)
        add(q,1)
    for i,(cb,d) in enumerate((('voa',5),('chao',7),('pisca',3),('chao',8))):                                 # silencio: a poca cresce, ele ainda pisca
        q=Q('lm');poca(q,-22,20+i*3,seed=2);poca(q,-2,18,seed=3);poca(q,45,12+i,seed=5);san.desenha(q,60);solta(q,60,cb,0);add(q,d)
    # a gosma vem da esquerda pelo chao, come o corpo, atravessa a poca e chega na cabeca
    N=12
    for i in range(N):
        u=i/(N-1);fr=-92+160*u**.9;q=Q('lm');poca(q,-22,30,seed=2);poca(q,-2,18,seed=3);poca(q,45,15,seed=5);san.desenha(q,60);solta(q,60,'chao',0)
        n=gosma.ruido1(np.arange(q.W)/5.,31)+.6*gosma.ruido1(np.arange(q.W)/2.+i,33);al=np.clip((fr-(np.arange(q.W)-q.X))/26,0,1)*(4+10*n*(.5+.5*np.sin(np.arange(q.W)*.35+i)));m=(q.yy>q.Y+3-al)&(q.yy<q.Y+4)&(q.xx-q.X<fr)
        come=np.clip((fr-6-(q.xx-q.X)+7*(rng(3).random((q.H,q.W))-.5))/8,0,1)*(q.o[...,3]>0)*np.where(q.xx-q.X>22,.75,1);q.I=np.maximum(q.I,come);q.goma(m);add(q,2,i,12,1.1,3)
    # sobe que nem marionete: aos trancos, com a cabeca puxada por um fio ate o pescoco
    giro=[-90,-66,-78,-44,-55,-22,-30,-8,0];hq=cab('chao');h0,h1=meio(hq);rosto=lambda c:infecta_rosto(cab(c))
    for i,g in enumerate(giro):
        u=i/(len(giro)-1);q=Q('lm');mancha(q,1-u*.45,i);im=corpo('mole');py=np.nonzero(im[:,68:82,3].any(1))[0].min()+1;im2=gira(im,g,101,75,101,75-g/90*4);Ic=(RU>.42).astype(float)*1.;r=np.radians(g);tx,ty=-(py-101)*np.sin(r)-g/90*4,(py-101)*np.cos(r)-3
        v=u*u*(3-2*u);hx=RX-75+(4-(RX-75))*v;hy=RY-104+(ty-alt-2-(RY-104))*v-26*np.sin(np.pi*v)*(.6)
        q.goma(risco(q,[(tx,ty+2),((tx+hx)/2,(ty+hy)/2+10*(1-v)*(1 if i%2 else -.4)),(hx,hy+4)],6,4));q.poe(im2,I=np.full(im2.shape[:2],0.)+gira(Ic,g,101,75,101,75-g/90*4))
        hi,I_,F_=rosto('chao');q.poe(gira(hi,348+30*v+(8 if i%2 else -6),h0,h1,hy+104,hx+75),I=gira(I_,348+30*v+(8 if i%2 else -6),h0,h1,hy+104,hx+75),F=gira(F_,348+30*v+(8 if i%2 else -6),h0,h1,hy+104,hx+75));add(q,2 if i<6 else 3,i,12,1.1,3)
    def boneco(i,cb,g,dx=0,dy=0,k=0,n=8,b=None):
        q=Q('lm');mancha(q,.55,k);im=corpo(f'boneco{i%4}' if b is None else b);py=np.nonzero(im[:,68:82,3].any(1))[0].min()+1;ty=py-104;hx,hy=4+dx,ty-alt-2+dy
        q.goma(risco(q,[(0,ty+5),(1+dx*.3,ty+dy*.4),(hx-2,hy+alt*.5)],8,7));q.poe(im,I=(RU>.42)*1.);h,I_,F_=rosto(cb);c0,c1=meio(h);q.poe(gira(h,g,c0,c1,hy+104,hx+75),I=gira(I_,g,c0,c1,hy+104,hx+75),F=gira(F_,g,c0,c1,hy+104,hx+75));return q
    for g,d in((22,3),(17,1),(24,2)):add(boneco(0,'ri0',g),d,0,8,1.2,3)
    A['morre']=M;A['fica']=[(boneco(i//2,('ri0','ri0','ri1','ri0','ri0','ri0','ri1','ri1')[i],[20,21,23,22,20,19,-12,17][i],[0,0,1,0,0,-1,-3,0][i],[0,0,1,1,0,0,-2,0][i],i),3,'lm',i,8,3,1.2) for i in range(8)]
    A['volta']=[(boneco(0,'berra',[12,-4,-8,-6,-8][i],[2,-1,-3,-3,-4][i],[-2,-9,-16,-18,-17][i],i),[1,1,1,2,2][i],'lm',i,8,3,1.4) for i in range(5)];return A
def infecta_rosto(h):                                                       # metade comida; o olho dessa metade continua brilhando na gosma
    ys,xs=np.nonzero(h[...,3]);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();y,x=np.mgrid[0:h.shape[0],0:h.shape[1]].astype(float);lim=x0+(x1-x0)*.40+3.2*np.sin(y*.55)+(y-y0-(y1-y0)*.5)*-.12;I=np.clip((lim-x)/3+.5,0,1)*(h[...,3]>0)
    r,g,b=[h[...,k].astype(int) for k in range(3)];F=((r>140)&(b>150)&(I>.4)|(r>215)&(g>205)&(y>y0+(y1-y0)*.5)&(x<x0+(x1-x0)*.62))*1.;return h,I,F
def mancha(q,k,i):                                                          # poca que virou gosma
    n=gosma.ruido1(np.arange(q.W)/5.,31);d=np.abs(np.arange(q.W)-q.X-2);al=(3+9*n*(.5+.5*np.sin(np.arange(q.W)*.35+i*.8)))*np.clip((86*k-d)/20,0,1);q.goma((q.yy>q.Y+3-al)&(q.yy<q.Y+4)&(al>0))
# ================================================================ Rilley: espinhos de gosma, de baixo para cima
def espinho(q,x0,x1,topo,w,h):                                              # base (x0, chao), ponta (x1,topo); h = 0..1 de quanto ja saiu
    t=(q.Y+3-q.yy)/max(1e-6,(q.Y+3-(q.Y+topo)));u=t/max(h,1e-3);cx=q.X+x0+(x1-x0)*t;m=(t>=0)&(u<=1)&(np.abs(q.xx-cx)<w/2*np.clip(1-u,0,1)**.8+.6*(u<.97));return m
def rilley():
    A={'antes':[]};san=Sangue(11);M=[]
    for i in range(4):q=Q('rilley');q.poe(le(f'ri-medo{i}'),[0,-1,0,1][i]);A['antes'].append((q,2,'miolo',0,1,1,1.))
    ESP=((-20,-30,-62,13),(17,27,-54,12),(-9,-14,-34,10),(27,40,-28,9));PT=(-26,15,-80,15)                       # os de tras e o que atravessa
    def cena(pose,sobe,h,t,k,n,jx=0,ch=0):
        q=Q('rilley');poca(q,0,min(27,max(0,(t-4)*1.1)),seed=4);san.desenha(q,t)
        for e in ESP:q.goma(espinho(q,*e,h))
        q.goma(espinho(q,*PT,h));
        if h>.05:l=np.clip(1-np.abs(q.xx-q.X)/(34*min(1,h*1.6)),0,1);q.goma((q.yy>q.Y+3-(3+7*l*(.6+.4*np.sin(q.xx*.8+k))))&(q.yy<q.Y+4)&(l>0))
        im=le('ri-'+pose);q.poe(im,jx,-sobe)
        if ch:                                                              # a ponta sai pelo peito: molhada
            y0=-sobe-18;m=espinho(q,*PT,h)&(q.yy-q.Y<y0+2);xb=PT[0]+(PT[1]-PT[0])*(3-y0)/(3.-PT[2])-jx;q.pinta(np.hypot((q.xx-q.X-xb-jx)/7,(q.yy-q.Y-y0)/5)<1,S0);q.pinta(np.hypot((q.xx-q.X-xb-jx)/5.4,(q.yy-q.Y-y0)/3.8)<1,S1);q.goma(m)
            tip=m&(q.yy-q.Y<y0-2);q.pinta(tip&((q.xx+q.yy*2)%7<3),S1,True);q.pinta(nd.binary_dilation(tip,iterations=1)&tip&((q.xx*3+q.yy)%9<1.5),S2,True)
            for j,(x,v) in enumerate(((-3,3),(1,5),(4,4),(-1,7))):          # escorre barriga abaixo
                L=min(12+v,max(0,(t-5-j*2)*.9*v/4));q.bloco(xb+x+jx,y0+3,1+(j%2),int(L),S1 if j%2 else S0);q.bloco(xb+x+jx,y0+3+int(L),1+(j%2),1,S2)
        return q
    add=lambda q,d,k=0:M.append((q,d,'miolo',k%8,8,9,1.1))
    add(cena('olha',0,.0,0,0,8),3);add(cena('olha',0,.10,0,0,8),3);add(cena('olha',0,.16,0,1,8),4)
    san.jorra(1,0,-40,14,1.6,-3.4,.55,.45,3);san.jorra(2,0,-44,9,-1.6,-2.4,.6,.45,4);san.jorra(1,-6,-26,8,-.9,-1.6,.6,.4,4);san.jorra(5,0,-44,3,.5,-1.2,.8,.4,8);san.jorra(13,0,-40,2,.2,-.4,.9,.4,14)
    add(cena('fura',10,.62,1,1,8,0,1),1);add(cena('fura',25,1.,2,2,8,1,1),1);add(cena('fura',30,1.06,3,2,8,0,1),2)
    for i in range(4):add(cena('fura',27 if i%2 else 28,1.,5+i,2+i,8,[1,-1,0,1][i],1),1)
    for i in range(6):add(cena('treme',26,1.,9+2*i,3+i,8,[1,-1,1,0,-1,0][i],1),2)
    add(cena('cai',26,1.,22,4,8,0,1),3);add(cena('cai',25,1.,25,5,8,0,1),2)
    for i in range(3):add(cena('morta',25-(i==0),1.,28+3*i,6+i,8,0,1),3)
    A['morre']=M;pg=Sangue(12);pg.p=[(t-24*k,3+(t%3)-1,-6 if False else -40,0,0,.5+.1*(t%4)) for k in range(4) for t in(0,7,13,18)]
    def fim(i):q=cena('morta',25,1.,60+0*i,i,8,0,1);[q.bloco(x,-24+((i*5+a)%8)*3,1+(a>0),2,S1) for x,a in((-3,0),(3,4))];return q
    A['fica']=[(fim(i),3,'miolo',i,8,9,1.1) for i in range(8)];return A
# ================================================================ Chaz: puxado por cima e por baixo ate partir
def chaz():
    A={'antes':[]};san=Sangue(21);M=[];CI=-15                               # altura da cintura
    for i in range(4):q=Q('chaz');q.poe(le(f'ch-medo{i}'),[0,1,0,-1][i]);A['antes'].append((q,2,'miolo',0,1,1,1.))
    def fio(q,x,y,k,h=1.):                                                  # tentaculo que desce do teto ate (x,y)
        top=-170;y1=top+(y-top)*h;return risco(q,[(x+14,top),(x+20*np.sin(k*.8),top+(y1-top)*.35),(x-8*np.sin(k*.8+1),top+(y1-top)*.7),(x,y1)],13,8)
    def base(q,h,k):l=np.clip(1-np.abs(q.xx-q.X)/22,0,1);q.goma((q.yy>q.Y+3-h*(6+13*np.sqrt(l)*(.85+.15*np.sin(q.xx*.7+k))))&(q.yy<q.Y+4)&(l>0))
    def inteiro(pose,sobe,h,hb,k,abre=0,jx=0):
        q=Q('chaz');im=le('ch-'+pose);w=104+CI;ci=im.copy();ci[w:]=0;ba=im.copy();ba[:w]=0
        if h>0:q.goma(fio(q,2+jx,-52-sobe-abre,k,h))
        if abre:                                                            # carne esticando no vao
            for j in range(-6,7):x=1+j*1.0;q.bloco(x+jx*.5,CI-sobe-abre-1,1,abre+3,(S1,S0,S1,S2)[(j+5)%4],False)
        q.poe(ba,jx*.5,0 if abre else -sobe);q.poe(ci,jx,-sobe-abre)
        if h>=1:
            for a,b in((-28,4),(-21,4)):m=(np.abs(q.yy-q.Y-(a-sobe-abre)-(q.xx-q.X)*.12)<b/2+.4)&(np.abs(q.xx-q.X-1-jx)<11);q.goma(m)          # duas voltas no peito
        if hb>0:base(q,hb,k)
        return q
    add=lambda q,d,k=0:M.append((q,d,'miolo',k%8,8,13,1.1))
    add(inteiro('grita',0,0,0,0),9);add(inteiro('grita',0,.55,.3,0),1);add(inteiro('grita',0,.85,.7,1),1);add(inteiro('preso',2,1.,1,1),3);add(inteiro('preso',5,1.,1,2),2)
    for i in range(5):add(inteiro(f'estica{i%2}',0,1.,1,2+i,0,[1,-1,1,-1,0][i]),2,i)
    for i,a in enumerate((2,4,7)):add(inteiro(f'estica{i%2}',0,1.,1,7+i,a,[-1,1,0][i]),2,i)
    san.jorra(0,1,CI-6,18,.2,-2.8,.9,.5,3);san.jorra(0,1,CI-10,12,.2,1.4,1.5,.5,4);san.jorra(3,1,CI-26,6,.1,.7,.8,.5,16);san.jorra(1,1,CI,9,.3,-3.8,.38,.35,4);san.jorra(7,2,CI,6,.4,-2.6,.4,.35,4);san.jorra(19,1,CI-26,2,.05,.3,.8,.5,30)
    def tripas(q,x,y,L,k,bal):
        for j in range(int(L)):
            X=x+2.2*np.sin(j*.55+k*.7)+bal*j*.09;q.bloco(X-1,y+j,3,1,S1 if (j//2)%2 else S0);q.bloco(X-1+(j//2)%2,y+j,1,1,S2 if j%4==0 else S1)
        q.bloco(x+4,y,1,int(L*.55),S0);q.bloco(x-4,y,2,int(L*.4),S1);q.bloco(x,y-1,2,5,OS);q.bloco(x,y+1,2,1,(190,170,150));q.bloco(x,y+3,2,1,(190,170,150))
    def partido(pose,alto,t,k,tomba,bal=0,L=16):
        q=Q('chaz');poca(q,0,min(28,max(0,(t-2)*1.3)),seed=6);san.desenha(q,t);im=le('ch-'+pose);w=104+CI;ci=im.copy();ci[w:]=0;ci[78:,86:]=0;ba=le('ch-preso').copy();ba[:w]=0;pass
        q.goma(fio(q,2+bal,-52-alto,k*.7));g=[0,0,14,40,74,90,84,90][min(7,tomba)];bb=gira(ba,g,102,84,102,84) if g else ba;q.poe(bb,0,0)
        if g<60:
            tx,ty=(75-84)*np.cos(np.radians(g))-(w-102)*np.sin(np.radians(g))+9,(75-84)*np.sin(np.radians(g))+(w-102)*np.cos(np.radians(g))-2
            q.pinta(np.hypot((q.xx-q.X-tx-1)/8,(q.yy-q.Y-ty)/2.4)<1,K);q.pinta(np.hypot((q.xx-q.X-tx-1)/6.6,(q.yy-q.Y-ty)/1.6)<1,S1);q.bloco(tx,ty-2,2,3,OS,False)
        else:q.pinta(np.hypot((q.xx-q.X-23)/2.6,(q.yy-q.Y+8)/6.6)<1,K);q.pinta(np.hypot((q.xx-q.X-23)/1.8,(q.yy-q.Y+8)/5.4)<1,S1);q.bloco(23,-9,3,2,OS,False)
        q.poe(ci,bal,-alto);q.pinta(np.hypot((q.xx-q.X-1-bal)/8,(q.yy-q.Y-CI+alto)/2.2)<1,S1);tripas(q,1+bal,CI-alto,L,k,-bal)
        for a,b in((-28,4),(-21,4)):q.goma((np.abs(q.yy-q.Y-(a-alto)-(q.xx-q.X)*.12)<b/2+.4)&(np.abs(q.xx-q.X-1-bal)<11))
        return q
    for i in range(10):add(partido('estica1' if i<3 else 'preso' if i<5 else 'metade',[10,22,33,36,34,31,33,32,31,32][i],i*2-1 if i else 1,i,i,[0,0,1,2,1,0,-1,-1,0,0][i],[5,10,17,22,21,19,20,20,20,20][i]),[1,1,2,2,2,2,2,2,2,3][i],i)
    A['morre']=M
    def fim(i):
        b=[0,1,2,1,0,-1,-2,-1][i];q=partido('metade',32,70,i,7,b,20);[q.bloco(2+a-b*.6,CI-32+22+((i*7+c)%8)*3,1,2,S1) for a,c in((0,0),(3,3))];return q
    A['fica']=[(fim(i),4,'miolo',i,8,13,1.1) for i in range(8)];return A
# ================================================================ Urso: uma boca de gosma fecha em cima dele
def urso():
    A={'antes':[]};san=Sangue(31);M=[]
    for i in range(4):q=Q('urso');q.poe(le(f'ur-medo{i}'));A['antes'].append((q,3,'miolo',0,1,1,1.))
    BR,BS=(250,246,232),(196,184,170)
    def dente(q,x,y,l,a,sobe):                                              # triangulo de l de largura; sobe=1 aponta para cima
        for j in range(a):w=max(1,int(round(l*(1-j/a))));q.bloco(x-w/2,y-j if sobe else y+j,w,1,BR if j<a-1 else BS)
        for j in range(a):q.bloco(x+max(1,int(round(l*(1-j/a))))/2-1,y-j if sobe else y+j,1,1,BS)
    def aberta(h,k,pose='olha',dx=0):                                       # duas metades subindo dos lados
        q=Q('urso');q.poe(le('ur-'+pose),dx)
        for s in(-1,1):
            a=78*h;f=np.clip((q.Y+3-q.yy)/max(1,a),0,1);cx=s*(37-17*f*f*h);w=9*(1-f*.75)+1.5;m=(np.abs(q.xx-q.X-cx-1.2*np.sin(q.yy*.3+k))<w)&(q.Y+3-q.yy<a)&(q.yy<q.Y+4);q.goma(m)
            for j in range(4):
                y=-10-j*15
                if -y<a-6:ff=(-y+3)/max(1,a);x=s*(37-17*ff*ff*h-(9*(1-ff*.75)));[q.bloco(x-(i if s>0 else -i),y-(3-abs(i-0)//2),1,max(1,6-i),BR if i<4 else BS) for i in range(6)]
        l=np.clip(1-np.abs(q.xx-q.X)/46,0,1);q.goma((q.yy>q.Y+3-(2+4*l))&(q.yy<q.Y+4)&(l>0));return q
    def fechada(sx,sy,k,t,abre=0,bolsa=None):
        q=Q('urso');poca(q,4,min(36,max(0,t*1.6)),seed=8);san.desenha(q,t);rx,ry=33*sx,68*sy;f=np.hypot((q.xx-q.X)/rx,(q.yy-q.Y-3)/ry);q.goma((f<1+.03*np.sin(q.xx*.6+k))&(q.yy<q.Y+4))
        ym=lambda x:-ry*.46+4*np.cos(x/rx*2.6)*sy-5*(x/rx)**2*-1;n=9
        for j in range(n):
            x=(-.80+1.6*j/(n-1))*rx;y=ym(x);a=int(7+2*(j%2));dente(q,x,y-a*.45-abre,6,a,False)
            if j<n-1:x2=x+.1*rx;y2=ym(x2);dente(q,x2,y2+a*.55+abre,6,a,True)
        for j in range(-26,27):
            x=j*rx/33
            if (j*7+3)%5<2 and t>2:L=int(((j*13)%9+3)*min(1,t/20));y=ym(x)+4;q.bloco(x,y,1,L,S1);q.bloco(x,y+L,1,1,S2)
        if bolsa:                                                           # so sobra a sacola
            x,y,g=bolsa;im=le('ur-olha');rec=im[90:104,88:103].copy();b=np.zeros((110,150,4),np.uint8);b[60:74,60:75]=rec;b=gira(b,g,67,67,104+y,75+x);q.poe(b)
        return q
    add=lambda q,d,k=0:M.append((q,d,'miolo',k%8,8,17,1.1))
    add(aberta(.10,0),4);add(aberta(.22,1),2,1);add(aberta(.5,2),1,2);add(aberta(.85,3),1,3);add(aberta(1.,4),5,4)
    san.jorra(1,-14,-34,15,-2.6,-2.4,.45,.45,3);san.jorra(1,14,-34,15,2.6,-2.4,.45,.45,3);san.jorra(1,0,-36,12,.2,-4.6,.5,.35,3)
    for t0 in(8,14,20):san.jorra(t0,-16+t0,-34,11,[-2.,2.2,1.][t0//6-1],-2.4,.5,.4,2)
    for sx,sy,d,t,ab in((1.16,.80,1,1,0),(1.10,.88,1,2,0),(.93,1.10,2,3,0),(1.0,1.0,2,5,2),(1.12,.86,2,8,0),(.97,1.04,2,10,1),(1.0,1.0,2,12,3),(1.12,.86,2,14,0),(.98,1.03,2,17,1)):add(fechada(sx,sy,t//2,t,ab),d,t//2)
    for i,(x,y,g) in enumerate(((0,-34,0),(-16,-52,-70),(-30,-44,-150),(-40,-24,-230),(-46,0,-270),(-50,-3,-280),(-52,1,-272))):add(fechada([1.05,.95,1,1,1,1,1][i],[.95,1.06,1,1,1,1,1][i],i,19+2*i,2 if i<3 else 0,(x,y-4,g)),2,i)
    A['morre']=M;A['fica']=[(fechada(1+.02*np.sin(i*.785),1-.025*np.sin(i*.785),i,60,0,(-52,-3,-272)),4,'miolo',i,8,17,1.1) for i in range(8)];return A
def fundo():                                                                # vazio com um foco de luz fria: sem isso LM e gosma somem no preto. 340x160, o chao fica na linha 124
    h,w=160,340;y,x=np.mgrid[0:h,0:w].astype(float);B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.;b=B[(y%4).astype(int),(x%4).astype(int)]
    T=np.array([(0,0,0),(14,11,19),(30,25,38),(50,43,58),(72,63,80),(98,88,104)],np.uint8);l=np.clip(1.12-np.hypot((x-170)/158,(y-86)/84)**1.25,0,1)
    ch=y>=124;e=np.clip(1.15-np.hypot((x-170)/150,(y-124)/30)**1.3,0,1);l=np.where(ch,e*.86,l*.92);k=np.clip(np.floor(l*4.99+b*.999-.35),0,5).astype(int);o=T[k]
    o[ch]=(o[ch]*np.array([1.06,.94,.95])).clip(0,255).astype(np.uint8);o[124,(l[124]>.12)]=T[1];Image.fromarray(o).convert('RGBA').save(D+'fundo.png',optimize=True)
if __name__=='__main__':
    os.makedirs(D,exist_ok=True);fundo()
    for n in sys.argv[2:] or list(TAM):
        A={'lm':lm,'rilley':rilley,'chaz':chaz,'urso':urso}[n]();tr=[(q,c,k,m,s,f) for a in A.values() for q,_,c,k,m,s,f in a]
        with Pool(4) as p:R=p.map(pronto,tr,4)
        i=0;F=[]
        for a in A:F.append((a,[(R[i+j],A[a][j][1]) for j in range(len(A[a]))]));i+=len(A[a])
        print(n,empacota(F,D+n),{a:round(sum(x[1] for x in v)/24,2) for a,v in F})
        ims=[im for a,v in F for im,_ in v];h,w=ims[0].shape[:2];c=max(1,2400//(w*2//3));ln=(len(ims)+c-1)//c;v=Image.new('RGB',(c*(w*2//3),ln*(h*2//3)),(70,64,72))
        for j,im in enumerate(ims):z=Image.fromarray(im).resize((w*2//3,h*2//3),0);v.paste(z,(j%c*(w*2//3),j//c*(h*2//3)),z)
        v.save(f'{P}/previa-{n}.png')
