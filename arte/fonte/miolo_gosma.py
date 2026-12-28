# junta camadas do Miolo + gosma -> quadros finais (base em .75; vozes roubadas em meia escala exata, pois tudo ali e grade de 2 px)
import sys,json,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from PIL import Image;from multiprocessing import Pool;import gosma
from scipy import ndimage as nd
ENT,SAI=sys.argv[1:3];J=json.load(open(ENT+'/lista.json'));W,H=int(J['w']),int(J['h']);AQ=os.path.dirname(os.path.abspath(__file__))
COL={n:np.array(Image.open(f'{AQ}/colagens/{n}.png').convert('RGB')) for n in('miolo','chaz','rilley','lm','urso')}
DONOS=['chaz','rilley','lm','urso'];CHAO=int(H-20*.75)
def ciclo(n,i):                                                      # fase da gosma: idle emenda em 9 desenhos; canto segue; hold emenda em 3
    if n=='idle':return i,9
    if n.endswith('-hold'):return i,3
    if n.endswith('-end'):return 6+i,16
    return i,16
def cam(n,i):
    a=np.array(Image.open(f'{ENT}/{n}_{i}.png').convert('RGBA'));return [a[:,k*W:(k+1)*W] for k in range(a.shape[1]//W)]
def faz(t):
    k,n,i=t;L=cam(n,i);C=L[0];I,F,V,G=[x[...,3]/255. for x in L[1:5]];q,N=ciclo(n,i);sd=5
    yy=np.nonzero(C[...,3].any(1))[0];cab=(max(0,yy[0]),int(yy[0]+.48*(yy[-1]-yy[0])),0,W)
    o,m=gosma.infecta(C,I,F,V,G,COL['miolo'],q=q,n=N,seed=sd,chao=CHAO,cabeca=cab);Image.fromarray(o).save(f'{SAI}/base/{n}_{i}.png')
    if n.endswith('-end'):return
    for j,d in enumerate(['miolo']+DONOS):
        S=E=None
        if d!='miolo':
            if n=='idle':continue
            S=L[5+2*(j-1)][...,3]/255.;E=L[6+2*(j-1)]
            S=S*(1-0)                                              # forma roubada fica ATRAS do pao: so aparece onde nao ha corpo
        o,m=gosma.infecta(C,I,F,V,G,COL[d],q=q,n=N,seed=sd,chao=CHAO,cabeca=None,S=S,dens=1.35 if S is not None else 1.)
        if S is not None:
            e=E[...,3:]/255.*(V>.5)[...,None];o[...,:3]=(o[...,:3]*(1-e)+E[...,:3]*e).astype(np.uint8)
        r=np.zeros_like(o);k_=m['gosma'];r[k_]=o[k_];a=r.astype(float);p=a[...,:3]*(a[...,3:]/255);P=np.dstack([p,a[...,3]]);P=P.reshape(H//2,2,W//2,2,4).mean((1,3));al=np.maximum(P[...,3:],1e-6)
        z=np.dstack([P[...,:3]*255/al,P[...,3]]);z[P[...,3]<1]=0;Image.fromarray(np.clip(z+.5,0,255).astype(np.uint8)).save(f'{SAI}/{d}/{n}_{i}.png')
if __name__=='__main__':
    for d in['base','miolo']+DONOS:os.makedirs(f'{SAI}/{d}',exist_ok=True)
    ts=[(k,x['n'],x['i']) for k,x in enumerate(J['l'])]
    if len(sys.argv)>3:ts=[t for t in ts if t[1] in sys.argv[3].split(',')]
    with Pool(3) as p:p.map(faz,ts)
