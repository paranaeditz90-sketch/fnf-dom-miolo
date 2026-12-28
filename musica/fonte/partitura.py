"""Miolo v10: a musica inteira. Composicao original. Tudo contado em passos (16 por compasso), 170 BPM."""
import numpy as np, mido
SR=44100; BPM=170; ST=60/BPM/4; BARS=108; N=int((BARS*16*ST+2.5)*SR); K0=-3; B=lambda b:b*16
SEC=dict(intro=0,verso=8,sobe=24,drop=28,roubo=44,urso=60,tiro=76,final=80,tom=96,fim=104)
K=lambda b:K0+(2 if b>=SEC['tom'] else 0)                       # ultimo refrao sobe um tom
R=np.random.default_rng(3)
# ---------- MELODIAS (escritas em re menor)
HOOK=[(0,69,2),(3,69,2),(6,74,4),(11,72,1),(12,74,2),(14,77,2),(16,76,3),(19,74,3),(22,70,4),(28,69,2),(30,70,2),(32,70,2),(35,70,2),(38,74,4),(43,72,1),(44,74,2),(46,79,2),(48,77,3),(51,76,3),(54,73,6),(62,69,2)]
RESP=[(0,69,2),(3,69,2),(6,74,4),(11,72,1),(12,74,2),(14,77,2),(16,79,3),(19,77,3),(22,74,4),(28,72,2),(30,74,2),(32,70,2),(35,70,2),(38,74,4),(43,76,1),(44,77,2),(46,79,2),(48,81,4),(52,79,2),(54,76,2),(56,73,4),(62,69,2)]
HOOK2=[(0,74,2),(2,72,1),(3,74,3),(6,69,4),(11,69,1),(12,72,2),(14,74,2),(16,76,3),(19,74,3),(22,72,4),(28,67,2),(30,72,2),(32,74,3),(35,72,3),(38,70,4),(43,70,1),(44,74,2),(46,77,2),(48,76,3),(51,77,1),(52,76,2),(54,73,6),(62,69,2)]
RESP2=[(0,74,2),(3,74,1),(4,77,2),(6,76,2),(8,74,4),(13,72,1),(14,74,2),(16,76,2),(19,76,1),(20,79,2),(22,76,2),(24,72,4),(30,72,2),(32,74,2),(35,74,1),(36,77,2),(38,79,2),(40,77,4),(45,74,1),(46,77,2),(48,76,2),(51,79,1),(52,81,4),(57,79,1),(58,76,2),(60,73,4)]
MB=[(0,74,1),(1,74,1),(2,77,2),(4,74,2),(6,70,2),(8,74,1),(9,74,1),(10,77,2),(12,79,2),(14,77,2),(16,76,1),(17,76,1),(18,79,2),(20,76,2),(22,72,2),(24,76,1),(25,76,1),(26,79,2),(28,77,2),(30,76,2),(32,77,3),(35,76,3),(38,74,2),(40,69,4),(46,72,2),(48,73,2),(50,73,1),(51,76,1),(52,79,4),(58,76,2),(60,73,4)]
LB=[(0,77,2),(3,77,1),(4,74,2),(6,77,2),(8,79,3),(11,77,1),(12,74,4),(16,79,2),(19,79,1),(20,76,2),(22,79,2),(24,81,3),(27,79,1),(28,76,4),(32,81,2),(34,79,1),(35,77,1),(36,76,2),(38,74,2),(40,77,2),(42,76,1),(43,74,1),(44,72,2),(46,69,2),(48,73,2),(50,76,2),(52,79,2),(54,81,8)]
FIM=[(0,69,2),(3,69,2),(6,74,4),(11,76,1),(12,77,2),(14,79,2),(16,81,3),(19,79,3),(22,77,2),(24,76,2),(26,73,6)]
# ---------- VARIACOES (v11): pedido do LM, pra ele e pro Miolo, so nos trechos que chamam atencao. A 1a volta de cada tema continua limpa pra grudar.
def troca(n,b,novo): return sorted([x for x in n if not B(b)<=x[0]<B(b+1)]+novo)                     # troca um compasso inteiro da frase
HOOK2V=troca(HOOK2,3,[(48,76,2),(50,77,1),(51,76,1),(52,73,1),(53,76,1),(54,79,2),(56,81,1),(57,79,1),(58,76,2),(60,73,2),(62,69,2)])
RESP2V=troca(RESP2,3,[(48,76,1),(49,79,1),(50,81,2),(52,82,1),(53,81,1),(54,79,2),(56,76,1),(57,79,1),(58,76,2),(60,73,4)])
MB1=troca(troca(MB,2,[(32,77,3),(35,76,3),(38,74,2),(40,69,1),(41,74,1),(42,77,1),(43,81,1),(44,77,2),(46,74,2)]),3,[(48,73,2),(50,73,1),(51,76,1),(52,79,1),(53,81,1),(54,79,1),(55,76,1),(56,79,2),(58,76,2),(60,73,4)])
LB1=troca(troca(LB,1,[(16,79,2),(19,79,1),(20,76,2),(22,79,2),(24,81,1),(25,79,1),(26,76,1),(27,79,1),(28,76,4)]),3,[(48,73,1),(49,76,1),(50,79,1),(51,76,1),(52,79,2),(54,81,8)])
MBV=[(0,74,1),(1,77,1),(2,82,2),(4,81,1),(5,79,1),(6,77,2),(8,74,1),(9,77,1),(10,74,1),(11,70,1),(12,74,2),(14,77,1),(15,79,1),(16,76,1),(17,79,1),(18,84,2),(20,82,1),(21,79,1),(22,76,2),(24,72,1),(25,76,1),(26,79,1),(27,76,1),(28,79,3),(31,81,1)]
LBV=[(0,81,2),(2,77,1),(3,74,1),(4,77,2),(6,81,2),(8,82,1),(9,81,1),(10,77,1),(11,74,1),(12,77,4),(16,73,1),(17,76,1),(18,79,1),(19,81,1),(20,82,2),(22,81,2),(24,79,1),(25,76,1),(26,79,2),(28,81,4)]
RESPV=[(0,69,2),(3,69,2),(6,74,2),(8,74,1),(9,72,1),(10,74,1),(11,76,1),(12,77,2),(14,74,2),(16,79,1),(17,77,1),(18,74,1),(19,77,2),(22,74,2),(24,70,1),(25,74,1),(26,77,1),(27,74,1),(28,72,2),(30,74,2),
  (32,70,2),(35,70,1),(36,74,1),(37,79,2),(40,74,1),(41,76,1),(42,77,1),(43,76,1),(44,77,2),(46,79,2),(48,81,2),(50,79,1),(51,76,1),(52,73,2),(54,76,1),(55,79,1),(56,81,2),(58,79,1),(59,76,1),(60,73,2),(62,69,2)]
GALOPE=[(16,77,1),(17,74,1),(18,70,1),(19,74,2),(22,77,1),(23,74,1),(24,70,2),(26,74,1),(27,77,1),(28,74,1),(29,72,1),(30,70,2)]
SUBIDA=[(48,76,1),(49,73,1),(50,76,1),(51,79,2),(54,76,1),(55,73,1),(56,69,2),(58,73,1),(59,76,1),(60,79,2),(62,81,2)]
FIMV=[x for x in FIM if x[0]<22]+[(22,77,1),(23,76,1),(24,73,1),(25,76,1),(26,79,1),(27,76,1),(28,73,4)]
TER={69:72,74:77,76:79,77:81,79:82,81:84,73:76}
CHZ=[(0,69,2),(2,72,2),(4,74,3),(8,74,2),(10,77,2),(12,74,3),(16,70,2),(18,74,2),(20,74,3),(24,77,2),(26,74,2),(28,70,4)]
RIL=[(0,74,3),(4,79,2),(6,77,3),(10,74,2),(12,70,4),(16,72,3),(20,76,2),(22,79,3),(26,76,2),(28,72,4)]
U1=[(0,69,5),(6,69,5),(12,72,4),(16,74,10),(28,72,3),(32,70,5),(38,69,5),(44,67,4),(48,64,12)]
U2=[(0,69,5),(6,69,5),(12,72,4),(16,77,10),(28,76,3),(32,74,5),(38,72,5),(44,70,4),(48,72,12)]
U3=[(0,74,5),(6,74,5),(12,77,4),(16,79,8),(26,76,5),(32,76,5),(38,72,5),(44,69,4),(48,74,12)]
U4=[(0,70,3),(6,70,3),(10,69,3),(16,69,2),(20,69,2),(24,73,7)]
def denso(h):
    o=[]
    for s,m,d in h:
        if d>=4: o+=[(s,m,2),(s+2,m,1),(s+3,m-2 if m%12!=1 else m+1,1)]+([(s+4,m,2)] if d>=6 else [])
        elif d==3: o+=[(s,m,1),(s+1,m,2)]
        else: o.append((s,m,d))
    return o
def picar(h):                                                   # a melodia do Urso gaguejando: longa vira 1-1-2-resto
    o=[]
    for s,m,d in h: o+=[(s,m,1),(s+1,m,1),(s+2,m,min(2,d-2))]+([(s+6,m,1),(s+7,m,1),(s+8,m,2)] if d>=10 else []) if d>=4 else [(s,m,d)]
    return o
def pr(n,a,z): return [(s-B(a),m,d) for s,m,d in n if B(a)<=s<B(z)]   # pedaco, em compassos
def em(n,b,k=0): return [(s+B(b),m+k+K(b),d) for s,m,d in n]
TERCA=lambda n:[(s,TER.get(m,m+3),d) for s,m,d in n]
# ---------- QUEM CANTA O QUE.  Miolo tem 'voz' propria ou roubada; cada final tem a sua lista
GM,GL,GC,GR,GU=-12,-24,-12,0,-12                                   # oitava de cada um
MI=[(x,'miolo') for x in em(HOOK,8,GM)+em(HOOK2V,16,GM)+em(pr(HOOK,0,1),24,GM)+em([(0,69,1),(1,69,1),(3,74,3)],26,GM)+em([(0,69,2),(2,69,2),(4,73,4)],27,GM)
    +em(pr(denso(HOOK),0,3),28,GM)+em(MB1,36,GM)]
MI+=[(x,'lm') for x in em([(s,m,d) for s,m,d in pr(denso(HOOK),3,4)],31,GM)]                       # rouba a voz do LM no refrao (aprovado)
MI+=[(x,'chaz') for x in em(CHZ,46,GC)]+[(x,'ril') for x in em(RIL,50,GR)]+[(x,'lm') for x in em(pr(MB,0,1)+[(16,73,2),(18,76,2),(20,79,3),(24,76,2),(26,73,6)],54,GL)]
zap=['chaz','ril','miolo','lm']; OIT=dict(chaz=GC,ril=GR,lm=GL,miolo=GM)                              # trocando de canal: cada tempo uma voz
for i in range(8): MI.append((em([((i%4)*4,(69,73,76,79,81,79,76,73)[i],3)],56+i//4,OIT[zap[i%4]])[0],zap[i%4]))
for i in range(8): MI.append((em([(i*2,(69,70,73,74,76,77,79,81)[i],2)],58,OIT[zap[(i*3)%4]])[0],zap[(i*3)%4]))
for i in range(6): MI.append((em([(i,82-i%2,1)],59,OIT[zap[(i+2)%4]])[0],zap[(i+2)%4]))
FA=[(x,'urso') for x in em(picar(U1),80,GU)]+[(x,'miolo') for x in em([(26,77,1),(27,76,1),(58,69,1),(59,73,1),(60,76,1)],80,GM)+em(MBV,88,GM)]+[(x,'urso') for x in em([(0,74,1),(1,74,1),(2,74,2),(4,77,4),(10,76,2),(12,74,4),(16,79,1),(17,79,1),(18,79,2),(20,76,4),(26,74,2),(28,72,4)],92,GU)]
FS=[(x,'miolo') for x in em(troca(troca(denso(HOOK),1,GALOPE),3,SUBIDA),80,GM)+em(pr(MB,0,2),88,GM)+em(MBV,92,GM)]
JUNTO=[(x,'miolo') for x in em(troca(HOOK,1,[(16,77,1),(17,74,1),(18,70,1),(19,74,3),(22,77,1),(23,74,1),(24,70,3),(28,69,2),(30,70,2)]),96,GM)+em(pr(HOOK2,0,1),100,GM)+em(pr(MB,0,1),101,GM)+em(FIMV,102,GM)+em([(0,62,8)],104,GM)]
U1F=U1; U2F=pr(U2,0,2)+[(32,74,5),(38,72,5),(44,74,4),(48,73,12)]
FA+=JUNTO+[(x,'urso') for x in em([(0,69,4),(6,69,4),(12,72,6)],105,GU)]; FS+=JUNTO
LM=em(RESP,12,GL)+em(RESP2V,20,GL)+em(pr(RESP,0,1),25,GL)+em([(8,72,1),(9,72,1),(11,77,3)],26,GL)+em([(0,73,2),(2,73,2),(4,76,4)],27,GL)+em(denso(RESP),32,GL)+em(LB1,40,GL)
LM+=em([(0,77,2),(3,77,1),(4,74,2),(6,77,2),(8,79,3),(11,77,1),(12,74,4),(16,73,2),(18,76,2),(20,79,3),(24,76,2),(26,73,6)],52,GL)
LM+=em(RESPV,84,GL)+em(pr(LB,2,4),90,GL)+em(LBV,94,GL)+em(troca(denso(RESP),3,[(48,81,2),(50,79,1),(51,76,1),(52,73,1),(53,76,1),(54,79,2),(56,81,1),(57,79,1),(58,76,1),(59,79,1),(60,81,2),(62,76,2)]),96,GL)+em([(0,74,2),(3,74,1),(4,77,2),(6,76,2),(8,74,1),(9,77,1),(10,81,1),(11,77,1),(12,74,1),(13,72,1),(14,74,2)],100,GL)+em(pr(LB,0,1),101,GL)+em(TERCA(FIMV),102,GL)+em([(0,74,6)],104,GL)
CZ=em(CHZ,44,GC); RI=em(RIL,48,GR)
UR=em(U1,62,GU)+em(U2,66,GU)+em(U3,70,GU)+em(U4,74,GU)
URS=em(U1F,84,GU)+em([(0,69,6),(8,72,6),(16,73,6),(24,76,8)],94,GU)+em(U1F,96,GU)+em(U2F,100,GU)+em([(0,78-12,12)],104,GU)+em([(0,69,5),(6,69,5),(12,72,3),(16,74,14)],105,GU)   # so existe se o LM segurou
FANT=em(picar(U1F),96,GU)+em(picar(U2F),100,GU)                  # atirou: a voz roubada do Urso assombrando o ultimo refrao
PUXA=[(62,-3.5),(64,-3),(66,-4),(68,-3),(70,-4),(72,-3),(74,-4),(75,-3.5),(76,2)]                       # onde ele puxa o ar (compasso, passo)
# ---------- HARMONIA
C={'Dm':(38,[62,65,69]),'D':(38,[62,66,69]),'Bb':(34,[62,65,70]),'Gm':(31,[62,67,70]),'A':(33,[61,64,69]),'Am':(33,[60,64,69]),'F':(29,[60,65,69]),'C':(36,[60,64,67])}
H=('Dm A Dm Bb Gm A Gm A '+'Dm Bb Gm A '*2+'Dm C Bb A '*2+'Dm F A A '+'Dm Bb Gm A '*2+'Bb C Dm A '*2+'Dm Bb Dm Bb Gm C Gm C Bb A Bb A A A A A '
   +'F F F Bb Gm C F Bb Gm C Bb C Am Dm Gm A '+'A A A A '+'Dm Bb Gm A '*2+'Bb C Dm A '*2+'Dm Bb Gm A Dm Bb Dm A '+'Dm Dm Dm Dm').split(); assert len(H)==BARS
T={k:[] for k in('caixinha','violao','cordas','coro','gtE','gtD','baixo','bat','cordasS','violaoS','coroS','caixinhaA','cordasA','coroA')}
def n(t,s,m,d,v,hum=0): T[t].append((max(0,s+hum*R.normal()/ST/1000) if hum else s,int(m),d,int(np.clip(v+R.integers(-5,6),1,127))))
def chug(s,r,qs,v=98,x3=False,dr=1.1):
    for g in('gtE','gtD'):
        for q in qs:
            for x in(r+12,r+19)+((r+24,) if x3 else ()): n(g,s+q,x,dr,v,3)
for b,c in enumerate(H):
    r,ch=C[c]; r+=K(b); ch=[x+K(b) for x in ch]; s=B(b); sec=[k for k,v in SEC.items() if v<=b][-1]; drop=sec in('drop','final','tom'); cheio=b in(28,32,36,40,80,84,88,92,96,100)
    ar=[ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+24,ch[2]+12,ch[1]+12]
    if sec=='intro':
        for i in range(8): n('caixinha',s+i*2,ar[i%6],3,84,4)
        if b in(0,1,4,5):
            for q,m,d in pr(HOOK,0,2) if b in(0,4) else []: n('caixinha',s+q,m+K0+12,d,114)
        if b>=4:
            for x in ch: n('cordas',s,x,15.6,58+4*(b-4),3)
            n('baixo',s,r+12,14,80)
        if b==7:
            for q in range(8,16,2): n('bat',s+q,42,1,60+q*2)
    if sec=='verso':
        forte=b>=16
        for x in ch: n('cordas',s,x,15.6,78 if forte else 64,3)
        for q,d in((0,2),(3,2),(6,4),(11,1),(12,2),(14,2)): n('baixo',s+q,r+12,d*.9,110)
        chug(s,r,(0,3,6) if not forte else (0,2,3,6,8,11,12,14),98 if not forte else 104)
        for q in((0,3,6,11) if not forte else (0,3,6,8,11,14)): n('bat',s+q,36,1,118)
        for q in(4,12): n('bat',s+q,38,1,120)
        for q in range(0,16,2): n('bat',s+q,42 if not forte or q%8 else 46,1,92 if q%4 else 72,2)
        if b%4==3:
            for q in(13,14,15): n('bat',s+q,(38,45,43)[q-13],1,86+q)
        if b in(8,12,16,20): n('bat',s,49,1,104)
    if sec=='sobe':
        for i in range(8 if b!=27 else 5): n('caixinha',s+i*2,ar[i%6]+(12 if b>=26 else 0),3,92,4)
        for x in ch: n('cordas',s,x+12*(b>=26),15.6 if b!=27 else 9,76+8*(b-24),3)
        n('baixo',s,r+12,14 if b!=27 else 9,100)
        passo=(4,2,1,1)[b-24]
        for q in range(0,16 if b!=27 else 10,passo): n('bat',s+q,38,1,52+(b-24)*14+q*1.4)
        if b<27: n('bat',s,36,1,116); n('bat',s+8,36,1,112)
        if b==24: n('bat',s,49,1,108)
    if drop:
        pesado=sec=='tom'
        for x in ch: n('cordas',s,x+12,15.6,104,3)
        if b>=36 and sec=='drop' or b>=88:
            for x in ch: n('coro',s,x,15.5,100 if not pesado else 116)
        for q,d in((0,1),(1,1),(3,2),(6,3),(9,1),(10,1),(11,1),(12,2),(14,1),(15,1)):
            n('baixo',s+q,r+12,d*.9,118); chug(s,r,(q,),116,True,d*.92)
        ks=(0,1,3,6,9,10,12,15) if not(b>=88) else (0,1,2,3,6,7,8,9,10,11,14,15) if not pesado else tuple(q for q in range(16) if q not in(4,12))
        for q in ks: n('bat',s+q,36,1,122 if q%2==0 else 112)
        for q in(4,12): n('bat',s+q,38,1,127)
        if b%2:
            for q in(7,13,14): n('bat',s+q,38,1,62 if q==7 else 100)
        if b%4==3:
            for q in(12,13,14,15): n('bat',s+q,(48,47,45,43)[q-12],1,112)
        for q in range(0,16,2): n('bat',s+q,46 if b%8<4 and not pesado else 51,1,100 if q%4==0 else 80,2)
        if cheio: n('bat',s,49,1,127); n('bat',s,57,1,115)
    if sec=='roubo':
        zapp=b>=56
        for x in ch: n('cordas',s,x+(12 if zapp else 0),15.6,72+(14 if zapp else 0),3)
        limpo=b in(44,45,48,49,52,53)                                            # quem ta sao canta com a base leve; quando o Miolo imita, o peso cai
        if limpo:
            n('baixo',s,r+12,7,96); n('baixo',s+8,r+12,7,90); n('bat',s,36,1,110); n('bat',s+8,38,1,104)
            for q in range(0,16,4): n('bat',s+q,42,1,74)
            for i in range(8): n('caixinha',s+i*2,ar[i%6],3,70,4)
        elif b<59:
            pq=(0,1,3,6,10,11) if not zapp else (0,2,4,6,8,10,12,14)
            for q in pq: n('baixo',s+q,r+(0 if r+K0>28 else 12),1.2,122)
            chug(s,r-(12 if r+12>47 else 0),pq,120,True)
            for q in pq: n('bat',s+q,36,1,120)
            n('bat',s+8,38,1,127); n('bat',s+8,40,1,110); n('bat',s,57,1,104)
            for q in range(0,16,4): n('bat',s+q,51,1,96)
            if b==58:
                for q in range(8,16): n('bat',s+q,38,1,70+q*3)
        else:
            for q in range(6): n('bat',s+q,38,1,112+q*2); n('bat',s+q,36,1,120)
            chug(s,r,range(6),120,True)
    if sec=='urso':
        if b>=60:
            if b<62: n('violao',s,r+12,14,60); n('violao',s+4,ch[2],10,54); n('violao',s+8,ch[1]+12,8,50)
            else:
                vv=66+min(b-62,10)*1.6; fim_=b>=74
                n('violao',s,r+12 if r>28 else r+24,12,vv+8); n('violao',s+8,(r+19) if r>24 else r+31,7,vv)
                for q,x in(((3,0),(6,1),(8,2),(11,1),(14,2)) if b>=66 else ((4,0),(6,1),(8,2),(10,1),(12,2),(14,1))): 
                    if not fim_ or q<=8: n('violao',s+q,ch[x],5,vv-6,6)
                if b>=66:
                    for q in((3,6,11) if not fim_ else ()): n('violao',s+q,ch[2],4,vv-12,6)
        if 66<=b<74:
            for x in ch: n('cordas',s,x,15.8,44+(b-66)*4,3)
            if b>=70:
                for x in ch: n('coro',s,x,15.8,50)
                n('baixo',s,r+12,15,62)
        if b>=74:
            for x in(ch[0]-12,ch[2]-12): n('cordas',s,x,15.8,52)
    if sec=='tiro' and b<78:
        for x in(57+K0,58+K0,81+K0,82+K0): n('cordas',s,x,15.9,60+22*(b-76))
    if b==104:
        for k in(36,38,49,57): n('bat',s,k,1,127)
        n('baixo',s,r+12,12,122); chug(s,r,(0,),122,True,12)
        for x in ch: n('coroS',s,x+(1 if x==ch[1] else 0),15,112); n('cordasS',s,x+12+(1 if x==ch[1] else 0),15.8,104)          # segurou: acorde maior
        for x in(ch[0],ch[1],ch[2],ch[0]+1): n('coroA',s,x,15,108); n('cordasA',s,x+12,15.8,100)                                # atirou: menor, com uma nota errada dentro
k=K(104)
for i,x in enumerate((50,57,62,66,69,66,62,66)): n('violaoS',B(105)+i*2,x+k,6,72,6)
for i,x in enumerate((46,53,58,62,65,62,58,62)): n('violaoS',B(106)+i*2,x+k,6,66,6)
for i,x in enumerate((50,57,62,66,69,74)): n('violaoS',B(107)+i*3,x+k,14,62-i*3,6)
for b,cc in((105,(62,66,69)),(106,(62,65,70)),(107,(62,66,69))):
    for x in cc: n('cordasS',B(b),x+k,15.8,56)
for q,m,d in((0,69,4),(6,69,4),(12,72,5),(20,74,6),(28,73,3),(34,73,3)): n('caixinhaA',B(105)+q,m+k+12,d,92-q)                    # atirou: caixinha para no meio da frase
PROG={'caixinha':('MS',10),'violao':('MS',24),'cordas':('MS',48),'coro':('FL',52),'gtE':('MS',30),'gtD':('FL',30),'baixo':('MS',34),'bat':('MS',16),'cordasS':('MS',48),'violaoS':('MS',24),'coroS':('FL',52),'caixinhaA':('MS',10),'cordasA':('MS',48),'coroA':('FL',52)}
def midi(path,tr):
    m=mido.MidiFile(ticks_per_beat=480)
    for i,(nome,ns,pg,ch) in enumerate(tr):
        t=mido.MidiTrack(); m.tracks.append(t); t.append(mido.MetaMessage('track_name',name=nome))
        if i==0: t.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(BPM)))
        t.append(mido.Message('program_change',program=pg,channel=ch)); ev=[]
        for s,p,d,v in ns: a=max(0,round(s*120)); ev+=[(a,1,p,v),(a+max(20,round(d*120)),0,p,0)]
        last=0
        for a,on,p,v in sorted(ev): t.append(mido.Message('note_on' if on else 'note_off',note=p,velocity=v,time=a-last,channel=ch)); last=a
    m.save(path)
if __name__=='__main__':
    print('duracao %.1f s (%d compassos)'%(BARS*16*ST,BARS)); print({k:'%d:%04.1f'%divmod(v*16*ST,60) for k,v in SEC.items()})
    for nome,l in(('miolo atirou',[x for x,_ in MI+FA]),('miolo segurou',[x for x,_ in MI+FS]),('lm',LM),('chaz',CZ),('ril',RI),('urso',UR),('urso segurou',URS)):
        l=sorted(l); m=[x[1] for x in l]; ov=[(a[0]//16,a[0]%16) for a,b in zip(l,l[1:]) if a[0]+a[2]>b[0]]; print(f'{nome}: {len(l)} notas, altura {min(m)}-{max(m)}, sobrepostas {ov[:6]}')
    for v in('chaz','ril','lm','urso'): m=[x[1] for x,q in MI+FA if q==v]; print(' roubada',v,min(m),max(m),len(m))
    # nota cantada x acorde: tempo forte fora do acorde
    PC=lambda b:{(x+K(b))%12 for x in C[H[b]][1]}
    for nome,l in(('lm',LM),('miolo',[x for x,_ in MI+FS]),('urso',UR+URS),('chaz',CZ),('ril',RI)):
        f=[(s//16,s%16,m) for s,m,d in l if s%8==0 and d>=2 and m%12 not in PC(int(s//16))]; print(nome,'tempo forte fora do acorde:',len(f),f[:14])
