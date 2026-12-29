"""Chart de verdade, tirado da partitura da musica (v11/partitura.py).  uso: python3 chart.py PASTA_data/songs/ID"""
import sys,os,json
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../v11'))
import partitura as pt
ST=60000/170/4;ID='reasoning'
VOZ={'miolo':'miolo','seg':'miolo-s','lm':'miolo-lm','chaz':'miolo-chaz','ril':'miolo-rilley','urso':'miolo-urso'}
def faixas(ns):                                                    # altura da nota -> seta. Grave = esquerda, agudo = direita, por frase
    ns=sorted(ns);fr=[];
    for n in ns:                                                   # frase nova: pausa de 8 passos ou 4 compassos
        if not fr or n[0]-fr[-1][-1][0]>=10 or n[0]//32!=fr[-1][0][0]//32:fr.append([])
        fr[-1].append(n)
    o=[];ant=None
    for f in fr:
        a=sorted({n[1] for n in f});k=len(a)
        for s,m,d,v in f:
            l=1 if k==1 else min(3,int(a.index(m)/(k-1)*3.999)) if k<4 else min(3,int(a.index(m)*4/k))
            if ant:
                gap=s-ant[0]
                if gap<6 and m!=ant[1] and l==ant[2]:l=l+1 if m>ant[1] else l-1
                if gap<6 and m!=ant[1] and l>3:l=2 if ant[2]!=2 else 1
                if gap<6 and m!=ant[1] and l<0:l=1 if ant[2]!=1 else 2
                if gap<=1 and l==ant[2]:l=ant[2]+(1 if ant[2]<2 else -1)      # nada de duas seguidas no mesmo dedo a 88 ms
            o.append([s,m,d,v,l]);ant=(s,m,l)
    return o
def ralo(ns,mn):                                                   # tira notas ate sobrar pelo menos mn passos entre elas, guardando as fortes
    ns=[list(n) for n in sorted(ns)]
    forca=lambda n:(4 if n[0]%16==0 else 3 if n[0]%8==0 else 2 if n[0]%4==0 else 1 if n[0]%2==0 else 0)+min(n[2],6)*.8
    while True:
        p=[i for i in range(len(ns)-1) if ns[i+1][0]-ns[i][0]<mn]
        if not p:return ns
        c={j for i in p for j in(i,i+1)};j=min(c,key=lambda i:(forca(ns[i]),-i));ns.pop(j)
def notas(ns,base,kind,mn=0,dobra=False):
    ns=faixas(ralo(ns,mn) if mn else ns);o=[]
    for i,(s,m,d,v,l) in enumerate(ns):
        prox=ns[i+1][0] if i+1<len(ns) else 1e9;c=min(d,prox-s-(1 if d>4 else .5));L=(c-1)*ST if d>=4 and c>=3 else 0
        n=dict(t=round(s*ST,3),d=base+l)
        if L>0:n['l']=round(L,3)
        k=kind(v)
        if k:n['k']=k
        o.append(n)
        if dobra and s%16==0 and d>=3 and prox-s>=3 and L==0:o.append({**n,'d':base+(l+2)%4})
    return o
# golpes: [compasso, passo, tipo, dificuldades]. Tiro: LM = seta da esquerda, Chaz = da direita, dupla = as duas. Ataque do Miolo: alto (abaixar, seta de baixo) ou rasteiro (pular, seta de cima)
GOLPES=[(18,8,'alto','enh'),(29,8,'lm','enh'),(30,12,'rasteiro','enh'),(37,8,'lm','enh'),(38,8,'alto','enh'),
        (81,8,'dupla','enh'),(83,0,'rasteiro','nh'),(88,8,'chaz','enh'),(89,8,'rolo','enh'),(92,8,'dupla','nh'),(93,8,'alto','enh'),(104,12,'chaz','enh'),(105,8,'alto','enh'),(106,8,'dupla','enh')]
def golpes(dif):
    o=[]
    for b,p,k,q in GOLPES:
        if dif[0] not in q:continue
        t=round((pt.B(b)+p)*ST,3)
        for l,n in {'lm':[(0,'atira-lm')],'chaz':[(3,'atira-chaz')],'dupla':[(0,'atira-lm'),(3,'atira-chaz')],'alto':[(1,'desvia-alto')],'rasteiro':[(2,'desvia-rasteiro')],'rolo':[(2,'desvia-rolo')]}[k]:o.append(dict(t=t,d=l,k=n))
    return o
def main(pasta):
    os.makedirs(pasta,exist_ok=True);B=pt.B
    MI=[(s,m,d,v) for (s,m,d),v in pt.MI+pt.FA]
    FS=[(s,m,d,'seg') for (s,m,d),v in pt.FS]                               # o que o Miolo canta se o LM segurar o tiro
    J=[(s,m,d,'lm') for s,m,d in pt.LM]+[(s,m,d,'chaz') for s,m,d in pt.CZ]+[(s,m,d,'rilley') for s,m,d in pt.RI]+[(s,m,d,'urso') for s,m,d in pt.UR]
    kj=lambda v:None if v=='lm' else v
    tiro=dict(t=round((B(78)+8)*ST,3),d=2,k='tiro')
    N={}
    for dif,mn,db in(('easy',4,False),('normal',2,False),('hard',0,True)):
        N[dif]=sorted(notas(J,0,kj,mn,db)+[tiro]+golpes(dif)+notas(MI,4,lambda v:VOZ[v])+notas(FS,4,lambda v:VOZ[v]),key=lambda n:(n['t'],n['d']))
    ch=dict(version='2.0.0',scrollSpeed=dict(easy=1.5,normal=1.9,hard=2.4),events=[],notes=N,generatedBy='reasoning/chart.py')
    json.dump(ch,open(f'{pasta}/{ID}-chart.json','w'),separators=(',',':'))
    md=dict(version='2.2.4',songName='Reasoning',artist='LM',charter='LM',offsets={},
      playData=dict(songVariations=[],difficulties=['easy','normal','hard'],characters=dict(player='lm',girlfriend='',opponent='dom-miolo',opponentVocals=['dom-miolo','segurou'],playerVocals=['lm']),
        stage='padaria',noteStyle='lm',ratings=dict(easy=3,normal=6,hard=10),album='dom-miolo',previewStart=39529,previewEnd=54529),
      generatedBy='reasoning/chart.py',timeFormat='ms',timeChanges=[dict(t=0,b=0,bpm=170,n=4,d=4,bt=[4,4,4,4])])
    json.dump(md,open(f'{pasta}/{ID}-metadata.json','w'),indent=1,ensure_ascii=False)
    for k,v in N.items():
        esp=[n for n in v if n.get('k','')[:5] in('atira','desvi')]                                                     # em volta de um golpe nao pode haver nota do jogador a menos de 4 passos
        for g in esp:
            for n in v:
                if n['d']<4 and n not in esp and n['t']-4*ST+1<g['t']<n['t']+n.get('l',0)+4*ST-1:raise SystemExit(f'golpe colado em nota: {k} {g} {n}')
        j=[n for n in v if n['d']<4];t=sorted({n['t'] for n in j});mx=max(sum(1 for x in t if a<=x<a+1000) for a in t);g=min(b-a for a,b in zip(t,t[1:]))
        lanes=[sum(n['d']==i for n in j) for i in range(4)]
        jack=sum(1 for a,b in zip(j,j[1:]) if a['d']==b['d'] and 0<b['t']-a['t']<100)
        sob=sum(1 for a in range(4) for x,y in zip([n for n in j if n['d']==a],[n for n in j if n['d']==a][1:]) if x['t']+x.get('l',0)>y['t']-40)
        print(k,'jogador',len(j),'segura',sum('l' in n for n in j),'setas',lanes,'max/s',mx,'menor gap',round(g),'ms; mesmo dedo<100ms',jack,'seguras coladas',sob,'| miolo',len(v)-len(j))
if __name__=='__main__':main(sys.argv[1])
