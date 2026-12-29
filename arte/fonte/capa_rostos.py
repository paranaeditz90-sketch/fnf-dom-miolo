"""Os tres rostos da capa do Freeplay (Rilley, LM, Chaz), na posicao dos protagonistas do poster de Detroit: Become Human.
Desenho em curvas, 8x maior, e depois cada pixel fica com a cor que mais aparece nele: sai pixel art sem borrao. Medidas em pixels do desenho; (0,0) = entre os olhos."""
import numpy as np
from PIL import Image,ImageDraw
SS=8
class Tela:
    def __init__(s,n,m):s.n,s.m=n,m;s.a=np.zeros((m*SS,n*SS),np.uint8);s.pal=[(0,0,0,0)];s.dono=np.zeros((m*SS,n*SS),np.uint8)
    def cor(s,c):
        c=tuple(c)+((255,) if len(c)==3 else ())
        if c not in s.pal:s.pal.append(c)
        return s.pal.index(c)
    def sai(s,a=None,k=None):                                          # moda de cada bloco 8x8
        a=s.a if a is None else a;k=len(s.pal) if k is None else k
        b=a.reshape(s.m,SS,s.n,SS).transpose(0,2,1,3).reshape(s.m,s.n,-1);c=np.stack([(b==i).sum(-1) for i in range(k)],-1);return c.argmax(-1)
class Boneco:
    dobra=False                                                        # ligado: o que passa de x=-17 e apertado contra a cabeca (orelha, laco)
    """cx,cy = entre os olhos na tela; k = escala; g = inclinacao da cabeca em graus"""
    def __init__(s,t,quem,cx,cy,k=1.,g=0.,junta=1.):s.t,s.q,s.cx,s.cy,s.k,s.j=t,quem,cx,cy,k,junta;a=np.radians(g);s.co,s.se=np.cos(a),np.sin(a)
    def P(s,pts):
        p=np.array([q[:2] for q in pts],float)
        if s.dobra:p[:,0]=np.where(p[:,0]<-17,-17+(p[:,0]+17)*s.j,p[:,0])
        return np.stack([s.cx+s.k*(p[:,0]*s.co-p[:,1]*s.se),s.cy+s.k*(p[:,0]*s.se+p[:,1]*s.co)],1)*SS
    def curva(s,pts,fecha=True):                                      # Catmull-Rom; ponto com 3o valor = bico
        p=s.P(pts);n=len(p);o=[];r=range(n if fecha else n-1);bico=[len(q)>2 for q in pts]
        for i in r:
            b,c=p[i],p[(i+1)%n];a=p[(i-1)%n] if fecha or i>0 else b;d=p[(i+2)%n] if fecha or i+2<n else c
            m1=(0 if bico[i] else .5)*(c-a);m2=(0 if bico[(i+1)%n] else .5)*(d-b)
            for u in np.linspace(0,1,14,endpoint=False):o.append((2*u**3-3*u*u+1)*b+(u**3-2*u*u+u)*m1+(-2*u**3+3*u*u)*c+(u**3-u*u)*m2)
        if not fecha:o.append(p[-1])
        return [tuple(q) for q in o]
    def masc(s,pts,liso=True):
        m=Image.new('1',s.t.a.shape[::-1],0);ImageDraw.Draw(m).polygon(s.curva(pts) if liso else [tuple(q) for q in s.P(pts)],1);return np.array(m)
    def traco(s,pts,larg,liso=True):
        m=Image.new('1',s.t.a.shape[::-1],0);d=ImageDraw.Draw(m);q=s.curva(pts,False) if liso else [tuple(v) for v in s.P(pts)];w=max(1,int(round(larg*SS*s.k)));d.line(q,1,w)
        for x,y in q:d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),1)
        return np.array(m)
    def pinta(s,m,c,dentro=None):
        if dentro is not None:m=m&dentro
        s.t.a[m]=s.t.cor(c);s.t.dono[m]=s.q;return m
    def forma(s,pts,c,fio=None,larg=1.4,liso=True):                    # preenche e contorna por fora
        m=s.masc(pts,liso)
        if fio is not None:
            i=Image.new('1',s.t.a.shape[::-1],0);d=ImageDraw.Draw(i);q=s.curva(pts) if liso else [tuple(v) for v in s.P(pts)];w=int(round(2*larg*SS*s.k));d.line(q+q[:2],1,w,joint='curve')
            for x,y in q[::3]:d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),1)
            s.pinta(np.array(i)|m,fio)
        s.pinta(m,c);return m
    def risca(s,pts,c,larg=1.2,dentro=None,liso=True):return s.pinta(s.traco(pts,larg,liso),c,dentro)
    def olho(s,x,y,w,h,branco,branco_s,iris,iris_s,pup,fio,cai=1.2,vira=0.,lado=1):
        """palpebra reta e pesada em cima, como nos desenhos do autor; a iris fica no meio: olha para quem ve"""
        a,b=w/2,h/2;p=[(x-a,y-b+cai*(lado<0),1),(x+a,y-b+cai*(lado>0),1),(x+a+.3,y+b*.15),(x+a*.62,y+b),(x-a*.62,y+b),(x-a-.3,y+b*.15)]
        m=s.masc(p);i=Image.new('1',s.t.a.shape[::-1],0);d=ImageDraw.Draw(i);q=s.curva(p);z=int(round(2*1.25*SS*s.k));d.line(q+q[:2],1,z);s.pinta(np.array(i)|m,fio)
        s.pinta(m,branco);s.pinta(s.masc([(x-a-2,y-b-3,1),(x+a+2,y-b-3,1),(x+a+2,y-b+cai*(lado>0)+h*.30,1),(x-a-2,y-b+cai*(lado<0)+h*.30,1)]),branco_s,m)
        r=h*.60;I=[(x+vira+r*np.cos(t)*.92,y-h*.08+r*np.sin(t)) for t in np.linspace(0,2*np.pi,16,endpoint=False)];n=s.pinta(s.masc(I),iris,m)
        s.pinta(s.masc([(x-a-2,y-b-3,1),(x+a+2,y-b-3,1),(x+a+2,y-h*.04,1),(x-a-2,y-h*.04,1)]),iris_s,n)
        r*=.44;s.pinta(s.masc([(x+vira+r*np.cos(t)*.9,y-h*.06+r*1.15*np.sin(t)) for t in np.linspace(0,2*np.pi,12,endpoint=False)]),pup,n)
        s.risca([(x-a-.9,y-b+cai*(lado<0)-.5),(x+a+.9,y-b+cai*(lado>0)-.5)],fio,2.3,liso=False);return m
def troca(q,pares):return q

# ------------------------------------------------------------------ LM
def lm(t,cx,cy,k=1.,g=0.,junta=1.):
    b=Boneco(t,2,cx,cy,k,g,junta);F,S,L,O=(60,43,47),(41,29,35),(78,58,61),(15,11,19)
    # corpo: pescoco e ombros
    c=b.forma([(-11,12),(-15,22),(-24,29),(-29,42),(-31,62,1),(33,62,1),(31,42),(26,29),(17,22),(13,12)],F,O)
    b.pinta(b.masc([(-14,14),(14,14),(16,23),(6,27),(-8,26),(-16,23)]),S,c);b.pinta(b.masc([(20,26),(34,40),(36,64),(22,64),(19,44)]),S,c)
    b.risca([(-19,34),(-21,46),(-20,62)],O,1.3,c);b.risca([(20,36),(22,48),(21,62)],O,1.3,c)
    for q in([(3,31),(10,31),(10,36),(6,36.6)],[(6,37),(10,37),(10,43),(3,43)]):b.risca(q,(196,150,164),1.9,c,liso=False)       # o 3 do peito
    # orelha de la
    e=b.forma([(16,-20),(25,-20),(33,-10),(36,3),(34,15),(28,20),(23,15),(22,4)],S,O);b.pinta(b.masc([(24,-16),(31,-8),(33,3),(29,4),(24,-6)]),F,e)
    # tufos do alto
    for q in([(-8,-24),(-6,-33,1),(-1,-25)],[(0,-24),(3,-33),(11,-43,1),(12,-36),(12,-32),(18,-30,1),(16,-22)],[(-17,-21),(-22,-28,1),(-12,-25)]):b.forma(q,F,O)
    h=b.forma([(-24,-10),(-19,-21),(-8,-26.5),(4,-27),(16,-23),(24,-12),(26.5,1),(23,12),(13,17.5),(1,19),(-12,17.5),(-22,12),(-26,1)],F,O)
    b.pinta(b.masc([(0,-23),(3,-31),(9,-38),(10,-32),(12,-27),(15,-24),(12,-20)]),F)
    # luz de cima e sombra do queixo
    b.pinta(b.masc([(-15,-22),(-5,-25.4),(6,-25.8),(15,-22),(9,-22.6),(0,-23),(-8,-21)]),L,h);b.pinta(b.masc([(4,-31),(9.4,-39),(9,-33),(8,-28)]),L)
    b.pinta(b.masc([(26,0),(24,12),(13,18),(0,19.4),(-13,18),(-23,12),(-14,15),(0,16.4),(12,15),(20,10)]),S,h)
    b.pinta(b.masc([(20,-14),(28,-6),(28,12),(20,16),(23,4)]),S,h)
    # orelha de ca, com o curativo
    b.dobra=True
    e=b.forma([(-13,-22),(-22,-22),(-30,-14),(-36,-2),(-38,10),(-35,20),(-28,23),(-21,19),(-18,9),(-17.5,-3),(-14.5,-13)],F,O)
    b.pinta(b.masc([(-17,-20),(-14,-14),(-18,-2),(-19,10),(-23,18),(-24,4),(-21,-8)]),S,e);b.pinta(b.masc([(-24,-20),(-31,-10),(-34,-1),(-31,-3),(-27,-12)]),L,e)
    B,Bs,Bo=(238,228,206),(206,190,164),(146,126,110)
    e=b.forma([(-39.5,3),(-30,0.4),(-17,3),(-17,11),(-19,18),(-24,21.4),(-31,22),(-38,18.6),(-40.5,11)],B,O)
    for q in([(-40,8),(-30,6),(-17,8.4)],[(-40,13.4),(-30,11.6),(-17.6,13.6)],[(-39,18),(-29,16.8),(-19,18.4)]):b.risca(q,Bs,1.5,e)
    b.pinta(b.masc([(-21,1),(-16,2),(-17,12),(-20,19),(-25,22),(-23,12)]),Bs,e)
    b.pinta(b.masc([(-36,6),(-31,4.6),(-29,7,1),(-25,6.4),(-26.4,10),(-28.6,11.4,1),(-29,17.6),(-31,17.6),(-31.4,12.6,1),(-35.4,12.4)]),(176,40,52),e);b.pinta(b.masc([(-34,7),(-31,6.4),(-30,9),(-32.6,10.6)]),(120,22,36),e);b.risca([(-23,11),(-23,13)],(176,40,52),1.4,e)
    b.forma([(-37,20),(-40,26),(-38.6,30,1),(-36,26),(-33.4,22)],B,O,1.1);b.dobra=False
    # rosto
    kw=dict(branco=(244,232,238),branco_s=(206,178,192),iris=(192,156,212),iris_s=(140,104,160),pup=(66,42,86),fio=O)
    b.olho(-10.6,0,15.6,10.6,lado=-1,vira=.7,**kw);b.olho(13,0,13,10.6,lado=1,vira=-.2,**kw)
    b.risca([(-17,-9.4),(-6,-8)],S,1.6,h);b.risca([(9,-8),(18.4,-9.4)],S,1.6,h)
    b.pinta(b.masc([(1,7.4),(5.4,7.4),(4.6,9.8),(3.2,10.6),(1.8,9.8)]),O);b.risca([(-.6,13.6),(3.2,13.2),(7.4,13.8)],O,1.4)
    M=(190,150,160)
    for q in([(5.4,-19.4),(5,-13.4)],[(-.6,-15.4),(2.2,-11.6)],[(11,-15.6),(8.8,-11.8)]):b.risca(q,M,1.8,h)
    for q in([(-15,-13.4),(-9.4,-18.6)],[(-11,-12.2),(-6.4,-16.6)]):b.risca(q,(158,62,78),1.3,h)
    b.risca([(17.6,8.4),(21.6,6.2)],(158,62,78),1.3,h)
    return b

# ------------------------------------------------------------------ Chaz
def chaz(t,cx,cy,k=1.,g=0.,junta=1.):
    b=Boneco(t,3,cx,cy,k,g,junta);F,S,L,O=(40,50,220),(26,29,152),(78,96,246),(10,10,32)
    c=b.forma([(-11,12),(-15,22),(-24,29),(-29,42),(-31,62,1),(33,62,1),(31,42),(26,29),(17,22),(13,12)],F,O)
    b.pinta(b.masc([(-14,14),(14,14),(16,23),(6,27),(-8,26),(-16,23)]),S,c);b.risca([(-19,34),(-21,46),(-20,62)],O,1.3,c);b.risca([(20,36),(22,48),(21,62)],O,1.3,c)
    for q in([(3,31),(10,31),(10,36),(6,36.6)],[(6,37),(10,37),(10,43),(3,43)]):b.risca(q,(240,228,206),1.9,c,liso=False)
    b.forma([(16,-20),(25,-20),(33,-10),(36,3),(34,15),(28,20),(23,15),(22,4)],S,O)
    # laco atras
    b.dobra=True
    l=b.forma([(-25,-12),(-29,-20),(-37,-25),(-42,-20),(-39,-13),(-42,-6),(-38,-1),(-31,-3)],F,O);b.pinta(b.masc([(-27,-10),(-34,-13),(-39,-13),(-41,-6),(-38,-1),(-31,-3)]),S,l);b.dobra=False
    for q in([(-9,-24),(-10,-31),(-3,-34,1),(-1,-28),(2,-24)],[(1,-24),(4,-34),(12,-44,1),(14,-36),(15,-30),(19,-28,1),(17,-22)]):b.forma(q,F,O)
    h=b.forma([(-24,-10),(-19,-21),(-8,-26.5),(4,-27),(16,-23),(24,-12),(26.5,1),(23,12),(13,17.5),(1,19),(-12,17.5),(-22,12),(-26,1)],F,O)
    b.pinta(b.masc([(1,-23),(4,-32),(10,-39),(11.6,-33),(13,-28),(15,-24),(12,-20)]),F);b.pinta(b.masc([(4.6,-32),(10.4,-40),(10,-34),(9,-28)]),L)
    b.pinta(b.masc([(26,0),(24,12),(13,18),(0,19.4),(-13,18),(-23,12),(-14,15),(0,16.4),(12,15),(20,10)]),S,h)
    # faixa na testa
    B,Bs=(240,232,212),(208,194,168)
    f=b.forma([(-24.6,-13),(-20,-21),(-8,-24.6),(5,-25),(17,-21.6),(25.4,-12),(26.6,-6.4),(14,-11.4),(1,-12.8),(-12,-11.8),(-26,-6)],B,O,1.2)
    for q in([(-25,-10),(-10,-16.4),(4,-17),(17,-14.6),(26,-9)],[(-22,-17),(-8,-20.6),(5,-21),(17,-18),(24,-13)]):b.risca(q,Bs,1.4,f)
    b.pinta(b.masc([(-13,-20.6),(-8,-23.4),(-2,-22),(1,-20,1),(-1,-17),(-4,-16.4,1),(-4.6,-11.4),(-6.6,-11.4),(-7,-16.4,1),(-10,-16),(-11,-12.6),(-12.6,-13)]),(176,40,52),f);b.pinta(b.masc([(-10,-20.4),(-6,-21),(-4,-18.6),(-8,-17.6)]),(120,22,36),f);b.pinta(b.masc([(3,-17.4),(5.4,-18),(5.4,-15.8),(3.4,-15.4)]),(176,40,52),f)
    # orelha de ca, por cima da faixa
    b.dobra=True
    e=b.forma([(-13,-20),(-22,-21),(-30,-14),(-36,-2),(-38,10),(-35,20),(-28,23),(-21,19),(-18,9),(-17.5,-3),(-14.5,-12)],F,O)
    b.pinta(b.masc([(-17,-18),(-14,-13),(-18,-2),(-19,10),(-23,18),(-24,4),(-21,-8)]),S,e);b.pinta(b.masc([(-24,-19),(-31,-10),(-34.6,0),(-31.6,-2),(-27,-11)]),L,e)
    for q in([(-35,9),(-28,2)],[(-34,14),(-26,6)],[(-31,17),(-26,12)]):b.risca(q,(236,120,150),1.5,e)
    b.dobra=False
    kw=dict(branco=(246,236,240),branco_s=(204,196,230),iris=(142,86,236),iris_s=(96,50,176),pup=(44,18,96),fio=O)
    b.olho(-10.6,0,15.6,11,lado=-1,vira=.7,**kw);b.olho(13,0,13,11,lado=1,vira=-.2,**kw)
    b.pinta(b.masc([(1.4,7.2),(5,7.2),(5,9.6),(1.4,9.6)],False),(250,246,240));b.risca([(-.6,13.4),(3.2,13.6),(7.4,12.8)],O,1.4)
    return b

# ------------------------------------------------------------------ Rilley
def rilley(t,cx,cy,k=1.,g=0.,junta=1.):
    b=Boneco(t,1,cx,cy,k,g,junta);F,S,L,O=(138,24,38),(92,14,30),(178,44,54),(30,6,16)
    c=b.forma([(-11,12),(-14,22),(-21,29),(-26,42),(-28,62,1),(30,62,1),(28,42),(23,29),(16,22),(13,12)],F,O)
    b.pinta(b.masc([(-14,14),(14,14),(16,23),(6,27),(-8,26),(-15,23)]),S,c);b.risca([(-17,34),(-19,46),(-18,62)],O,1.3,c);b.risca([(18,36),(20,48),(19,62)],O,1.3,c)
    for q in([(3,31),(10,31),(10,36),(6,36.6)],[(6,37),(10,37),(10,43),(3,43)]):b.risca(q,(244,230,206),1.9,c,liso=False)
    for q,i in(([(-23,-6),(-26,-22),(-25,-37),(-20,-45,1),(-11,-37),(-3,-24)],[(-20,-14),(-22,-26),(-19.6,-37,1),(-12,-29),(-8,-22)]),([(7,-24),(14,-37),(23,-45,1),(28,-37),(28,-22),(24,-6)],[(12,-22),(17,-31),(22,-37,1),(24.4,-26),(22,-14)])):
        e=b.forma(q,F,O);b.pinta(b.masc(i),S,e)
    # bochechas de pelo
    for q in([(-19,-2),(-34,-3,1),(-27,3),(-37,8,1),(-27,10),(-32,18,1),(-19,17),(-12,12)],[(20,-2),(32,-3,1),(27,3),(35,8,1),(26,10),(30,17,1),(18,17),(12,12)]):b.forma(q,F,O)
    h=b.masc([(-24,-10),(-19,-19),(-8,-24),(3,-24.6),(14,-22),(23,-12),(25.6,0),(22,11),(13,17),(1,18.6),(-11,17),(-21,11),(-25,0)])
    i=Image.new('1',t.a.shape[::-1],0);p=[(-23,-11),(-18,-19.6),(-8,-24.4),(3,-25),(14,-22.4),(22.6,-12)];b.risca(p,O,2.4);b.pinta(h,F)
    b.risca([(1,19.4),(-11,17.8),(-17,15.4)],O,1.4);b.risca([(1,19.4),(13,17.8),(18,15)],O,1.4)
    b.pinta(b.masc([(-14,-20.6),(-5,-23),(5,-23.4),(14,-20),(8,-20.4),(0,-20.8),(-8,-19)]),L,h)
    b.pinta(b.masc([(25,0),(22,11),(13,17.4),(0,18.8),(-12,17.4),(-21,11),(-13,14),(0,15.4),(12,14),(19,9)]),S,h)
    kw=dict(branco=(248,236,218),branco_s=(214,190,176),iris=(138,88,240),iris_s=(94,52,184),pup=(44,18,92),fio=O)
    b.olho(-10.6,1,15.6,9,lado=-1,vira=.7,cai=1.6,**kw);b.olho(13,1,13,9,lado=1,vira=-.2,cai=1.6,**kw)
    b.pinta(b.masc([(1,7),(5.4,7),(4.4,9.2),(3.2,10),(2,9.2)]),(232,120,140));b.risca([(-.4,13),(3.2,12.8),(7,13.4)],O,1.4)
    M=(246,232,204)
    for q in([(4,-19),(3.6,-13)],[(-3,-16.4),(.2,-11.8)],[(10.6,-16.4),(7.6,-11.8)]):b.risca(q,M,1.8,h)
    b.pinta(b.masc([(2,-10.6),(5.4,-10.6),(5.4,-7.4),(2,-7.4)],False),M)
    return b
def rgba(t):
    i=t.sai();return np.array(t.pal,np.uint8)[i],t.sai(t.dono,4)
if __name__=='__main__':
    import sys
    o=[]
    for f in(rilley,lm,chaz):
        t=Tela(96,96);f(t,48,50);a,_=rgba(t);b=np.zeros((96,96,3),np.uint8)+np.array((122,132,142),np.uint8);m=a[...,3]>0;b[m]=a[m][:,:3];o.append(b)
    i=Image.fromarray(np.concatenate(o,1));i.resize((i.width*6,i.height*6),0).save(sys.argv[1])
