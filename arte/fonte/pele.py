# Recorta as cabecas dos sprites do dono (LM, Chaz, Rilley, Urso) em pecas de pixel: cranio, orelhas, laco, olhos, focinho. Nada e redesenhado: so separado.
import json,os,numpy as np
from PIL import Image
AQ=os.path.dirname(os.path.abspath(__file__))+'/'
ab=lambda n:np.array(Image.open(AQ+f'sprites/{n}.png').convert('RGBA')).astype(np.uint32)
pk=lambda a:np.where(a[...,3]>0,a[...,0]|a[...,1]<<8|a[...,2]<<16|0xff000000,0).astype(np.uint32)
cor=lambda h:int(h[4:6]+h[2:4]+h[0:2],16)|0xff000000
def peca(m):                                                       # devolve recorte {w,h,x,y,p}
    ys,xs=np.nonzero(m);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return dict(x=int(x0),y=int(y0),w=int(x1-x0),h=int(y1-y0),p=[int(v) for v in m[y0:y1,x0:x1].ravel()])
def lin(y,ks):ks=sorted(ks);return float(np.interp(y,[k[0] for k in ks],[k[1] for k in ks]))
def so(a,m):r=a.copy();r[~m]=0;return r
def esp(m):return m[:,::-1].copy()                                 # originais olham para a direita; no mod LM, Chaz e Rilley olham para a esquerda
def olho(a,cores,cx):                                              # so o miolo do olho; o contorno e refeito na hora
    r=np.zeros_like(a);x0,y0,x1,y1=cx;s=a[y0:y1+1,x0:x1+1];k=np.isin(s,[cor(c) for c in cores]);r[y0:y1+1,x0:x1+1][k]=s[k];return r
O={}
def monta(n,arq,pelo,tinta,ate,orN,orL,tras,apaga,olN,olL,cores,boca,nariz,mand,piv,extra=None,atras=False):
    a=pk(ab(arq));H,W=a.shape;Y,X=np.mgrid[0:H,0:W];cab=(a>0)&(Y<=ate)
    if extra is not None:cab&=~extra(X,Y)
    P,T=cor(pelo),cor(tinta);mN=np.zeros_like(cab);mL=np.zeros_like(cab)
    for y in range(H):
        for M,F in((mN,orN),(mL,orL)):
            if F and y in F:x0,x1=F[y];M[y,x0:x1+1]=True
    mN&=cab;mL&=cab;c=so(a,cab&~mN&~mL)
    for x0,y0,x1,y1 in apaga:
        s=c[y0:y1+1,x0:x1+1];s[s>0]=P
    for k in tras or[]:                                            # nuca escondida embaixo da orelha
        for y in range(H):
            if min(p[0] for p in k)<=y<=max(p[0] for p in k):
                xb=int(round(lin(y,k)));z=(X[y]>=xb)&mN[y];c[y,z]=P;c[y,(X[y]==xb)&mN[y]]=T
    eN,eL=so(a,mN),so(a,mL)
    f=(lambda m:m) if n=='urso' else esp;fx=(lambda x:x) if n=='urso' else (lambda x:W-1-x)
    d=dict(W=W,H=H,atras=atras,mand=mand,cranio=peca(f(c)),olhoN=peca(f(olho(a,cores,olN))),olhoL=peca(f(olho(a,cores,olL))),boca=[fx(boca[0]),boca[1]],nariz=nariz and[fx(nariz[0]),nariz[1]],pelo=P,tinta=T)
    if mN.any():d['orN']=peca(f(eN));d['pN']=[fx(piv[0][0]),piv[0][1]]
    if mL.any():d['orL']=peca(f(eL));d['pL']=[fx(piv[1][0]),piv[1][1]]
    O[n]=d;return a,cab
R=lambda y0,y1,x0,x1:{y:(x0,x1) for y in range(y0,y1+1)}
# LM
oN={**{y:(8,x) for y,x in zip(range(20,25),(24,23,23,22,22))},**R(25,36,8,21)}
monta('lm','lm_neutro','38272f','100a15',36,oN,{**R(20,24,44,50),**R(25,36,45,50)},[[(20,12),(24,15),(28,16),(32,18),(35,21),(36,23)]],
      [(22,24,36,31),(39,23,44,31),(36,31,40,33)],(22,24,36,31),(39,24,44,31),'f5e3e9 926da2 bd99ca d4b8c1 caa3af b995c9 f9e8ee d0afba'.split(),(37,33),None,33,((22,19),(46,20)))
# Chaz: laco fica preso atras do cranio
oN={22:(17,30),23:(17,30),24:(17,30),25:(17,29),26:(17,28),27:(17,28),28:(17,27),29:(17,27),30:(17,27),31:(17,26),32:(17,26),**R(33,41,14,26)}
monta('chaz','chaz','2830da','0e0a22',41,oN,None,[[(20,17),(25,19),(30,21),(35,22),(38,23),(41,26)]],
      [(27,29,41,36),(44,29,49,35),(42,36,42,36),(41,38,42,38)],(29,30,41,36),(44,30,49,35),'f2e2e8 8350e8'.split(),(41,38),(42,36),38,((25,21),))
# ---- machucados leves do LM e do Chaz: faixa enrolada na orelha de perto (gruda na peca da orelha, entao acompanha todas as poses) e um arranhao na testa
def abre(n,k):q=O[n][k];r=np.zeros((O[n]['H'],O[n]['W']),np.uint32);r[q['y']:q['y']+q['h'],q['x']:q['x']+q['w']]=np.array(q['p'],np.uint32).reshape(q['h'],q['w']);return r
def viz(m):r=m.copy();r[1:]|=m[:-1];r[:-1]|=m[1:];r[:,1:]|=m[:,:-1];r[:,:-1]|=m[:,1:];return r
def faixa(n,xc,yc,alt,k,sangue,ponta):
    """faixa: centro (xc,yc), altura, inclinacao k, mancha de sangue e a pontinha solta"""
    a=abre(n,'orN');H,W=a.shape;Y,X=np.mgrid[0:H,0:W];T=O[n]['tinta'];f=np.zeros(a.shape,bool);pelo=(a>0)&(a!=T);E=np.zeros(a.shape);D_=np.zeros(a.shape)
    for y in range(H):                                              # largura da orelha em cada linha (sem o vao escuro perto do rosto), 1 px mais gorda de cada lado
        l=np.nonzero(pelo[y]&(X[y]>=xc-7))[0]
        if len(l):f[y,l.min()-(l.min()>xc-7):l.max()+2]=True;E[y]=l.min();D_[y]=l.max()+1
    u=(X-xc)/np.maximum(1,(D_-E)/2.);v=(Y-yc)+(X-xc)*k+1.6*u*u-.8;f&=(np.abs(v)<=alt/2)&(Y>=yc-4);b=viz(f)&~f;a[b]=T      # curva: a faixa da a volta na orelha
    volta=np.floor(v+alt/2);claro,meio,esc,fundo=cor('fbf4e6'),cor('ece0cc'),cor('cdbba2'),cor('a8947c')
    c=np.where(volta%3==2,esc,np.where(volta%3==0,claro,meio));lado=(X-E)/np.maximum(1,D_-E);c=np.where(lado>.8,np.where(c==esc,fundo,np.where(c==claro,meio,esc)),c);c=np.where((lado<.12)&(c==claro),meio,c);a[f]=c[f]
    for x,y,h in sangue:a[y,x]=cor(h)
    for y,l in ponta:
        for x,h in l:a[y,x]=T if h=='T' else cor(h)
    O[n]['orN']=peca(a)
def arranhao(n,pts):
    a=abre(n,'cranio')
    for x,y,h in pts:a[y,x]=cor(h)
    O[n]['cranio']=peca(a)
_c,_s='f3eadb','cfbda6'
faixa('lm',37,29,8,-.12,[(35,28,'d98a86'),(36,28,'b23a4a'),(37,28,'b23a4a'),(36,29,'8e2636'),(37,29,'b23a4a'),(38,29,'d98a86'),(37,30,'d98a86')],[(32,[(43,'T'),(44,'T')]),(33,[(42,'T'),(43,_c),(44,_c),(45,'T')]),(34,[(43,'T'),(44,_s),(45,_c),(46,'T')]),(35,[(43,'T'),(44,_c),(45,'T')]),(36,[(42,'T'),(43,_s),(44,_c),(45,'T')]),(37,[(43,'T'),(44,'T')])])
arranhao('lm',[(26,13,'b0566a'),(25,14,'b0566a'),(24,15,'b0566a'),(23,16,'7e3346'),(29,14,'7e3346'),(28,15,'b0566a'),(27,16,'b0566a'),(26,17,'7e3346')])
def testa(n,x0,x1,yc,alt,arco,sangue):
    """faixa em volta da testa: passa por baixo da orelha, engorda 1 px para fora da cabeca"""
    a=abre(n,'cranio');H,W=a.shape;Y,X=np.mgrid[0:H,0:W];T=O[n]['tinta'];u=(X-(x0+x1)/2)/((x1-x0)/2);v=(Y-yc)-arco*u*u+.0*X;f=(np.abs(v)<=alt/2)&(X>=x0)&(X<=x1);cab=a>0;g=cab.copy();g[:,:-1]|=cab[:,1:];g[:,1:]|=cab[:,:-1];f&=g
    b=viz(f)&~f&(X<=x1);a[b]=T;volta=np.floor(v+alt/2+(X-x0)*.13);claro,meio,esc=cor('fbf4e6'),cor('ece0cc'),cor('cdbba2');c=np.where(volta%3==2,esc,np.where(volta%3==0,claro,meio));c=np.where((u<-.84)&(c!=claro),esc,c);a[f]=c[f]
    for x,y,h in sangue:a[y,x]=cor(h)
    O[n]['cranio']=peca(a)
testa('chaz',12,46,20,6,2.2,[(28,18,'d98a86'),(29,18,'b23a4a'),(30,18,'d98a86'),(28,19,'b23a4a'),(29,19,'8e2636'),(30,19,'b23a4a'),(29,20,'b23a4a'),(30,20,'d98a86'),(29,21,'d98a86')])
def risca(n,k,pts):
    a=abre(n,k)
    for x,y,h in pts:a[y,x]=cor(h)
    O[n][k]=peca(a)
risca('chaz','orN',[(x,22,'14125c') for x in range(34,47)]+[(45,31,'f07a90'),(44,32,'f07a90'),(43,33,'f07a90'),(42,34,'c04a78'),(46,34,'c04a78'),(45,35,'f07a90'),(44,36,'f07a90')])
# Rilley: orelhas em pe, atras do cranio
nN={**R(7,14,18,34),15:(18,33),16:(18,31),17:(18,30),18:(18,28),19:(18,27),20:(18,26),21:(18,26),22:(18,25),23:(18,25),24:(18,24),25:(18,24),26:(18,23),27:(20,23),28:(21,23)}
nL={**R(6,14,35,52),15:(36,52),16:(41,52),17:(43,52),18:(45,52),19:(46,52),20:(46,52),21:(47,52),22:(48,52),23:(48,52),**R(24,28,49,52)}
monta('rilley','rilley','7c1424','1c060c',40,nN,nL,None,[(27,30,39,35),(43,30,48,34),(42,35,42,35),(41,37,42,37)],(29,31,39,35),(43,31,48,34),'f2e4d6 8350e8'.split(),(41,37),(42,35),37,((26,24),(45,22)),extra=lambda X,Y:(X<16)|((Y>=37)&(X<17))|((Y>=38)&(X<20)),atras=True)
# Urso (sprite da escada, ja olha para a esquerda; no mod ele olha para a direita): cranio do quadro 1 e os rostos dos quadros 1, 8, 9 e 11
def urso():
    a=pk(ab('urso_01'));H,W=a.shape;Y,X=np.mgrid[0:H,0:W];P=cor('8a572b');T=cor('1d0f06')
    v,n=np.unique(a[a>0],return_counts=True);P=int(v[n.argmax()]);T=int(a[23,33])
    cab=(a>0)&((Y<=33)|((Y==34)&(X<=45))|((Y==35)&(X<=44))|((Y==36)&(X<=33)));cab&=~((Y>=36)&(X<24));c=so(a,cab)
    c[20:29,20:43]=P;c[27:36,24:35][c[27:36,24:35]>0]=P;c[22,19:22]=P                                     # apaga rosto
    c[~cab]=0
    f8=pk(ab('urso_08'));foc=np.zeros_like(a);s=f8[29:36,31:42].copy();s[s==P]=0;foc[28:35,24:35]=s
    def ro(arq,dx,dy,x0,y0,x1,y1):
        b=pk(ab(arq));r=np.zeros_like(a);q=b[y0+dy:y1+1+dy,x0+dx:x1+1+dx].copy();cr=[int(k) for k in np.unique(q) if (k&255)>180 and (k>>8&255)>140 and (k>>16&255)<140];q[(q==P)|np.isin(q,cr)]=0;r[y0:y1+1,x0:x1+1]=q;return r
    R_={'triste':ro('urso_01',0,0,20,20,42,28),'aberto':ro('urso_08',7,1,20,18,42,29),'aperta':ro('urso_09',8,-2,20,21,41,31),'dorme':ro('urso_11',7,1,20,25,42,29)}
    d=dict(W=W,H=H,mand=34,boca=[W-1-28,32],nariz=None,pelo=P,tinta=T,rostos={})
    for k,e in R_.items():
        z=c.copy();m=(foc>0);z[m]=foc[m]
        if k in('triste','aberto'):z[27 if k=='triste' else 28,32]=foc[28,32] or z[28,32]
        m=(e>0)&(foc==0);z[m]=e[m];d['rostos'][k]=peca(esp(z))
    d['cranio']=d['rostos']['triste'];O['urso']=d
urso()
json.dump(O,open(AQ+'pele.json','w'))
import sys
if len(sys.argv)>1:
    Wd=Image.new('RGBA',(1900,1000),(120,128,136,255));x=10
    for i,(n,d) in enumerate(O.items()):
        xx=10
        for k in('cranio','orN','orL','olhoN','olhoL'):
            if k in d:
                q=d[k];b=np.array(q['p'],np.uint32).reshape(q['h'],q['w']);im=Image.fromarray(np.dstack([b&255,b>>8&255,b>>16&255,b>>24]).astype(np.uint8)).resize((q['w']*8,q['h']*8),0);Wd.alpha_composite(im,(xx,10+i*330));xx+=im.width+20
    x=10
    for k,q in O['urso']['rostos'].items():
        b=np.array(q['p'],np.uint32).reshape(q['h'],q['w']);im=Image.fromarray(np.dstack([b&255,b>>8&255,b>>16&255,b>>24]).astype(np.uint8)).resize((q['w']*8,q['h']*8),0);Wd.alpha_composite(im,(900+(x%2)*350*0+(len(str(x))*0)+((x-10)//400%2)*330,10+((x-10)//800)*330));x+=400
    Wd.save(sys.argv[1])
