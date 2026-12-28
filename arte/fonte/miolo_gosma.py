# o corpo limpo, os tracos do rosto e o vazio vem em pixel art (exporta_px.js), ampliados 6x sem borrar; a gosma e os campos dela sao os mesmos de antes
# junta camadas do Miolo + gosma -> quadros finais em meia escala exata, pois tudo ali e grade de 2 px
import sys,json,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from PIL import Image;from multiprocessing import Pool;import gosma
from scipy import ndimage as nd
ENT,SAI,PIX=sys.argv[1:4];J=json.load(open(ENT+'/lista.json'));W,H=int(J['w']),int(J['h']);AQ=os.path.dirname(os.path.abspath(__file__))
COL={n:np.array(Image.open(f'{AQ}/colagens/{n}.png').convert('RGB')) for n in('miolo','chaz','rilley','lm','urso')}
DONOS=['chaz','rilley','lm','urso'];CHAO=int(H-20*.75)
def ciclo(n,i):                                                      # fase da gosma: idle emenda em 9 desenhos; canto segue; hold emenda em 3
    if n=='idle':return i,9
    if n.endswith('-hold'):return i,3
    if n.endswith('-end'):return 6+i,16
    return i,16
def cam(n,i):
    a=np.array(Image.open(f'{ENT}/{n}_{i}.png').convert('RGBA'));return [a[:,k*W:(k+1)*W] for k in range(a.shape[1]//W)]
def pix(n,i):                                                         # grade: o pixel do chao cai em y=766, x=420 (par, casado com a grade de 2 px da gosma)
    a=np.array(Image.open(f'{PIX}/{n}_{i}.png').convert('RGBA'));w=a.shape[1]//3;return [np.repeat(np.repeat(a[:,k*w:(k+1)*w],6,0),6,1)[2:2+H] for k in range(3)]
def faz(t):
    k,n,i=t;L=cam(n,i);I,F,V,G=[x[...,3]/255. for x in L[1:5]];C,F,V=pix(n,i);F=F[...,3]/255.;V=V[...,3]/255.;q,N=ciclo(n,i);sd=5
    yy=np.nonzero(C[...,3].any(1))[0];cab=(max(0,yy[0]),int(yy[0]+.48*(yy[-1]-yy[0])),0,W)
    o,m=gosma.infecta(C,I,F,V,G,COL['miolo'],q=q,n=N,seed=sd,chao=CHAO,cabeca=cab);Image.fromarray(o[::2,::2]).save(f'{SAI}/base/{n}_{i}.png')            # tudo esta em blocos de 2 px: a folha guarda 1 px por bloco (1/4 da memoria, mesma cara)
    if n.endswith('-end') or n in('joga','leva'):return                 # nessas ele nao canta: so o corpo
    for j,d in enumerate(['miolo']+DONOS):
        S=E=None
        if d!='miolo':
            if n=='idle':continue
            S=L[5+2*(j-1)][...,3]/255.;E=L[6+2*(j-1)]
            S=S*(1-0)                                              # forma roubada fica ATRAS do pao: so aparece onde nao ha corpo
        o,m=gosma.infecta(C,I,F,V,G,COL[d],q=q,n=N,seed=sd,chao=CHAO,cabeca=None,S=S,dens=1.35 if S is not None else 1.)
        if S is not None:
            E=np.repeat(np.repeat(E[::2,::2],2,0),2,1);e=(E[...,3]>127)&(V>.5);o[e]=E[e];o[e,3]=255
        r=np.zeros_like(o);k_=m['gosma'];r[k_]=o[k_];r[r[...,3]<128]=0;Image.fromarray(r[::2,::2]).save(f'{SAI}/{d}/{n}_{i}.png')
if __name__=='__main__':
    for d in['base','miolo']+DONOS:os.makedirs(f'{SAI}/{d}',exist_ok=True)
    ts=[(k,x['n'],x['i']) for k,x in enumerate(J['l'])]
    if len(sys.argv)>4:ts=[t for t in ts if t[1] in sys.argv[4].split(',')]
    with Pool(4) as p:p.map(faz,ts,chunksize=1)
