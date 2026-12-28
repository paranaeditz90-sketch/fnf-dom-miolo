"""Caras dos icones de vida, pintadas pixel por pixel em cima da cabeca lisa.
neutro = serio | ganhando = feliz, mas nervoso (olho do sprite original, so a palpebra inclina) | perdendo = olho arregalado, boca despencada, pelo em pe e o glitch misto (gosma do Miolo + contorno arco-iris + barrinhas).
Coordenadas do LM; Chaz e Rilley usam o mesmo desenho deslocado. ' ' = deixa como esta."""
import numpy as np
COR={'lm':dict(T='#100a15',a='#38272f',s='#251a20',W='#f5e3e9',G='#d3b8c1',I='#bd99ca',H='#926da2',M='#2a0b18',L='#a8506a'),
     'chaz':dict(T='#0e0a22',a='#2830da',s='#1a1c96',W='#f2e2e8',G='#c9bfe0',I='#8350e8',H='#5b34b4',M='#1b0c34',L='#a8506a'),
     'rilley':dict(T='#1c060c',a='#7c1424',s='#560c1c',W='#f2e4d6',G='#d8bfae',I='#8350e8',H='#5b34b4',M='#2a060c',L='#c25a6a')}
for c in COR.values():c['S']='#9fd8ff';c['B']='#e9f7ff'
DESL={'lm':(0,0),'chaz':(5,0),'rilley':(-3,2)}
# apaga o rosto velho (retangulos em coordenada do LM: x0,y0,x1,y1 inclusive)
LIMPA=[(16,17,27,19),(15,20,27,28),(30,18,35,28),(25,29,33,31)]
CARAS={
'perdendo':(13,15,[
 '       TTTTT            ',
 '     TTWWWWWT           ',
 '    TWWWWWWWWT    TTT   ',
 '   TWWWWWWWWWT   TWWWT  ',
 '  TWWWWWWWWWWT  TWWWWWT ',
 '  TWWWWWWWWWWT  TWWWWWT ',
 ' TWWWWWWWWWWWT  TWWWWWWT',
 ' TWWWWWWWWWWT   TWWWWWWT',
 ' TWWWWWWWWWWT    TWWWWWT',
 ' TGWWWWWWWWT     TWWWWGT',
 '  TGWWWWWWT      TGWWGT ',
 '   TTGGGTT        TGGT  ',
 '     TTT    TTTTTT TT   ',
 '      TTTTTTWWWWWWTT    ',
 '      TWWWWWWWWWWWWT    ',
 '      TWWWWWWWWWWWT     ',
 '       TWWWWWWWWWT      ',
 '       TWWWWWWWWWT      ',
 '        TWWWWWWWT       ',
 '        TWWWWWWWT       ',
 '         TWWWWWT        ',
 '         TGWWWGT        ',
 '          TGGGT         ',
 '           TTT          ']),
}
# pelo em pe quando esta perdendo: pontas novas atras/em cima da cabeca, por personagem (x,y da base esquerda, largura, altura, inclinacao)
PONTAS={'lm':[(3,14,5,6,-3),(7,10,5,7,-3),(13,7,5,8,-2),(19,6,5,8,-1)],'chaz':[(9,14,5,6,-3),(13,10,5,7,-3),(19,7,5,8,-2),(25,6,4,7,-1)],'rilley':[(1,18,5,5,-4),(1,22,5,4,-4),(16,11,4,7,-1),(20,11,4,6,1)]}
GOTAS={'lm':[],'chaz':[],'rilley':[]}
rgb=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5))+(255,)
# neutro e ganhando: o olho ORIGINAL do sprite fica; so inclina a palpebra, e troca a boca. (x, y, pixels) na coordenada da cabeca de cada um
_L=dict(
 bravo=[(15,19,'TTTT'),(15,20,'TGGGTTTT'),(15,21,'TGGGGGHTTTT'),(15,22,'TGGGGGHHHHTT'),(34,19,'TT'),(32,20,'TTHT'),(30,21,'TTHHHT')],
 semboca=[(26,29,'aaaaaaa'),(26,30,'aaaaaaa'),(27,31,'aaaaa')],
 seria=[(27,30,'TTTTT')],
 feliz=[(31,27,'TT'),(30,28,'TTT'),(28,29,'TTWWT'),(22,30,'TTTTTTTWWWT'),(23,31,'TTTTTTT'),(34,28,'T'),(35,29,'T')])      # LM e Chaz: sorriso torto com o dente so do lado levantado (referencia do usuario); presa aberta so na Rilley
_R=dict(
 bravo=[(13,23,'TTT'),(13,24,'TGGTTTT'),(13,25,'TGWWWIITTTT'),(32,23,'TT'),(30,24,'TTHT'),(28,25,'TTIIIT')],
 semboca=[(24,31,'aaaa'),(25,32,'aa')],
 seria=[(24,31,'TTTTT')],
 feliz=[(15,28,'aTTTTTTa'),(16,29,'aaaaaa'),(21,29,'T'),(30,29,'T'),(21,30,'TTTTTTTTTT'),(22,31,'TWMMMMWT'),(23,32,'TMLLMT'),(24,33,'TTTT')])
REMENDO={'lm':(_L,0,0),'chaz':(_L,5,0),'rilley':(_R,0,0)}
def cara(base,quem,qual,mg=9):
    """base: cabeca recortada (h,w,4) do estado normal. devolve com margem mg em volta."""
    C={k:rgb(v) for k,v in COR[quem].items()};h,w=base.shape[:2];o=np.zeros((h+2*mg,w+2*mg,4),np.uint8);o[mg:mg+h,mg:mg+w]=base;dx,dy=DESL[quem]
    def poe(x,y,c,so=None):
        x+=mg;y+=mg
        if 0<=y<o.shape[0] and 0<=x<o.shape[1] and(so is None or so(o[y,x])):o[y,x]=c
    if qual!='perdendo':
        R,dx,dy=REMENDO[quem]
        for bl in('bravo','semboca','seria' if qual=='neutro' else 'feliz'):
            for x,y,l in R[bl]:
                for i,ch in enumerate(l):poe(x+i+dx+(quem=='chaz' and bl=='feliz'),y+dy,C[ch])      # o nariz do Chaz encosta no dente
        return o
    if qual=='perdendo':
        for x,y,l,a,inc in PONTAS[quem]:
            for k in range(a):                                              # triangulo com contorno
                q=l*(1-k/a);x0=x+inc*k/a*1.6;xs=range(int(round(x0+(l-q)/2)),int(round(x0+(l+q)/2))+1)
                for i,xx in enumerate(xs):poe(xx,y-k,C['T'] if i in(0,len(xs)-1) or k>=a-1 else C['a'],lambda p:p[3]==0 or tuple(p)==C['T'])
    dentro=lambda x,y:all(0<=y+b+mg<o.shape[0] and 0<=x+a+mg<o.shape[1] and o0[y+b+mg,x+a+mg,3]>0 for a,b in((1,0),(-1,0),(0,1),(0,-1)))
    o0=o.copy()
    for x0,y0,x1,y1 in LIMPA:
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                if dentro(x+dx,y+dy):poe(x+dx,y+dy,C['a'])
    X,Y,L=CARAS[qual]
    for j,l in enumerate(L):
        for i,ch in enumerate(l):
            if ch!=' ':poe(X+i+dx,Y+j+dy,C[ch])
    if qual=='perdendo':
        for x,y in GOTAS[quem]:
            for i,j,ch in((0,0,'T'),(-1,1,'T'),(0,1,'S'),(1,1,'T'),(-1,2,'T'),(0,2,'S'),(1,2,'T'),(-2,3,'T'),(-1,3,'B'),(0,3,'S'),(1,3,'S'),(2,3,'T'),(-2,4,'T'),(-1,4,'S'),(0,4,'S'),(1,4,'S'),(2,4,'T'),(-1,5,'T'),(0,5,'T'),(1,5,'T')):poe(x+i,y+j,C[ch],lambda p:p[3]==0)
    return o
# ---- icone animado: 50x50 px de arte, 3 px por px de arte (o icone sai com 150 px, o tamanho que o jogo usa)
ORG={'lm':(5,7),'chaz':(2,7),'rilley':(6,5)}
def quadro(im,quem,dx=0,dy=0,mg=9,k=3):
    o=np.zeros((50,50,4),np.uint8);ox,oy=ORG[quem];ys,xs=np.nonzero(im[...,3])
    for y,x in zip(ys,xs):
        Y,X=y-mg+oy+dy,x-mg+ox+dx
        if 0<=Y<50 and 0<=X<50:o[Y,X]=im[y,x]
    return np.repeat(np.repeat(o,k,0),k,1)
BARRAS=['#ffffff','#ff2bd6','#19e6ff','#fff27a','#ff4b5c','#ffffff','#2bff3c','#0a0810']
def glitch(im,quem,q,forca=1.,barras=13):
    """a referencia do icone perdendo: contorno arco-iris deslocado (vermelho/amarelo em cima, verde na direita, azul embaixo) e barrinhas coloridas cortando a cabeca.
    im: cabeca 50x50 px de arte. Tudo no mesmo tamanho de pixel."""
    import colorsys;r=np.random.default_rng(q*101+{'lm':1,'chaz':2,'rilley':3}[quem]);h,w=im.shape[:2];C=im.copy()
    for _ in range(round(3*forca)):                                         # fatias da cabeca fora do lugar
        y=int(r.integers(8,40));a=int(r.integers(1,4));d=int(r.choice([-3,-2,2,3]));C[y:y+a]=np.roll(C[y:y+a],d,1)
    A=C[...,3]>0;ys,xs=np.nonzero(A);cy,cx=ys.mean(),xs.mean();o=np.zeros_like(C);jx,jy=[(0,0),(-1,0),(0,0),(1,0),(0,1),(0,0),(-1,0),(1,0)][q%8]
    D=np.zeros((h+2,w+2),bool);P=np.pad(A,1)
    for a,b in((0,1),(0,-1),(1,0),(-1,0),(1,1),(-1,-1),(1,-1),(-1,1)):D|=np.roll(np.roll(P,a,0),b,1)
    B=D[1:-1,1:-1]&~A;Y,X=np.nonzero(B);falha=(np.sin(np.arctan2(Y-cy,X-cx)*5+q*2.1)>.93-.9*(1-forca))
    for y,x,f in zip(Y,X,falha):
        if f:continue
        t=np.degrees(np.arctan2(cy-y,x-cx));m=((170-t)%360)/360.            # 0 = esquerda-alto (vermelho), cresce no sentido do relogio
        m=round(m*10)/10.;c=colorsys.hsv_to_rgb(min(.92,m*.95),1.,1.);yy,xx=y+jy,x+jx
        if 0<=yy<h and 0<=xx<w:o[yy,xx]=[int(v*255) for v in c]+[255]
    n=round(barras*forca);b_=np.zeros_like(o);faixa=np.linspace(ys.min()+1,ys.max()-1,max(n,1))
    for i in range(n):                                                       # barrinhas: metade dentro, metade saindo pela borda
        y=int(np.clip(faixa[i]+r.integers(-1,2),0,h-2));l=np.nonzero(A[y])[0]
        if not len(l):continue
        L=int(r.integers(4,10));k=r.random();x=int(l[0]-r.integers(1,4)) if k<.28 else int(l[-1]-L+r.integers(2,5)) if k<.6 else int(r.integers(l[0]+2,max(l[0]+3,l[-1]-L)))
        c=rgb(BARRAS[(i*3+q)%len(BARRAS)]);x0,x1=max(0,x),min(w,x+L);b_[y,x0:x1]=c
        if c[:3]==(255,75,92):b_[y,(x0+x1)//2:x1]=(255,20,30,255)             # rosa virando vermelho, como na referencia
    return C,o,b_                                                           # cabeca fatiada, contorno arco-iris, barrinhas
OLHO={'lm':(20,24),'chaz':(25,24),'rilley':(17,26)}                         # centro do olho de perto, na coordenada da cabeca
def misto(im,quem,q,forca,col,seed):
    """perdendo: a gosma do Miolo come a nuca e o olho de perto (o olho vira caveira em negativo) e o lado que sobrou fica com o contorno arco-iris e as barrinhas.
    im: cabeca 50x50 px de arte. Devolve 150x150."""
    import gosma;C5,ct,br=glitch(im,quem,q,forca,9);am=lambda a,k:np.repeat(np.repeat(a,k,0),k,1);C=am(C5,6);h,w=C.shape[:2];ys,xs=np.mgrid[0:h,0:w]/6.;ox,oy=ORG[quem];ex,ey=OLHO[quem][0]+ox,OLHO[quem][1]+oy-2
    A=C[...,3]>0;fr=ex-2+(forca-1)*16+3.2*np.sin(ys*.55+seed)+2.2*np.sin(ys*1.3+1)-np.clip(ey-4-ys,0,30)*.75-np.clip(ys-ey-5,0,30)*.45     # fronteira: mais funda na altura do olho, a boca caida fica limpa
    I=np.clip(.5+(fr-xs)/9.,0,1)*A;Gr=np.clip((fr+3-xs)/8.,0,1)*A*min(1,forca*1.1)
    esc=(C[...,:3].astype(int).sum(-1)<120)&A;F=(esc&(np.hypot((xs-ex)/8.,(ys-ey)/7.5)<1)).astype(float)*.9
    r,_=gosma.infecta(C,I,F,np.zeros((h,w)),Gr,col,q=q,n=8,seed=seed,forca=.62*forca);r=r[::2,::2]
    ct=am(ct,3);y3,x3=np.mgrid[0:150,0:150]/3.;fr3=fr[::2,::2];ct[x3<fr3-4]=0   # o contorno morre onde a gosma ja tomou conta
    o=ct.copy();m=r[...,3]>0;o[m]=r[m];br=am(br,3);m=(br[...,3]>0)&(x3>fr3-9);o[m]=br[m];return o
def animado(base,quem,col):
    """devolve [(nome,[(quadro,duracao)])] no formato do V-Slice"""
    N,G,P=[cara(base,quem,q) for q in('neutro','ganhando','perdendo')]
    pisca=N.copy();mg=9;dx,dy=DESL[quem];C={k:rgb(v) for k,v in COR[quem].items()}
    yl,y0=(27,23) if quem=='rilley' else (25,19);olho=np.zeros(N.shape[:2],bool)          # piscada do neutro: olho e contorno viram pelo, com um risco no meio
    for y in range(y0,30):
        for x in range(12,42):
            if x+mg<N.shape[1]:
                p=N[y+mg,x+mg];olho[y+mg,x+mg]=(p[3]>0 and int(p[:3].astype(int).sum())>330 and not(y>=28 and quem!='rilley')) or tuple(p) in(C['I'],C['H'])
    if quem=='rilley':olho[29+mg]=False
    viz=np.zeros_like(olho)
    for a in(-1,0,1):
        for b in(-1,0,1):viz|=np.roll(np.roll(olho,a,0),b,1)
    ar=N[...,3]>0;den=ar&np.roll(ar,1,0)&np.roll(ar,-1,0)&np.roll(ar,1,1)&np.roll(ar,-1,1);viz&=den;pisca[viz]=C['a'];lin=olho.copy();lin[:yl+mg]=False;lin[yl+mg+1:]=False;pisca[lin]=C['T']
    bri=[]
    for f in range(7):                                                      # brilho correndo no dente
        g=G.copy()
        for y in range(29,33):
            for x in range(15,42):
                if y+mg<G.shape[0] and x+mg<G.shape[1] and tuple(G[y+mg,x+mg]) in(C['W'],C['G']) and abs((x-15)-(f*4-2)-(30-y))<=1:g[y+mg,x+mg]=(255,255,255,255)
        bri.append((quadro(g,quem,0,-1 if f in(1,2,3) else 0),2))
    tr=[(0,0),(0,0),(1,0),(0,0),(-1,0),(0,0),(0,1),(0,0)]                   # tremida de medo
    S={'lm':11,'chaz':23,'rilley':37}[quem];q1=lambda im,dx=0,dy=0:quadro(im,quem,dx,dy,k=1);per=[(misto(q1(P,*tr[q]),quem,q,1.,col,S),2) for q in range(8)]
    sobe=[(misto(q1(N if k<2 else P),quem,k,(k+1)/5.,col,S),2) for k in range(4)]
    return[('idle',[(quadro(N,quem),44),(quadro(pisca,quem),3)]),('winning',bri+[(quadro(G,quem),18)]),('toLosing',sobe),('losing',per),('fromLosing',sobe[::-1])]
if __name__=='__main__':
    import sys,os;from PIL import Image;from folha import empacota
    P,ver=sys.argv[1:3];col=np.array(Image.open('colagens/miolo.png').convert('RGB'));V=[]
    for n in('lm','chaz','rilley'):
        b=np.array(Image.open(f'{P}/{n}0.png').convert('RGBA'));ys,xs=np.nonzero(b[...,3]);an=animado(b[ys.min():ys.max()+1,xs.min():xs.max()+1],n,col)
        print(empacota(an,'../mod/images/icons/icon-'+n));V.append(an)
    v=Image.new('RGB',(9*160*1,3*160+10),(120,120,130))
    for j,an in enumerate(V):
        d=dict(an);l=[d['winning'][0][0],d['idle'][0][0]]+[d['toLosing'][k][0] for k in(1,3)]+[d['losing'][k][0] for k in(0,2,4,5,7)]
        for i,a in enumerate(l):q=Image.fromarray(a);v.paste(q,(i*160+5,j*160+5),q)
    v.resize((v.width*4//3,v.height*4//3),0).save(ver)
