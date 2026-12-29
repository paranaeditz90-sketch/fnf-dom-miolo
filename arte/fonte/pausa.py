# Menu de pausa "modo varredura": caixas, letras, malha do ambiente e onde fica o rosto do LM em cada quadro.
# 1 pixel daqui = 3 px na tela. Uso: python3 pausa.py  (grava em ../mod/images/pausa e ../mod/data/pausa-rosto.json)
import json,math,os,random,xml.etree.ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw,ImageFont
AQ=os.path.dirname(os.path.abspath(__file__));MOD=os.path.join(AQ,'../mod');D=os.path.join(MOD,'images/pausa');os.makedirs(D,exist_ok=True)
UNI=ImageFont.truetype('/usr/share/fonts/opentype/unifont/unifont.otf',16)      # GNU Unifont (OFL): so o desenho das letras vai no mod
BRANCO,PRETO,AZUL,AMARELO=(255,255,255),(10,14,20),(58,176,255),(255,190,24)

GM=np.array([[x=='1' for x in l] for l in '11000011 11100111 11111111 11011011 11011011 11000011 11000011 11000011 11000011 11000011'.split()])   # engrossar o M fecha o miolo dele: vai desenhado
def letra(c,gordo):
    if gordo and c=='M':a=np.zeros((18,8),bool);a[5:15]=GM;return a
    m=Image.new('1',(16,18),0);ImageDraw.Draw(m).text((2,1),c,1,font=UNI);a=np.array(m)
    if gordo:a=a|np.roll(a,1,1)
    x=np.nonzero(a.any(0))[0];return a[:,x[0]:x[-1]+1] if len(x) else np.zeros((18,3),bool)
def frase(pedacos):                                                        # [('NÃO DEIXE',True),(' ELES',False)] -> mascara; linha de base igual para todos
    g=[]
    for t,b in pedacos:
        for c in t:g+=[letra(c,b),np.zeros((18,2 if c!=' ' else 1),bool)]
    a=np.concatenate(g[:-1],1);return a
def cola(o,m,x,y,cor,a=255):
    h,w=m.shape;s=o[y:y+h,x:x+w];s[m[:s.shape[0],:s.shape[1]]]=cor+(a,)
def nova(w,h):return np.zeros((h,w,4),np.uint8)
def ret(o,x0,y0,x1,y1,cor,a=255):o[y0:y1,x0:x1]=cor+(a,)
def salva(o,n):Image.fromarray(o).save(os.path.join(D,n+'.png'));print(n,o.shape[1],'x',o.shape[0])

# ---- letra miuda 5x7, desenhada a mao
M5={'A':'01110 10001 10001 11111 10001 10001 10001','B':'11110 10001 10001 11110 10001 10001 11110','C':'01111 10000 10000 10000 10000 10000 01111','D':'11110 10001 10001 10001 10001 10001 11110',
'E':'11111 10000 10000 11110 10000 10000 11111','I':'1 1 1 1 1 1 1','L':'10000 10000 10000 10000 10000 10000 11111','M':'10001 11011 10101 10101 10001 10001 10001','O':'01110 10001 10001 10001 10001 10001 01110',
'P':'11110 10001 10001 11110 10000 10000 10000','R':'11110 10001 10001 11110 10010 10001 10001','S':'01111 10000 10000 01110 00001 00001 11110','U':'10001 10001 10001 10001 10001 10001 01110','V':'10001 10001 10001 10001 10001 01010 00100',
'H':'10001 10001 10001 11111 10001 10001 10001','Y':'10001 10001 01010 00100 00100 00100 00100','Z':'11111 00001 00010 00100 01000 10000 11111','N':'10001 11001 10101 10011 10001 10001 10001','T':'11111 00100 00100 00100 00100 00100 00100','F':'11111 10000 10000 11110 10000 10000 10000','G':'01111 10000 10000 10011 10001 10001 01111',
'0':'01110 10001 10001 10001 10001 10001 01110','1':'00100 01100 00100 00100 00100 00100 01110','2':'11110 00001 00001 01110 10000 10000 11111','3':'11110 00001 00001 01110 00001 00001 11110','4':'10001 10001 10001 11111 00001 00001 00001',
'5':'11111 10000 10000 11110 00001 00001 11110','6':'01110 10000 10000 11110 10001 10001 01110','7':'11111 00001 00001 00010 00100 00100 00100','8':'01110 10001 10001 01110 10001 10001 01110','9':'01110 10001 10001 01111 00001 00001 01110',
'%':'11001 11001 00010 00100 01000 10011 10011','+':'00000 00100 00100 11111 00100 00100 00000','-':'00000 00000 00000 11111 00000 00000 00000','^':'00000 00100 00100 01110 01110 11111 00000','v':'00000 11111 01110 01110 00100 00100 00000',' ':'000 000 000 000 000 000 000'}
def mi(c):return np.array([[x=='1' for x in l] for l in M5[c].split()])
def miuda(t,gordo=False):
    g=[]
    for c in t:
        a=mi(c)
        if gordo and c=='M':a=np.array([[x=='1' for x in l] for l in '1100011 1110111 1111111 1101011 1100011 1100011 1100011'.split()])
        elif gordo:a=np.pad(a,((0,0),(0,1)));a=a|np.roll(a,1,1)
        g+=[a,np.zeros((7,1 if not gordo else 1),bool)]
    return np.concatenate(g[:-1],1)

# ---- numeros grandes e finos (o "67%"): 11x17, traco de 1 px, cantos quebrados
def grande(c):
    W,H=11,17;m=Image.new('1',(W,H),0);d=ImageDraw.Draw(m);L=lambda *p:d.line(p,1)
    def anel(x0,y0,x1,y1):L(x0+2,y0,x1-2,y0);L(x0+2,y1,x1-2,y1);L(x0,y0+2,x0,y1-2);L(x1,y0+2,x1,y1-2);d.point([(x0+1,y0+1),(x1-1,y0+1),(x0+1,y1-1),(x1-1,y1-1)],1)
    if c=='0':anel(0,0,9,16)
    if c=='1':L(2,3,5,0);L(5,0,5,16);L(2,16,8,16)
    if c=='2':L(0,3,0,2);d.point([(1,1),(8,1)],1);L(2,0,7,0);L(9,2,9,6);L(9,6,0,15);L(0,16,9,16)
    if c=='3':L(0,2,0,2);d.point([(1,1),(8,1),(8,7),(8,9),(1,15),(8,15)],1);L(2,0,7,0);L(9,2,9,6);L(4,8,7,8);L(9,10,9,14);L(2,16,7,16);d.point([(0,14)],1)
    if c=='4':L(7,0,0,11);L(0,11,9,11);L(7,0,7,16)
    if c=='5':L(1,0,9,0);L(1,0,1,7);L(1,7,6,7);d.point([(7,7),(8,8)],1);L(9,9,9,14);d.point([(8,15),(1,15),(0,14)],1);L(2,16,7,16)
    if c=='6':L(7,0,2,5);L(1,6,0,8);L(0,8,0,14);d.point([(1,15),(8,15),(8,8)],1);L(2,16,7,16);L(9,9,9,14);L(2,7,7,7);d.point([(1,8)],1)
    if c=='7':L(0,0,9,0);L(9,0,9,1);L(9,2,3,16)
    if c=='8':anel(1,0,8,7);anel(0,7,9,16)
    if c=='9':a=grande('6');return a[::-1,:10][:,::-1] if a.shape[1]==10 else np.pad(a[::-1,:10][:,::-1],((0,0),(0,1)))
    if c=='%':anel(0,0,4,6);anel(6,10,10,16);L(9,0,1,16)
    return np.array(m)
A,L_=13,19
o=nova(A*11,L_)
for i,c in enumerate('0123456789%'):cola(o,grande(c),i*A+1,1,BRANCO)
salva(o,'numeros')
o=nova(8*16,9)
for i,c in enumerate('0123456789%+-^v'):cola(o,mi(c),i*8+1,1,BRANCO)
salva(o,'miudos')

# ---- rotulos
o=nova(110,17);cola(o,miuda('PROBABILIDADE',1),0,0,BRANCO);cola(o,miuda('DE SUCESSO'),0,10,BRANCO);x=np.nonzero(o[...,3].any(0))[0][-1]+1;salva(o[:,:x],'rotulo')
# um nome por linha, de quem estiver no lugar do LM; o Urso e o Miolo vao sem vida, que a barra e do lado de ca
o=nova(80,8*5);b=miuda('VIDA');larg=[]
for i,(n,v) in enumerate((('LM',1),('CHAZ',1),('RILLEY',1),('URSO',0),('DOM MIOLO',0))):
    a=miuda(n,1);cola(o,a,0,i*8,BRANCO);x=a.shape[1]
    if v:cola(o,b,x+6,i*8,(190,214,240));x+=6+b.shape[1]
    larg.append(x)
print('larguras dos nomes',larg);salva(o,'nomes')

# ---- objetivo: caixa branca, faixas pretas finas dos dois lados e, solta na frente, a moldura de cantos
l1,l2=frase([('NÃO DEIXE',1),(' ELES',0)]),frase([('TOCAREM',1),(' EM ',0),('VOCÊ',1)])
TW=max(l1.shape[1],l2.shape[1]);W=TW+30;H=44
o=nova(W,H);ret(o,0,0,W,H,BRANCO)
for x in(3,5,W-4,W-6):ret(o,x,0,x+1,H,PRETO)
ret(o,3,0,4,H//3,BRANCO);ret(o,W-4,H-H//3,W-3,H,BRANCO)
cola(o,l1,15,3,PRETO);cola(o,l2,15,22,PRETO);salva(o,'objetivo')
E,F_=9,7;o=nova(W+2*E,H+2*F_);h,w=o.shape[:2]
ret(o,0,0,1,14,BRANCO,230);ret(o,0,0,7,1,BRANCO,230);ret(o,w-1,h-14,w,h,BRANCO,230);ret(o,w-7,h-1,w,h,BRANCO,230)
ret(o,0,h-9,1,h,BRANCO,150);ret(o,0,h-1,4,h,BRANCO,150);ret(o,w-1,0,w,9,BRANCO,150);ret(o,w-4,0,w,1,BRANCO,150)
ret(o,4,3,5,h-3,BRANCO,120);ret(o,w-5,3,w-4,h-3,BRANCO,120);ret(o,16,1,70,2,(150,190,235),110);ret(o,w-90,h-2,w-20,h-1,(150,190,235),110);ret(o,w//2-6,2,w//2+6,4,BRANCO,230)
salva(o,'objetivo-mira')

# ---- opcoes: caixa escura (parada) e com a barra azul (escolhida)
OW,OH=122,26;ops=[[('CONTINUAR',1)],[('RECOMEÇAR',1)],[('SAIR',1),(' DA MÚSICA',0)]];o=nova(OW*2,OH*3)
OW2=max(frase(p).shape[1] for p in ops)+26;OW=max(OW,OW2);o=nova(OW*2,OH*3)
for i,p in enumerate(ops):
    m=frase(p)
    for k in(0,1):
        q=o[i*OH:i*OH+OH,k*OW:k*OW+OW]
        ret(q,0,1,OW-1,OH-1,(24,58,92) if k else (12,17,26),205 if k else 190)
        if k:ret(q,0,1,5,OH-1,AZUL);cola(q,m,14,4,(150,216,255))
        else:cola(q,m,14,4,(236,243,252))
        c=AZUL if k else (120,150,185)
        for x,y,a,b in((OW-6,1,OW-1,2),(OW-2,1,OW-1,6),(OW-6,OH-2,OW-1,OH-1),(OW-2,OH-6,OW-1,OH-1)):ret(q,x,y,a,b,c,230)
salva(o,'opcoes')

# ---- marcador amarelo (quem esta infectado) e canto da mira do rosto
o=nova(26,17)
for k in(0,1):
    q=o[:,k*13:k*13+13];ret(q,0,0,11,11,(120,84,8) if k else AMARELO);ret(q,1,1,10,10,AMARELO if not k else (255,214,84));ret(q,3,3,8,8,(24,16,6));ret(q,5,5,6,6,AMARELO);ret(q,5,12,6,13,AMARELO);ret(q,5,14,6,16,AMARELO,150)
salva(o,'marca')
o=nova(12,12);ret(o,0,0,12,2,AMARELO);ret(o,0,0,2,12,AMARELO);salva(o,'canto')

# ---- malha do ambiente. Nao e a cor final: R = quando aquele ponto aparece (a linha se desenha sozinha), G = brilho, B = azul ou branco
P3={'0':'111101101101111','1':'010110010010111','2':'111001111100111','3':'111001111001111','4':'101101111001001','5':'111100111001111','6':'111100111101111','7':'111001010010010','8':'111101111101111','9':'111101111001111','.':'000000000000010','X':'101101010101101','A':'010101111101101','/':'001001010100100','Y':'101101010010010','Z':'111001010100111'}
class Malha:
    def __init__(s,w,h,semente):s.w,s.h=w,h;s.o=nova(w,h);s.r=random.Random(semente)
    def p(s,x,y,r,g,b):
        x,y=int(round(x)),int(round(y))
        if 0<=x<s.w and 0<=y<s.h and g>s.o[y,x,1]:s.o[y,x]=(int(max(0,min(1,r))*255),g,b,255)
    def linha(s,x0,y0,x1,y1,ini,dur,g,b=200,ponto=0):
        n=int(max(abs(x1-x0),abs(y1-y0),1))
        for i in range(n+1):
            if ponto and i%ponto>=ponto//2:continue
            f=i/n;s.p(x0+(x1-x0)*f,y0+(y1-y0)*f,ini+dur*f,g,b)
    def no(s,x,y,ini,g=235,t=1):
        for a in range(-t,t+1):
            for c in range(-t,t+1):
                if abs(a)+abs(c)<=t:s.p(x+a,y+c,ini,g,120)
    def num(s,x,y,t,ini,g=150):
        for c in t:
            for i,v in enumerate(P3[c]):
                if v=='1':s.p(x+i%3,y+i//3,ini,g,150)
            x+=2 if c=='.' else 4
def fundo():
    w,h=800,440;m=Malha(w,h,7);r=m.r;fx,fy=430,196                                     # ponto de fuga: perto do rosto
    x0,x1,y0,y1=250,640,70,300                                                           # parede do fundo
    for i in range(9):x=x0+(x1-x0)*i/8;m.linha(x,y0-(30 if i%3==0 else 0),x,y1,.30+.03*i,.25,60 if i%2 else 96)
    for i in range(6):y=y0+(y1-y0)*i/5;m.linha(x0,y,x1,y,.34+.03*i,.3,60 if i%2 else 96)
    for i in range(-9,10):                                                                # chao em fuga
        a=fx+i*40;b=fx+i*150;m.linha(a,y1,b,h,.42+abs(i)*.025,.22,78)
    for i,y in enumerate((306,316,330,350,378,414)):m.linha(0,y,w,y,.45+.03*i,.25,58)
    for a,b in((x0,y0),(x1,y0)):                                                          # quinas do comodo
        k=1.9;m.linha(a,b,fx+(a-fx)*k,fy+(b-fy)*k,.38,.3,120)
    for x,y,X,Y,g in((60,0,60,h,70),(118,20,118,360,90),(706,0,706,h,84),(752,60,752,400,60),(0,120,w,96,74),(0,232,300,252,70),(520,30,w,64,90)):m.linha(x,y,X,Y,.25+r.random()*.2,.35,g)
    for x,y in((118,118),(60,118),(706,99),(250,70),(640,70),(640,300),(250,300),(347,162),(543,70),(706,49),(118,241)):m.no(x,y,.62+r.random()*.2,t=r.choice((1,1,2)))
    for x,y,t in((124,108,'88.0'),(710,88,'93.5'),(646,60,'X/A'),(256,290,'081.7'),(66,122,'041.4'),(548,60,'072.3'),(712,53,'Y/3'),(124,244,'094.1'),(400,310,'0.0')):m.num(x,y,t,.68+r.random()*.2)
    return m.o
def frente():
    w,h=800,440;m=Malha(w,h,21);r=m.r
    for x,y,X,Y,g,p in((40,0,40,h,150,0),(306,0,306,130,170,0),(306,300,306,h,120,6),(0,402,w,380,130,0),(0,40,360,24,130,0),(560,22,w,44,150,8),(772,0,772,h,120,0),(480,h-20,w,h-60,110,6)):m.linha(x,y,X,Y,.35+r.random()*.25,.35,g,235,p)
    for x,y in((306,26),(40,38),(40,401),(306,394),(772,42),(772,381)):m.no(x,y,.7+r.random()*.15,255,2)
    for x,y,t in((312,30,'88.0'),(46,42,'0.5'),(742,30,'12.8'),(312,398,'3.14')):m.num(x,y,t,.8,200)
    return m.o
salva(fundo(),'malha-fundo');salva(frente(),'malha-frente')

# ---- onde esta o rosto de cada um em cada quadro (centro dos olhos), em px do quadro
g=lambda q,k:int(q.get(k) or 0);saida={}
for quem in('lm','chaz','rilley','urso'):
    im=np.array(Image.open(f'{MOD}/images/characters/{quem}.png').convert('RGBA')).astype(int);R={}
    for q in ET.parse(f'{MOD}/images/characters/{quem}.xml').getroot():
        x,y,w,h=(g(q,k) for k in('x','y','width','height'));c=im[y:y+h,x:x+w];r_,g_,b_,a_=(c[...,i] for i in range(4))
        if quem=='urso':olho=(a_>200)&(r_>215)&(g_>205)&(b_>185);olho[26:]=False           # o branco do olho; mais embaixo e a sacola
        else:olho=(a_>200)&(b_>r_+12)&(r_>g_+8)&(b_>110)                                   # o lilas do olho, aberto ou fechado
        ys,xs=np.nonzero(olho);n=q.get('name')
        R[n]=(float(np.median(xs))-g(q,'frameX'),float(np.median(ys))-g(q,'frameY')) if len(xs)>=5 else None
    falta=[n for n in R if R[n] is None];ant=next(v for v in R.values() if v)
    for n in R:ant=R[n] or ant;saida.setdefault(n[:-4],[]).extend([round(ant[0]),round(ant[1])])
    print(quem,'quadros',len(R),'sem olho',len(falta),falta[:12])
print({k:v[:8] for k,v in saida.items()})
json.dump(saida,open(f'{MOD}/data/pausa-rosto.json','w'),separators=(',',':'))
