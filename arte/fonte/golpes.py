"""O que voa nos ataques, com a mesma gosma do Miolo.  uso: python3 golpes.py
golpes.png/.xml em arte/mod/images/golpes: 'pao' (arremesso alto, abaixar), 'onda' (gosma rasteira, pular), 'rolo' (da Dona Broa, rola no chao, pular), 'estouro' (acertou).
1 px de arte = 3 px da folha = 8 do mundo. A ponta da frente e a DIREITA; a gosma fica atras, na esquerda."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from PIL import Image;from scipy import ndimage as nd;from folha import empacota;import gosma
AQ=os.path.dirname(os.path.abspath(__file__));D=AQ+'/../mod/images/golpes/';COL=np.array(Image.open(AQ+'/colagens/miolo.png').convert('RGB'))
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5));K=hx('#2a1208')
def limpo(h,w):return np.zeros((h,w,4),np.uint8)
def pinta(o,m,c):o[m]=c+(255,)
def girado(h,w,a,cy=None,cx=None):
    y,x=np.mgrid[0:h,0:w].astype(float);y-=(h-1)/2 if cy is None else cy;x-=(w-1)/2 if cx is None else cx;c,s=np.cos(a),np.sin(a);return x*c+y*s,-x*s+y*c,x,y
def contorno(o):
    m=o[...,3]>0;pinta(o,nd.binary_dilation(m)&~m,K);return o
def pao(q,h=44,w=62):                                                      # filao com tres cortes, girando: 1 volta em 8 desenhos. A luz vem sempre de cima
    u,v,x,y=girado(h,w,q*np.pi/4,cx=36);o=limpo(h,w);m=(np.abs(u)/15.5)**2.6+(np.abs(v)/8.2)**2.4<1;pinta(o,m,hx('#c57a34'))
    luz=-(np.sin(q*np.pi/4)*0+y);pinta(o,m&(luz<-3.2),hx('#8f4c1c'));pinta(o,m&(luz>3.4),hx('#e6a653'))
    for c in(-8,0,8):
        k=np.abs(u-c-v*.45);pinta(o,m&(k<1.9)&(np.abs(v)<5.6),hx('#f6dca0'));pinta(o,m&(k>=1.9)&(k<2.8)&(np.abs(v)<5.6),hx('#7a3c14'))
    pinta(o,m&(np.hypot(u-11,v+2)<2.6),hx('#6f8f3e'));pinta(o,m&(np.hypot(u+12,v-2)<2.1),hx('#6f8f3e'));return contorno(o)
def rolo(q,h=44,w=62):                                                     # rolo de massa quicando pelo chao, meia volta emenda (ele e simetrico): 8 desenhos
    u,v,x,y=girado(h,w,q*np.pi/8,cx=36);o=limpo(h,w);cabo=(np.abs(u)<14.5)&(np.abs(v)<2);m=(np.abs(u)<9.6)&(np.abs(v)<4.7)
    pinta(o,cabo,hx('#8a4a24'));pinta(o,cabo&(y<-0.6),hx('#b06a38'));pinta(o,m,hx('#d9a566'));pinta(o,m&(y>2.4),hx('#a87238'));pinta(o,m&(y<-3),hx('#f2cf96'));pinta(o,(np.abs(np.abs(u)-9)<.7)&(np.abs(v)<4.7),hx('#7a4a22'));return contorno(o)
def onda(q,h=40,w=62):                                                     # crista de gosma: pontas que sobem e descem, a mais alta na frente
    y,x=np.mgrid[0:h,0:w].astype(float);H=np.zeros(w);f=2*np.pi*q/8
    for i,(cx,a,l) in enumerate(((49,29,6.5),(39,22,6),(29,16,6.5),(18,10,7),(8,6,6))):
        a=a*.6*(.84+.16*np.sin(f*(1+i%2)+i*1.9));cx=cx+1.5*np.sin(f+i);d=(np.arange(w)-cx)/l;H=np.maximum(H,a*np.clip(1-np.abs(d+.25*np.clip(d,-1,0)),0,1)**1.35)
    H=np.where((np.arange(w)>3)&(np.arange(w)<57),np.maximum(H,3),0);o=limpo(h,w);pinta(o,h-1-y<H,(14,11,18));return o
def estouro(q,h=60,w=62):
    o=limpo(h,w);y,x=np.mgrid[0:h,0:w].astype(float);r=np.random.default_rng(4);k=[.45,.8,1,1.08,1.12,1.15][q];mm=np.zeros((h,w),bool);y0,x0=30,30
    for i in range(15):
        a=2*np.pi*i/15+r.uniform(-.15,.15);R=(17+11*r.random())*k;g=(4.6-2.2*r.random())*[1.1,1.1,.95,.7,.5,.3][q]
        for t in np.linspace(.15,1,14):cy,cx=y0+np.sin(a)*R*t+(q*q*.55 if t>.5 else q*.3),x0+np.cos(a)*R*t;mm|=np.hypot(y-cy,x-cx)<g*(1-.55*t) if q<3 or t>.45 else False
    if q<4:mm|=np.hypot(y-y0,x-x0)<[9,12,11,6][q]
    if q>=3:mm&=nd.zoom(np.random.default_rng(20+q).random((h//3+1,w//3+1)),3,order=0)[:h,:w]>[.0,.0,.0,.22,.45,.68][q]
    pinta(o,mm,(14,11,18));return o
def suja(o,q,n,atras,seed,forca=1.):                                       # atras: ate onde (em x) a gosma ja comeu
    h,w=o.shape[:2];g=lambda a:np.repeat(np.repeat(a,6,0),6,1);A=o[...,3]>0;x=np.arange(w)[None,:]*np.ones((h,1));y=np.arange(h)[:,None]*np.ones((1,w))
    lim=atras+2.5*np.sin(y*.9+q*2*np.pi/n);I=np.clip((lim-x)/5+.5,0,1)*A;z=np.zeros((h*6,w*6));Gr=np.clip((lim+4-x)/5+.5,0,1)*nd.binary_dilation(A,iterations=2)
    r,_=gosma.infecta(g(o).copy(),g(I),z,z,g(Gr),COL,q=q,n=n,seed=seed,forca=forca,alcance=6);return r[::2,::2]
if __name__=='__main__':
    os.makedirs(D,exist_ok=True);A=[('pao',[(suja(pao(q),q,8,33,31),1) for q in range(8)]),('rolo',[(suja(rolo(q),q,8,32,37),1) for q in range(8)]),('onda',[(suja(onda(q),q,8,99,41),2) for q in range(8)]),('estouro',[(suja(estouro(q),q,6,99,43),2) for q in range(6)])]
    print(empacota(A,D+'golpes'))
    L=[Image.fromarray(np.hstack([a if a.shape[0]==180 else np.vstack([np.zeros((180-a.shape[0],a.shape[1],4),np.uint8),a]) for a,_ in fr])) for _,fr in A];W=max(l.width for l in L);v=Image.new('RGBA',(W,180*4),(196,176,150,255));[v.alpha_composite(l,(0,180*i)) for i,l in enumerate(L)];v.save(sys.argv[1]) if len(sys.argv)>1 else None
