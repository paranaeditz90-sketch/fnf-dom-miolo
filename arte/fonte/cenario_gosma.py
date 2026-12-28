# gosma do cenario: poca, manchas da parede/porta, riscos do chao. Meia escala (2 px da folha = 4 do jogo), 12 desenhos em ciclo
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from PIL import Image,ImageDraw;from scipy import ndimage as nd;import gosma;from folha import empacota
AQ=os.path.dirname(os.path.abspath(__file__));D=AQ+'/../mod/images/padaria/';T=sys.argv[1];col=np.array(Image.open(AQ+'/colagens/miolo.png').convert('RGB'));N=12
def esfria(c):                                                            # azul e verde primeiro: metade dos blocos da colagem troca o quente por azul/verde
    r=np.random.default_rng(12);o=c.astype(float);B=64
    for y in range(0,c.shape[0],B):
        for x in range(0,c.shape[1],B):
            k=r.random();p=o[y:y+B,x:x+B];R,Gg,Bb=p[...,0].copy(),p[...,1].copy(),p[...,2].copy();q=(R>Bb+50)
            if k<.38:n=np.dstack([Bb*.6,Gg*.55+30,R])
            elif k<.66:n=np.dstack([Bb*.5+20,R*.9,Bb*.5+Gg*.25])
            else:continue
            p[q]=n[q]
    return np.clip(o,0,255).astype(np.uint8)
col=esfria(col)
def roda(S,G,seed,forca=1.,dens=1.,chao=None,ris=2.):
    h,w=S.shape;Z=np.zeros((h,w));C=np.zeros((h,w,4),np.uint8);o=[]
    for q in range(N):o.append(gosma.infecta(C,Z,Z,Z,G,col,q=q,n=N,seed=seed,S=S,forca=forca,dens=dens,chao=chao,ris=ris,seg=2)[0])
    return o
def mede(o,nome):
    v=[]
    for i in range(N):
        a,b=o[i].astype(int),o[(i+1)%N].astype(int);m=(a[...,3]>0)|(b[...,3]>0);v.append(100*((np.abs(a-b).max(-1)>24)&m).sum()/m.sum())
    f=np.array(o);g=f[f[...,3]>0][:,:3].astype(int);mx=g.max(1);cor=(mx-g.min(1)>50)&(mx>70);br=~cor&(mx>90);ar=[100*(np.abs(o[i].astype(int)-o[(i+1)%N].astype(int)).max(-1)>24).mean() for i in range(N)];print(nome,'muda na gosma %.1f..%.1f%% (media %.1f), na area %.1f..%.1f%%'%(min(v),max(v),np.mean(v),min(ar),max(ar)),'preto %.0f cor %.0f claro %.0f'%(100*(~cor&~br).mean(),100*cor.mean(),100*br.mean()))
def poca():
    X0,Y0,W,H=-200,500,1400,540;w,h=W//2,H//2;S=np.zeros((h,w));G=np.zeros((h,w));r=np.random.default_rng(4)
    px=[-200,0,200,420,640,780,880,980,1070,1130];ph=[300,290,262,240,206,140,92,54,30,14];x=0
    while x<w:                                                                    # degraus LARGOS e baixos nas pontas, mais irregular no alto
        l=int(r.integers(14,40));mx=X0+2*(x+l/2);al=np.interp(mx,px,ph)*(1+.16*(r.random()-.5));fb=970+int(r.integers(0,4))*8
        if mx<1130:S[max(0,int((fb-al-Y0)/2)):int((fb-Y0)/2),x:x+l]=1
        x+=l
    yy,xx=np.mgrid[0:h,0:w];topo=S.argmax(0);G=np.where(np.abs(yy-topo[None])<26,1.,.15)*np.interp(X0+2*xx,[-200,700,1000,1130],[1,1,.45,.15]);return roda(S,G,11,1.15,.92,chao=int((1006-Y0)/2)//2*2,ris=5),(X0,Y0)
def borr(d,l,r):
    for X,Y,a,b in l:
        p=[(X+np.cos(t)*a*(.75+.45*r.random()),Y+np.sin(t)*b*(.75+.45*r.random())) for t in np.linspace(0,6.28,11)[:-1]];d.polygon(p,fill=255)
def mancha(X0,Y0,W,H,l,seed):
    im=Image.new('L',(W//2,H//2));borr(ImageDraw.Draw(im),[((x-X0)/2,(y-Y0)/2,a/2,b/2) for x,y,a,b in l],np.random.default_rng(seed));S=np.array(im)/255.
    return roda(S,np.ones_like(S)*.8,seed,1.,.8),(X0,Y0)
def riscos():
    X0,Y0,W,H=300,820,2100,430;w,h=W//2,H//2;o=[]
    for q in range(N):
        r=np.random.default_rng(900+q);a=np.zeros((h,w,4),np.uint8)
        for _ in range(120):
            y=int(h*r.random()**.8);x=int(w*r.random()**1.35);l=int((8+26*r.random())*(.6+.9*y/h));e=1 if r.random()<.6 or y<h*.4 else 2;k=r.random()
            c=(12,10,16,255) if k<.72 else (96,90,100,255) if k<.93 else (gosma.FUNDO[1]*4).tolist()+[255];a[y:y+e,x:x+l]=c
        o.append(a)
    return o,(X0,Y0)
def quadros(p,n):return [np.array(Image.open(f'{T}/{p}{i}.png').convert('RGBA')) for i in range(n)]
P={}
for n,f in dict([('gosma-poca',poca),('gosma-parede',lambda:mancha(640,-100,720,460,[(840,-20,170,80),(815,90,60,110),(980,-10,120,56),(1130,-40,90,44),(870,60,70,70)],23)),
  ('gosma-porta',lambda:mancha(60,-100,420,520,[(215,40,84,100),(196,190,44,80),(120,10,80,46)],37)),('gosma-balcao',lambda:mancha(860,460,300,400,[(958,572,40,36),(962,650,34,60),(972,760,30,60)],41)),('riscos-chao',riscos)]).items():
    o,pos=f();mede(o,n);print(empacota([(n,[(a,1) for a in o])],D+n));P[n]=pos;Image.fromarray(o[0]).save(f'{T}/{n}.png')
o=quadros('tv',4);print(empacota([('tv chuvisco',[(o[i],2) for i in(0,1,3,0,1,3,1,0,3,1,2,0)])],D+'tv'))
o=quadros('po',12);print(empacota([('poeira',[(a,4) for a in o])],D+'poeira'))
json.dump(P,open(T+'/pos.json','w'))
