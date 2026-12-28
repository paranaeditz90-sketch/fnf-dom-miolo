# notas do Miolo (bloco preto com circuitos claros, borda em pixel; receptor cinza sujo; rabo de fios que desfia) + folhas das notas dos dois
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from PIL import Image;from scipy import ndimage as nd;from folha import empacota
T=sys.argv[1];AQ=os.path.dirname(os.path.abspath(__file__));D=AQ+'/../mod/images/notas/';os.makedirs(D,exist_ok=True)
LA=['Left','Down','Up','Right'];G=4;n=40;A=lambda f:np.array(Image.open(f).convert('RGBA'))
MK=A(T+'/mascaras.png')[...,3];COR=np.array([[196,140,236],[92,150,255],[96,214,120],[250,104,84]])
col=np.array(Image.open(AQ+'/colagens/miolo.png').convert('RGB'))
def grade(i):m=MK[:,160*i:160*i+160]/255.;return m.reshape(n,G,n,G).mean((1,3))>.5
def borda(m,r,k=1.):                                                    # borda em pixel: come e cresce em degraus de 1 px da grade, em grupos
    o=m.copy();e=m&~nd.binary_erosion(m);f=nd.binary_dilation(m)&~m;g=nd.zoom(r.random((6,6)),n/6,order=1)[:n,:n]
    o&=~(e&(r.random(m.shape)<.30*k)&(g>.45));o|=f&(r.random(m.shape)<.42*k)&(g>.4)
    for _ in range(int(5*k)):                                             # tracos soltos na horizontal
        y=r.integers(4,n-4);xs=np.nonzero(m[y])[0]
        if len(xs):
            l=r.integers(2,5)
            if r.random()<.5:o[y,max(0,xs[0]-1-l):xs[0]]=1
            else:o[y,xs[-1]+1:xs[-1]+1+l]=1
    return o
def circuito(m,seed):                                                   # caminhos de 1 px da grade, em L, com no na ponta. FIXO entre quadros
    r=np.random.default_rng(seed);d=nd.distance_transform_cdt(m,'taxicab');ok=d>2;c=np.zeros((n,n));occ=np.zeros((n,n),bool);t=0
    for _ in range(400):
        ys,xs=np.nonzero(ok&~nd.binary_dilation(occ,iterations=1))
        if not len(ys) or t>=9:break
        j=r.integers(len(ys));y,x=ys[j],xs[j];p=[(y,x)];dy,dx=[(0,1),(1,0),(0,-1),(-1,0)][r.integers(4)]
        for s in range(3):
            for _ in range(r.integers(3,8)):
                a,b=y+dy,x+dx
                if not(0<=a<n and 0<=b<n) or not ok[a,b] or occ[max(0,a-1):a+2,max(0,b-1):b+2].any() or (a,b) in p:break
                y,x=a,b;p.append((y,x))
            dy,dx=(dx,dy) if r.random()<.5 else (-dx,-dy)
        if len(p)<6:continue
        for a,b in p:c[a,b]=.75;occ[a,b]=1
        for a,b in(p[0],p[-1]):c[a,b]=1
        t+=1
    return c
def up(a,g=G):return np.repeat(np.repeat(a,g,0),g,1)
def nota(i,q):
    m=grade(i);r=np.random.default_rng(50+i*10+q);b=borda(m,r);c=circuito(m,300+i)*m;o=np.zeros((n,n,4),np.uint8);o[b]=(12,10,16,255)
    dentro=nd.binary_erosion(m,iterations=1);k=(232,228,236);cor=(np.array(k)*.45+COR[i]*.55)
    pul=((np.add.outer(np.arange(n),np.arange(n))//3+q*2)%8)<3                 # pulso de luz andando pelos fios
    for v,mk in((.62,(c>0)&~pul),(1.,(c>0)&pul)):o[mk,:3]=np.clip(cor*v+(40 if v==1 else 0),0,255)
    o[c==1,:3]=(255,255,255);e=m&~dentro&b;o[e,:3]=(38,34,46);ct=nd.binary_dilation(b,np.ones((3,3)))&~b;o[ct]=(214,208,220,255);return up(o)
def receptor(i,modo,q=0):
    m=grade(i);r=np.random.default_rng(80+i*10+q+{'static':0,'press':200,'confirm':400}[modo]);b=borda(m,r,.8 if modo!='confirm' else 1.5);T_=n if modo!='confirm' else 56;o=np.zeros((n,n,4),np.uint8);base={'static':(132,128,138),'press':(84,80,90),'confirm':(14,12,18)}[modo]
    o[b]=(*base,255);d=nd.binary_erosion(m,iterations=2);o[d&(modo!='confirm'),:3]=np.clip(np.array(base)*1.18,0,255)
    e=(b&~nd.binary_erosion(b,np.ones((3,3))));o[e,:3]=(20,17,24)
    if modo=='confirm':
        w=np.zeros((n,n),bool)
        for _ in range(26):y,x=r.integers(2,n-4,2);h,l=r.integers(1,4),r.integers(2,8);w[y:y+h,x:x+l]=1
        w&=m;s=col[(np.arange(n)*9+q*60+i*150)%768][:,(np.arange(n)*9+i*90)%768].astype(float);mx=s.max(-1,keepdims=True);s=np.where(mx<110,np.array([226,220,232]),np.clip(s*1.25,0,255));o[w,:3]=s[w]
    else:
        for _ in range(16):                                              # sujeira: tracos pretos horizontais
            y,x=r.integers(2,n-2,2);l=r.integers(2,7);k=m[y,x:x+l];o[y,x:x+l][k]=(24,20,28,255)
    if modo=='confirm':
        z=np.zeros((T_,T_,4),np.uint8);p=(T_-n)//2;z[p:p+n,p:p+n]=o
        for _ in range(12):
            y,x=r.integers(3,T_-3,2)
            if abs(y-T_/2)+abs(x-T_/2)>16 and not z[y,x,3]:z[y:y+r.integers(1,3),x:x+r.integers(2,7)]=(12,10,16,255) if r.random()<.6 else (*np.clip(COR[i]+20,0,255),255)
        o=z
    return up(o)
def rabo():                                                             # 8 colunas de 52 px, grade 4 na horizontal: 13 fios; corpo emenda em si mesmo
    W,H=13,32;o=np.zeros((H,W*8,4),np.uint8)
    for i in range(4):
        r=np.random.default_rng(700+i);tons=[(12,10,16)]*6+[(66,62,72)]*2+[(196,190,204)]+[tuple(int(v) for v in COR[i]*.8)]
        fios=[r.integers(2,11,1)[0]*0+x for x in range(2,11)];T1=[tons[r.integers(10)] for _ in fios];T1[4]=(12,10,16);T1[3]=(214,208,220);T1[6]=tuple(int(v) for v in COR[i])
        for x,t in zip(fios,T1):
            o[:,i*2*W+x]=(*t,255);gap=r.integers(0,H,2)
            if x in(2,10):
                for g in gap:o[g:g+r.integers(2,5),i*2*W+x]=0
            for g in r.integers(0,H-5,2):o[g:g+r.integers(2,5),i*2*W+x]=(12,10,16,255) if x not in(2,10) else o[g:g+1,i*2*W+x]
            fim=int(H*.5+r.integers(-6,11)) if x not in(5,6) else int(H*(.8 if x==5 else .72));fim=min(fim,int(H*.88));y=slice(0,fim);o[y,(i*2+1)*W+x]=o[y,i*2*W+x]
            o[:4,(i*2+1)*W+x]=(*t,255)
            if fim<H*.8 and r.random()<.7:g=fim+r.integers(1,4);o[g:min(g+r.integers(1,4),int(H*.88)),(i*2+1)*W+x]=(12,10,16,255)
    return up(o)
R=[]
R.append(empacota([(f'note{l}',[(A(f'{T}/lm_nota{i}.png'),1)]) for i,l in enumerate(LA)],D+'lm-notas'))
R.append(empacota([(f'static{l}',[(A(f'{T}/lm_static{i}.png'),1)]) for i,l in enumerate(LA)]+[(f'press{l}',[(A(f'{T}/lm_press{i}.png'),2)]) for i,l in enumerate(LA)]+[(f'confirm{l}',[(A(f'{T}/lm_confirm{i}_{f}.png'),1) for f in range(4)]) for i,l in enumerate(LA)],D+'lm-receptores'))
R.append(empacota([(f'note{l}',[(nota(i,q),2) for q in range(4)]) for i,l in enumerate(LA)],D+'miolo-notas'))
R.append(empacota([(f'static{l}',[(receptor(i,'static',q),2) for q in range(4)]) for i,l in enumerate(LA)]+[(f'press{l}',[(receptor(i,'press',q),1) for q in range(2)]) for i,l in enumerate(LA)]+[(f'confirm{l}',[(receptor(i,'confirm',q),1) for q in range(4)]) for i,l in enumerate(LA)],D+'miolo-receptores'))
Image.fromarray(A(T+'/lm_rabo.png')).save(D+'lm-rabo.png');Image.fromarray(rabo()).save(D+'miolo-rabo.png')
for r in R:print(r)
E2=lambda pf,l,**k:dict(prefix=f'{pf}{l}',**k)
for q,nome in(('lm','LM'),('miolo','Dom Miolo')):
    d=dict(version='1.1.0',name=f'{nome} (O Gosto do Miolo)',author='LM',fallback='funkin',assets=dict(note=dict(assetPath=f'shared:notas/{q}-notas',scale=.65,animated=q=='miolo',data={l.lower():E2('note',l,frameRate=24,looped=True) for l in LA}),
      noteStrumline=dict(assetPath=f'shared:notas/{q}-receptores',scale=.65,data={f'{l.lower()}{k}':E2(p,l,frameRate=24,looped=k in('Static','ConfirmHold')) for l in LA for k,p in(('Static','static'),('Press','press'),('Confirm','confirm'),('ConfirmHold','confirm'))}),
      holdNote=dict(assetPath=f'shared:notas/{q}-rabo',scale=1.,isPixel=False,data={})))
    os.makedirs(AQ+'/../mod/data/notestyles',exist_ok=True);json.dump(d,open(AQ+f'/../mod/data/notestyles/{q}.json','w'),indent=2,ensure_ascii=False)
# folha de conferencia
v=Image.new('RGB',(1500,760),(96,104,118));P=lambda a,x,y,e=1.:(lambda i:v.paste(i,(int(x),int(y)),i))((lambda i:i.resize((int(i.width*e),int(i.height*e)),1))(Image.fromarray(a)))
for i in range(4):
    P(A(f'{T}/lm_nota{i}.png'),i*170+5,5);P(A(f'{T}/lm_static{i}.png'),i*170+5,175);P(A(f'{T}/lm_confirm{i}_0.png'),i*170-20,330);P(nota(i,i),760+i*170,5);P(receptor(i,'static',i),760+i*170,175);P(receptor(i,'confirm',i),730+i*170,330)
for j,q in enumerate(('lm','miolo')):
    b=A(D+q+'-rabo.png');W=52
    for i in range(4):P(b[:,i*2*W:(i*2+1)*W],60+j*755+i*170,545);P(b[:,(i*2+1)*W:(i*2+2)*W],60+j*755+i*170,545+b.shape[0]-1)
v.save(T+'/notas.png')
