# Padaria em pixel art. Tudo e desenhado direto na grade: 1 pixel = 8 unidades do jogo (o mesmo tamanho de pixel dos bonecos). Mundo: x0=-200, y0=-100
# uso: python3 cenario_px.py PASTA_TEMP
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from PIL import Image,ImageDraw
AQ=os.path.dirname(os.path.abspath(__file__));D=AQ+'/../mod/images/padaria/';T=sys.argv[1] if len(sys.argv)>1 else '/tmp';E=8;K='#1c120d'
B4=(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])+.5)/16
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))+((int(c[7:9],16),) if len(c)>7 else (255,))
class Tela:                                                                # tela em pixels; coordenadas do mundo entram por X()/Y()
    def __init__(s,wx,wy,ww,wh):s.x0,s.y0=wx,wy;s.w,s.h=-(-ww//E),-(-wh//E);s.im=Image.new('RGBA',(s.w,s.h));s.d=ImageDraw.Draw(s.im)
    def X(s,x):return int(round((x-s.x0)/E))
    def Y(s,y):return int(round((y-s.y0)/E))
    def cheio(s,x,y,w,h,c):
        if w>0 and h>0:s.d.rectangle([x,y,x+w-1,y+h-1],fill=hx(c))
    def caixa(s,x,y,w,h,c,som=None,luz=None,k=K):                           # retangulo com contorno de 1 px por fora, sombra embaixo/direita, luz em cima
        s.cheio(x-1,y,w+2,h,k);s.cheio(x,y-1,w,h+2,k);s.cheio(x,y,w,h,c)
        if som:s.cheio(x,y+h-1,w,1,som)
        if luz:s.cheio(x,y,w,1,luz)
    def pol(s,p,c,k=None):s.d.polygon(p,fill=hx(c),outline=hx(k) if k else None)
    def lin(s,p,c,w=1):s.d.line(p,fill=hx(c),width=w)
    def oval(s,x,y,a,b,c,k=None):s.d.ellipse([x-a,y-b,x+a,y+b],fill=hx(c),outline=hx(k) if k else None)
    def spr(s,m,x,y,pal,fl=False):                                          # desenho em letras, centrado em x, base em y
        m=[l for l in m.split('\n') if l.strip()];w=max(map(len,m));x-=w//2;y-=len(m)
        for j,l in enumerate(m):
            for i,c in enumerate(l.ljust(w)[::-1] if fl else l):
                if c in pal and 0<=x+i<s.w and 0<=y+j<s.h:s.im.putpixel((x+i,y+j),hx(pal[c]))
    @property
    def a(s):return np.array(s.im)
    def poe(s,a):s.im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));s.d=ImageDraw.Draw(s.im)
def degrau(v,n,mole=.45):                                                   # quantiza 0..1 em n degraus; pontilha so perto da virada
    h,w=v.shape;b=np.tile(B4,(h//4+1,w//4+1))[:h,:w];q=v*n;f=np.floor(q);r=q-f;return np.clip(f+(r>.5+(b-.5)*mole),0,n)/n
def tinge(t,cor,al,n=5,so=None,mole=.45):                                   # mistura uma cor com forca quantizada (luz quente na esquerda, escuro na direita)
    a=t.a.astype(float);k=degrau(np.clip(al,0,1),n,mole)[...,None];m=(a[...,3]>0) if so is None else so;c=np.array(hx(cor)[:3]);a[...,:3]=np.where(m[...,None],a[...,:3]*(1-k)+c*k,a[...,:3]);t.poe(a)
def campo(t):yy,xx=np.mgrid[0:t.h,0:t.w];return t.x0+(xx+.5)*E,t.y0+(yy+.5)*E   # coordenadas do mundo de cada pixel
rampa=lambda x,ps:np.interp(x,[p[0] for p in ps],[p[1] for p in ps])
FONTE={c:l.split() for c,l in dict(A='.#. #.# ### #.# #.#',B='##. #.# ##. #.# ##.',C='.## #.. #.. #.. .##',D='##. #.# #.# #.# ##.',E='### #.. ##. #.. ###',F='### #.. ##. #.. #..',H='#.# #.# ### #.# #.#',I='# # # # #',L='#.. #.. #.. #.. ###',M='#...# ##.## #.#.# #...# #...#',N='#..# ##.# #.## #..# #..#',O='### #.# #.# #.# ###',P='### #.# ### #.. #..',Q='### #.# #.# ### ..#',R='##. #.# ##. #.# #.#',S='.## #.. .#. ..# ##.',T='### .#. .#. .#. .#.',U='#.# #.# #.# #.# ###',**{'0':'### #.# #.# #.# ###','1':'.# ## .# .# .#','2':'##. ..# .#. #.. ###','3':'##. ..# .#. ..# ##.','5':'### #.. ##. ..# ##.','6':'.## #.. ### #.# ###','7':'### ..# .#. .#. .#.','?':'##. ..# .#. ... .#.',',':'. . . # #',' ':'. . . . .','~':'.#.# #.#. ....'}).items()}
def texto(t,s,x,y,c,al='e',fl=False,sombra=None):
    gl=[FONTE[q] for q in s];w=sum(len(g[0])+1 for g in gl)-1;x0=x if al=='e' else x-w if al=='d' else x-w//2;m=np.zeros((5,w),bool);i=0
    for g in gl:
        for j,l in enumerate(g[:5]):
            for k,q in enumerate(l):m[j,i+k]=q=='#'
        i+=len(g[0])+1
    if fl:m=m[:,::-1]
    for cc,o in(([(sombra,1)] if sombra else [])+[(c,0)]):
        for j,i in zip(*np.nonzero(m)):
            if 0<=x0+i<t.w and 0<=y+j+o<t.h:t.im.putpixel((x0+i,y+j+o),hx(cc))
    return w
# ---- paes (k contorno, h brilho, m casca, d sombra, l miolo, g/G mofo)
P=dict(k=K,h='#f0bd62',m='#d9973f',d='#9a5c22',l='#fbe2a4',w='#f4e0ae',W='#fff3cf',c='#c67f35',g='#5f7a34',G='#a9bb5e',r='#a5331f',y='#ffd36a',v='#8a4a1c',e='#e6b65a')
FRANCES='''
...kkkkk...
.kkhhhhhkk.
khhlllhhmmk
khmmmllmmdk
.kddmmmddk.
..kkkkkkk..'''
FRANCES_M=FRANCES.replace('llmmd','lgGgd').replace('dmmmddk','dmmgGdk')
FORMA='''
..kkk.kkk..
.kcccccccck
kchWWcWWwck
kcWWWWWwwck
.kcWwwwwck.
.kcWwwwwck.
.kcWwwwwck.
.kcwwwwwck.
.kccccccck.
..kkkkkkk..'''
FORMA_M=FORMA.replace('kcWWWWWwwck','kcWWWWGgwck').replace('.kcWwwwwck.\n.kcwwwwwck.','.kcGgwwwck.\n.kcgwwwwck.')
SONHO='''
..kkkkk..
.khhhmmk.
khhhmmmdk
kWWWWwwwk
kmmmmmddk
.kkkkkkk.'''
PUDIM='''
..kkkkk..
.kvvvvvk.
.kvevevk.
.kyeeemk.
kyeeeemmk
kkkkkkkkk'''
def baguete(t,x0,y0,x1,y1,mofo=0):                                          # pao comprido em qualquer angulo, 4 px de grossura
    n=max(abs(x1-x0),abs(y1-y0));deit=abs(x1-x0)>=abs(y1-y0);pts=[(round(x0+(x1-x0)*i/n),round(y0+(y1-y0)*i/n)) for i in range(n+1)];q=lambda x,y,c:0<=x<t.w and 0<=y<t.h and t.im.putpixel((x,y),hx(P[c]))
    for f in(0,1):
        for i,(x,y) in enumerate(pts):
            ex=i in(0,n);g=range(0,3) if ex else range(-1,4)
            for j in g:
                a,b=(x,y+j) if deit else (x+j,y)
                if f==0:q(a,b,'k')
                elif not ex and 0<=j<3:q(a,b,'l' if i%5==2 and j<2 else 'h' if j==0 else 'm' if j==1 else 'd')
    if mofo:x,y=pts[n//3];[q(x+a,y+b,c) for a,b,c in((0,0,'G'),(1,0,'g'),(0,1,'g'),(1,1,'G'),(2,1,'g'))]
AZULEJO='''
nnnnnnnn
nbaaaabn
naabbaan
nabyybaz
nabyybaz
naabbaan
nbaaaabn
nnzzznnn'''.strip().split('\n')
MAD=dict(c='#7a4a26',s='#4d2b13',l='#9c6636')
def parede():
    t=Tela(-200,-100,2600,936);wx,wy=campo(t);r=np.random.default_rng(5)
    # reboco: faixas de cor da luz (esquerda) para a sombra (direita), com virada pontilhada
    cs=np.array([hx(c)[:3] for c in('#ecc983','#dcbb82','#c9b083','#b3a47c','#9d9676','#868470','#717160','#62665a')],float);v=rampa(wx,[(-200,0),(500,.24),(1100,.5),(1700,.76),(2400,1)])+.03*np.sin(wy/70+wx/190)
    i=np.round(degrau(np.clip(v,0,1),7,.5)*7).astype(int);a=np.zeros((t.h,t.w,4));a[...,:3]=cs[i];a[...,3]=255;t.poe(a)
    for _ in range(26):                                                     # manchas chapadas de umidade
        x,y=r.integers(0,t.w),r.integers(0,62);m=Image.new('L',(t.w,t.h));dd=ImageDraw.Draw(m)
        for _ in range(4):a_,b_=x+r.integers(-7,8),y+r.integers(-3,4);dd.ellipse([a_-r.integers(3,10),b_-r.integers(2,5),a_+r.integers(3,10),b_+r.integers(2,5)],fill=255)
        q=t.a.astype(float);k=np.array(m)>0;q[k,:3]*=.945 if r.random()<.62 else 1.05;t.poe(q)
    for X,Y,l,h in((700,56,20,9),(2280,84,18,14),(1190,16,16,8)):              # reboco caido, tijolo aparecendo
        cx,cy=t.X(X),t.Y(Y);m=np.zeros((t.h,t.w),bool);w=l//2
        for j in range(-h//2,h//2+1):e=int(w*(1-(abs(j)/(h/2+.5))**2)**.5+r.integers(-1,2));m[max(0,cy+j),max(0,cx-e):cx+e+1]=1
        yy,xx=np.nonzero(m)
        for y,x in zip(yy,xx):f=(y//3);c='#6f3426' if y%3==2 or (x+(f&1)*3)%6==5 else '#b8674a' if y%3==0 else '#a4573a';t.im.putpixel((int(x),int(y)),hx(c))
        b=m&~np.roll(m,1,0);
        for y,x in zip(*np.nonzero(b)):t.im.putpixel((int(x),int(y)),hx('#5a4a30'))
    # azulejo portugues ate meia parede (peca de 8 px)
    y0=t.Y(500);pal=dict(n='#cfc6ac',z='#b3a98d',a='#e9e2cc',b='#3f6a9c',y='#d9a63a')
    for j in range(5):
        for i in range(t.w//8+1):
            q=r.random();sj='#ddd4ba' if q<.2 else '#d3c9ad' if q<.27 else pal['a']
            for v_ in range(8):
                for u in range(8):
                    x,y=i*8+u,y0+j*8+v_
                    if x<t.w and y<t.h:c=AZULEJO[v_][u];t.im.putpixel((x,y),hx(sj if c=='a' else pal[c]))
            if q>.955:                                                      # rachadura
                x,y=i*8+int(r.integers(1,5)),y0+j*8
                for v_ in range(8):
                    if x<t.w and y+v_<t.h:t.im.putpixel((x,y+v_),hx('#6b6350'));x+=int(r.integers(0,2))
    t.caixa(-2,t.Y(484),t.w+4,3,'#39614a','#24402f','#5a8a6a');t.caixa(-2,t.Y(788),t.w+4,3,'#6b4a2c','#432c18','#8a6540');t.caixa(-2,-2,t.w+4,5,'#6b4a2c','#432c18')
    tinge(t,'#ffb040',rampa(wx,[(-200,.34),(700,0)])*(wy<484),5);tinge(t,'#141a1e',rampa(wx,[(900,0),(1700,.2),(2400,.52)]),6)
    tinge(t,'#ffb040',rampa(wx,[(-200,.42),(760,0)])*(wy>=484),5)
    # letreiro pintado na parede, em arco
    L=dict(P=['#####.','##..##','##..##','#####.','##....','##....','##....'],A=['.####.','##..##','##..##','######','##..##','##..##','##..##'],D=['#####.','##..##','##..##','##..##','##..##','##..##','#####.'],R=['#####.','##..##','##..##','#####.','##.##.','##..##','##..##'],I=['####','.##.','.##.','.##.','.##.','.##.','####'])
    x=t.X(1010)-25
    for i,c in enumerate('PADARIA'):
        dy=[2,1,0,0,0,1,2][i];g=L[c];Y=t.Y(44)+dy;pts=[(x+u,Y+v_*1) for v_,l in enumerate(g) for u,q in enumerate(l) if q=='#']
        for a_,b_ in pts:t.d.rectangle([a_-1,b_-1,a_+1,b_+2],fill=hx('#4b2a14'))
        for a_,b_ in pts:t.im.putpixel((a_,b_),hx('#e07a4a' if b_-Y<2 else '#b8402a'))
        x+=len(g[0])+1
    # porta (esquerda) e vitrine, estouradas de luz
    def fora(x,y,w,h):
        v=rampa(np.arange(h)/h,[(0,.2),(.45,1),(1,0)]);cs=['#ffc468','#ffd98a','#ffecb4','#fff8dc','#fffdf0'];b=degrau(np.repeat(v[:,None],w,1),4,.9)
        for j in range(h):
            for i in range(w):t.im.putpixel((x+i,y+j),hx(cs[int(round(b[j,i]*4))]))
        t.cheio(x,y+int(h*.64),w//2,h-int(h*.64),'#ffd08a');t.cheio(x+int(w*.62),y+int(h*.54),w//5,h-int(h*.54),'#ffc478');t.cheio(x+int(w*.72),y,1,int(h*.54),'#f0a860');t.cheio(x+int(w*.6),y+int(h*.18),int(w*.24),1,'#f0a860')
    m=MAD;x,y,w,h=0,t.Y(112),25,t.h-t.Y(112);t.caixa(x+5,y,w+17,h,m['c'],None,m['l']);t.cheio(x+48-3,y+1,2,h,m['s'])
    X0,X1=t.X(-128),t.X(184);fora(X0,y+3,X1-X0,h-3);xm=t.X(24)
    for X in(xm,):t.caixa(X,y+3,2,h,m['c']);t.cheio(X+1,y+3,1,h,m['s'])
    for Y in(t.Y(300),t.Y(560)):t.cheio(X0,Y-1,X1-X0,3,K);t.cheio(X0,Y,X1-X0,1,m['l'])
    yb=t.Y(640)
    for a_,b_ in((X0,xm-1),(xm+3,X1)):
        t.cheio(a_,yb,b_-a_,t.h-yb,m['c']);t.cheio(a_,yb-1,b_-a_,1,K);t.cheio(a_,yb,b_-a_,1,m['l']);t.caixa(a_+3,yb+4,b_-a_-6,t.h-yb-8,'#6a3f1f','#8a5730','#4d2b13',k='#3a200e')
    t.oval(xm+5,t.Y(596),1,1,'#e8b64a');t.caixa(3,t.Y(64),t.X(236)-3,5,'#8a5730','#53300f','#b07a48')
    vx,vy,vw,vh=t.X(284),t.Y(152),46,45;t.caixa(vx-3,vy-3,vw+6,vh+6,m['c'],m['s'],m['l']);t.cheio(vx-1,vy-1,vw+2,vh+2,K);fora(vx,vy,vw,vh)
    texto(t,'PAO',vx+vw//2-12,vy+9,'#c0602a','m',True);texto(t,'~',vx+vw//2-12,vy+6,'#c0602a','m',True);texto(t,'TODA',vx+vw//2-13,vy+18,'#cc7438','m',True);texto(t,'QUENTE'[:3],vx+vw//2+14,vy+9,'#c0602a','m',True) if 0 else None
    texto(t,'QUENTE',vx+vw//2+13-1,vy+9,'#c0602a','m',True) if 0 else None;texto(t,'HORA',vx+vw//2+12,vy+18,'#cc7438','m',True);texto(t,'BOM',vx+vw//2+12,vy+9,'#c0602a','m',True)
    t.caixa(vx+vw//2-1,vy,2,vh,m['c']);t.cheio(vx+vw//2,vy,1,vh,m['s']);t.cheio(vx,vy+28,vw,3,K);t.cheio(vx,vy+29,vw,1,m['l']);t.caixa(vx-5,vy+vh+3,vw+10,3,'#8a5730','#53300f','#b07a48')
    forno(t);quadro(t)
    X,Y=t.X(1700),t.Y(360);t.caixa(X,Y,29,2,'#4a4a4e','#2b2b30');t.pol([(X+11,Y+3),(X+17,Y+3),(X+15,Y+9),(X+13,Y+9)],'#3a3a3f',K);return t
def forno(t):                                                              # forno a lenha: tijolo de 6x3
    x0,x1,y0,y1=t.X(1260),t.X(1668),t.Y(96),t.Y(500);r=np.random.default_rng(3);cx=(x0+x1)//2;lado=lambda y:int(round(max(0,(y1-y)*.055+(max(0,y0+7-y)*.8))))
    def tij(x,y):
        f=(y-y0)//3;b=(x-x0+(f&1)*3)//6;q=np.random.default_rng(abs(f*97+b*13+7)).random();c=('#8a4a33','#93513a','#7d412d','#a8644a')[int(q*3.4)] if q<.94 else '#c07a54'
        if (y-y0)%3==2 or (x-x0+(f&1)*3)%6==5:return '#4c2a20'
        return c
    cha=(cx-6,cx+6)
    for y in range(0,y0):
        for x in range(cha[0]-1,cha[1]+2):t.im.putpixel((x,y),hx(K if x in(cha[0]-1,cha[1]+1) else tij(x,y) if x<cha[1]-3 else '#5c2d1f'))
    for y in range(y0,y1):
        e=lado(y)
        for x in range(x0+e-1,x1-e+1):t.im.putpixel((x,y),hx(K if x in(x0+e-1,x1-e) or y==y0 else '#5c2d1f' if x>=x1-e-3 else tij(x,y)))
    R,ay=13,t.Y(330)                                                        # boca em arco com aduelas
    for y in range(ay-R-5,y1-3):
        for x in range(cx-R-5,cx+R+6):
            d=((x-cx)**2+(min(0,y-ay))**2)**.5;e=abs(x-cx) if y>=ay else d
            if e<=R+4.4:
                if e>R+3.4 or R-.6<e<=R+.5:c=K
                elif e>R+.5:an=np.degrees(np.arctan2(ay-y,x-cx)) if y<ay else -(y-ay)*4.;c='#7a4430' if int((an+200)//18)%2==0 and abs((an+200)%18)<3 else '#d08a5c' if x<cx else '#a8643f'
                else:
                    q=((x-cx)**2*.9+(y-(y1-6))**2)**.5/21;n=degrau(np.array([[max(0,1-q)]]),5)[0,0] if 0 else None;b=B4[y%4,x%4];z=np.clip((1-q)*5+(b-.5)*.8,0,4.99);c=['#160805','#5a1708','#b83a0c','#f0801c','#ffc648'][int(z)]
                t.im.putpixel((x,y),hx(c))
    for i in range(3):t.spr(FRANCES,cx-9+i*9,y1-4,P)
    t.caixa(cx-R-3,y1-4,2*R+7,3,'#6b6660','#403c38','#948d85')
def quadro(t):
    x,y,w,h=t.X(1996),t.Y(146),41,33;t.caixa(x,y,w,h,MAD['c'],MAD['s'],MAD['l']);t.caixa(x+2,y+2,w-4,h-4,'#22382e','#1a2b23')
    for i,(a,b) in enumerate((('PAO','0,75'),('CAFE','3,00'),('BOLO','6,50'),('MIOLO','???'))):c='#e06a4a' if i==3 else '#cfd3c2';texto(t,a,x+4,y+4+i*7,c);texto(t,b,x+w-4,y+4+i*7,c,'d')
def prateleiras():
    t=Tela(736,120,560,440);x0,x1=t.X(780),t.X(1230);yy=[t.Y(248),t.Y(368),t.Y(488)]
    t.cheio(x0,t.Y(150),x1-x0,yy[2]-t.Y(150),'#6b5637')
    for y in yy:t.cheio(x0,y-4,x1-x0,4,'#54422a')
    for x in(x0-1,x1-1):t.caixa(x,t.Y(140),2,46,'#6e4324');t.cheio(x+1,t.Y(140),1,46,'#43260f')
    for i in range(4):t.spr(FORMA_M if i in(0,2) else FORMA,x0+9+i*13,yy[0],P,i==2)
    for i in range(4):t.spr(FRANCES_M if i==2 else FRANCES,x0+13+i*11,yy[1]-3,P)
    for i in range(5):t.spr(FRANCES_M if i in(1,4) else FRANCES,x0+7+i*11,yy[1],P)
    bx,bw,y=x0+4,23,yy[2]
    for i in range(6):baguete(t,bx+2+i*3,y-6,bx+4+i*4+(i>3)*2,y-15+i%3,i==4)
    for j in range(7):                                                      # cesto de vime
        for i in range(bw):e=j//3;t.im.putpixel((bx+i,y-7+j),hx(K if i in(0,bw-1) or j==0 else ('#c99a56' if (i//2+j//2)%2 else '#8a5f2a') if j%2 or 1 else K))
    for i in range(2):t.spr(FORMA_M if i==0 else FORMA,x0+34+i*12,y,P,i==1)
    for y in yy:t.caixa(x0-3,y,x1-x0+5,2,'#8a5730','#53300f')
    wx,wy=campo(t);tinge(t,'#ffb040',rampa(wx,[(740,.26),(960,0)]),4);tinge(t,'#10141c',rampa(wx,[(960,0),(1240,.28)]),4);return t
def balcao():
    t=Tela(920,424,1264,464);A,B=t.X(960),t.X(2140);y0,y1,yf=t.Y(560),t.Y(712),t.Y(872);w=B-A
    t.caixa(A,y1,w,yf-y1,'#9c9a8c');t.cheio(A,y1,w,3,'#b9b6a6');t.cheio(A,yf-4,w,4,'#6c6b62')                      # frente de chapa
    for i in range(1,8):x=A+i*w//8;t.cheio(x,y1,1,yf-y1,'#6c6b62');t.cheio(x+1,y1,1,yf-y1,'#b9b6a6')
    for i in range(8):
        for q in(2,w//8-2):[t.im.putpixel((A+i*w//8+q,y),hx('#55544b')) for y in(y1+4,yf-6)]
    t.caixa(A,y0,w,y1-y0,'#e6cf95')                                                                              # vitrine acesa por dentro
    for y,c in((y0+1,'#fff3c4'),(y0+2,'#fff3c4'),(y0+3,'#f7e5b0'),(y0+4,'#f1dca4')):t.cheio(A,y,w,1,c)
    ym=y0+9;t.cheio(A,ym,w,2,'#8fa3a0');t.cheio(A,ym,w,1,'#dfeae6');t.cheio(A,y1-2,w,2,'#b99a5e')
    for i in range(12):x=A+7+i*12;m=i%4;t.spr([SONHO,FRANCES,PUDIM,FRANCES_M if i==5 else FRANCES][m],x,ym,P)
    for i in range(6):
        x=A+13+i*25
        if i%2:baguete(t,x-9,y1-5,x+9,y1-5,i==3)
        else:t.spr(FRANCES,x-7,y1-1,P);t.spr(FRANCES_M if i==4 else FRANCES,x+6,y1-1,P)
    for X in(12,58,104):                                                                                          # reflexo no vidro: diagonais claras
        for j in range(y0,y1):
            for l in(*range(5),7):
                x=A+X+l-(j-y0)//1
                if A<=x<B:p=t.im.getpixel((x,j));t.im.putpixel((x,j),tuple(int(v+(255-v)*.24) for v in p[:3])+(255,))
    for i in(1,2):x=A+i*w//3;t.cheio(x-1,y0,3,y1-y0,K);t.cheio(x,y0,1,y1-y0,'#9a9c95')
    t.cheio(A-1,y0-1,w+2,1,K);t.caixa(A-2,y0-4,w+4,3,'#d8d2c2','#a49d8b','#f0ebde');r=np.random.default_rng(31)
    for _ in range(14):x=int(r.integers(A,B-6));t.im.putpixel((x,y0-3),hx('#a49d8b'));t.im.putpixel((x+1,y0-3),hx('#b8b1a0'));t.im.putpixel((x+2,y0-2),hx('#8f897a'))
    top=y0-5;x=t.X(1880);t.pol([(x,top),(x+2,top-9),(x+16,top-9),(x+18,top)],'#7d3a30',K);t.cheio(x+3,top-8,13,1,'#a35646');t.caixa(x+3,top-14,12,4,'#caa04a','#8a6420');t.cheio(x+4,top-13,10,2,'#16301c')   # caixa registradora
    for i in(1,3,4,6,7):t.im.putpixel((x+4+i,top-12),hx('#7cff8a'))
    for j in range(3):
        for i in range(5):t.im.putpixel((x+4+i*2+(j==2),top-6+j*2),hx('#e8dfc6'))
    x=t.X(1108);t.caixa(x,top-7,6,7,'#cfe0d6','#9db5ab','#eef6f0');ks=['#d8342c','#e8b23a','#3f8f5c','#d870a0']                                                                                             # pote de bala
    for j in range(4):
        for i in range(6):t.im.putpixel((x+i,top-5+j),hx(ks[(i*3+j*5+i*j)%4]))
    t.caixa(x,top-9,6,1,'#a5331f')
    wx,wy=campo(t);tinge(t,'#ffb040',rampa(wx,[(920,.3),(1240,0)]),4);tinge(t,'#0f141c',rampa(wx,[(1300,0),(1640,.12),(2184,.5)]),5);return t
def chao():
    t=Tela(-200,804,2600,464);r=np.random.default_rng(8);y0=t.Y(812);H=t.h-y0;FX=t.X(1100);ln=[round(H*(j/9)**1.55) for j in range(10)];a=np.zeros((t.h,t.w,4));a[...,3]=255;lj=lambda y:max(j for j in range(10) if ln[j]<=min(y,H-1))
    for y in range(t.h):
        q=max(0,y-y0);j=lj(q);k=14*(1+q/H*.95);tr=np.floor((np.arange(t.w)-FX+.5)/k).astype(int);bo=np.r_[True,tr[1:]!=tr[:-1]]
        for x in range(t.w):
            i=tr[x];v=np.random.default_rng(abs((i+60)*31+j*7+99)).random();c=('#7a3a29' if v<.5 else '#6d3022') if (i+j)&1 else ('#cdb588' if v<.5 else '#c0a779');z=np.array(hx(c)[:3],float)
            if q==ln[j] and j>0:z*=.80
            elif q==ln[j]+1 and j>4:z*=1.09
            a[y,x,:3]=z
    a[:y0]=hx('#432c18');t.poe(a)
    for _ in range(40):x,y=int(r.integers(0,t.w-3)),int(r.integers(6,t.h));c=['#e0b264','#b57a33','#8f5a24'][r.integers(3)];t.cheio(x,y,int(r.integers(1,3)),1,c)                                               # farelo
    wx,wy=campo(t);tinge(t,'#ffa83c',rampa(wx,[(-200,.46),(640,.1),(860,0)]),5);tinge(t,'#0c1016',rampa(wx,[(760,0),(1230,.16),(2400,.66)]),7);tinge(t,'#120a08',np.maximum(rampa(wy,[(812,.42),(868,0)]),rampa(wy,[(1080,0),(1268,.5)])),5);return t
def frente():                                                              # primeiro plano: silhuetas escuras, sem desfoque
    t=Tela(-352,-152,2904,1456);c1,c2,c3='#2a160c','#3d2313','#1a0d07'
    t.pol([(t.X(-350),t.h),(t.X(-350),t.Y(1050)),(t.X(-60),t.Y(1018)),(t.X(200),t.Y(1062)),(t.X(240),t.h)],c1,c3)
    for i in range(6):
        x=t.X(-300+i*82);y=t.Y(1046);k=i-2
        for l in range(24):
            for g in range(-3,4):
                X,Y=x+g+int(l*k*.13),y-l+(abs(g)==3)
                if 0<=X<t.w and l<24-abs(g)//2-(i%2)*4:t.im.putpixel((X,Y),hx(c3 if abs(g)==3 else c2 if g<0 or l%6==(g+3)%6 else c1))
    t.pol([(t.X(-350),t.h),(t.X(-350),t.Y(1080)),(t.X(-60),t.Y(1056)),(t.X(190),t.Y(1096)),(t.X(230),t.h)],c1,c3)
    for i in range(0,70,4):t.lin([(i,t.Y(1100)+i//9),(i+6,t.h)],c3)
    t.pol([(t.X(2060),t.h),(t.X(2090),t.Y(1094)),(t.w,t.Y(1060)),(t.w,t.h)],'#15161a','#0b0c0f');x,y=t.X(2170),t.Y(934);t.caixa(x,y,9,22,'#39434a',None,None,'#0b0c0f');t.cheio(x+1,y+1,2,20,'#5b6a72');t.caixa(x+3,y-4,3,3,'#23292e',None,None,'#0b0c0f')
    x,y=t.X(2304),t.Y(984);t.caixa(x,y,11,12,'#33261c',None,None,'#0b0c0f');t.cheio(x+1,y+1,3,9,'#4a3829')
    x=t.X(1664);t.cheio(x,0,1,t.Y(-8),'#0d0a08');t.pol([(x-9,t.Y(68)),(x-4,t.Y(-8)),(x+4,t.Y(-8)),(x+9,t.Y(68))],'#1f3127','#0b0f0c');t.lin([(x-3,t.Y(0)),(x-7,t.Y(58))],'#33503f',2);return t
# ---- luz: degraus chapados com virada pontilhada, em vez de desfoque
def dentro(wx,wy,p):                                                       # distancia assinada ate a borda de um poligono convexo (positiva por dentro)
    o=np.full(wx.shape,1e9)
    for i in range(len(p)):(x1,y1),(x2,y2)=p[i],p[(i+1)%len(p)];l=((x2-x1)**2+(y2-y1)**2)**.5;o=np.minimum(o,((x2-x1)*(wy-y1)-(y2-y1)*(wx-x1))/l)
    return o
FEIXES=[[290,376,152,.17],[392,456,152,.12],[476,560,152,.17],[572,650,152,.12]]
def soma(t,l,n):                                                           # l: lista de campos 0..1; sai RGBA somavel
    v=sum(l);q=degrau(np.clip(v,0,1),n,.8);a=np.zeros((t.h,t.w,4));a[...,:3]=np.where((q>.45)[...,None],hx('#ffc468')[:3],np.where((q>.2)[...,None],hx('#ffb04a')[:3],hx('#ff9a3a')[:3]));a[...,3]=np.round(q*255);t.poe(a);return t
halo=lambda wx,wy,X,Y,R,k:np.clip(1-((wx-X)**2+(wy-Y)**2)**.5/R,0,1)*k
def faixa(wx,wy,p,k,vai=.75):y=np.clip((wy-p[0][1])/(p[2][1]-p[0][1]),0,1);return (dentro(wx,wy,p)>0)*k*np.where(y<vai,1-.25*y/vai,np.clip((1-y)/(1-vai),0,1)*.75)
def luz():
    t=Tela(-200,-100,2600,1352);wx,wy=campo(t);l=[halo(wx,wy,-20,400,700,.36),halo(wx,wy,440,320,430,.2)]+[faixa(wx,wy,[(a,d),(c,d+10),(c+760,1230),(a+560,1230)],s) for a,c,d,s in FEIXES]+[faixa(wx,wy,[(a,150),(c,160),(c+700,1240),(a+430,1240)],.2) for a,c in((-128,16),(42,184))]
    l+=[(dentro(wx,wy,[(a,872),(a+w,872),(a+w+170,1070),(a+120,1070)])>0)*.26 for a,w in((250,150),(440,150),(660,150),(850,150))];return soma(t,l,12)
def feixe():t=Tela(-200,-100,2600,1352);wx,wy=campo(t);return soma(t,[halo(wx,wy,-120,380,480,.13)]+[faixa(wx,wy,[(a,d),(c,d+10),(c+760,1230),(a+560,1230)],s*.36) for a,c,d,s in FEIXES],24)
def escuro():
    t=Tela(-352,-152,2904,1504);wx,wy=campo(t);R=(((wx-640)**2+((wy-790)/1.12)**2)**.5);v=.94*(1-rampa(R,[(60,.85),(194,.56),(430,0)]));co=dentro(wx,wy,[(585,-160),(695,-160),(960,980),(320,980)]);v=v*(1-.42*np.clip(co/24+.5,0,1));q=degrau(v,14,.8);a=np.zeros((t.h,t.w,4));a[...,:3]=hx('#04050a')[:3];a[...,3]=np.round(q*255);t.poe(a);return t
def tv(f):
    t=Tela(1688,144,272,232);r=np.random.default_rng(700+f);x,y=t.X(1712),t.Y(176);t.lin([(x+11,y),(x+5,y-4)],K);t.lin([(x+14,y),(x+21,y-4)],K);t.caixa(x,y,27,23,'#5b4632','#362718','#7a6044');t.cheio(x+25,y,2,23,'#362718')
    sx,sy,sw,sh=x+3,y+3,17,16;t.caixa(sx-1,sy-1,sw+2,sh+2,'#1a1c20')
    for j in range(sh):
        for i in range(sw):
            if (i in(0,sw-1)) and (j in(0,sh-1)):continue
            v=r.random();t.im.putpixel((sx+i,sy+j),hx('#10141a' if v<.36 else '#dfe6ea' if v<.68 else '#7c8a94'))
    j=(f*5+2)%sh;t.cheio(sx+1,sy+j,sw-2,1,'#f4f8fa');t.cheio(sx+1,sy+(j+7)%sh,sw-2,2,'#14181e')
    if f==2:                                                                # a cara do Miolo aparece por um quadro
        t.cheio(sx+1,sy+1,sw-2,sh-2,'#0a0c10');c='#e8eef2'
        for X in(5,11):t.cheio(sx+X,sy+4,1,3,c)
        for X,Y in((3,9),(4,10),(5,11),(6,12),(7,12),(8,12),(9,12),(10,12),(11,11),(12,10),(13,9)):t.im.putpixel((sx+X,sy+Y),hx(c))
    for Y in(4,8):t.cheio(x+22,y+Y,2,2,'#a88f6a')
    for i in range(4):t.cheio(x+22,y+12+i*2,3,1,K)
    return t
def poeira(f,N=12):                                                        # graos de 1 px
    t=Tela(-152,96,2008,1008);r=np.random.default_rng(41);a=np.zeros((t.h,t.w,4))
    for i in range(90):
        q,R=r.random()*6.28,8+r.random()*26;g=q+f/N*6.283;X,Y=r.random()*1700-100,130+r.random()*850;k=np.clip((.2+.45*r.random()*(.6+.4*np.sin(g+i)))*np.clip(1.25-X/1500,.15,1),0,1);x,y=t.X(X+np.cos(g)*R),t.Y(Y+np.sin(g)*R*.6);c='#ffe2a0' if r.random()<.6 else '#ffc46a'
        if 0<=x<t.w and 0<=y<t.h:a[y,x]=(*hx(c)[:3],round(k*5)/5*255)
    t.poe(a);return t
if __name__=='__main__':
    os.makedirs(D,exist_ok=True);os.makedirs(T,exist_ok=True)
    for f in(parede,prateleiras,balcao,chao,frente,luz,feixe,escuro):q=f();q.im.save(D+f.__name__+'.png',optimize=True);print(f.__name__,q.im.size,(q.x0,q.y0))
    for f in range(4):tv(f).im.save(f'{T}/tv{f}.png')
    for f in range(12):poeira(f).im.save(f'{T}/po{f}.png')
