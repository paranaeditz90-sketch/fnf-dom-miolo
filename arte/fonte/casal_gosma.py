# python3 casal_gosma.py PASTA quem[,quem] [animacoes] -> poe a mesma gosma do Miolo no Seu Sonho e na Dona Broa (le o que o exporta_casal.js fez)
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from PIL import Image;from multiprocessing import Pool;import gosma
def ciclo(n,i):return (i,9) if n=='idle' else (i,3) if n.endswith('-hold') else (6+i,16) if n.endswith('-end') else (i,16)   # igual ao miolo_gosma.py: emenda sem estalo
PASTA=sys.argv[1];CHAVE=['idle_0','singLEFT_2','singDOWN_2','singUP_2','singRIGHT_2']
def colagem(q):                                                                # o que aparece nas janelinhas: pedacos do proprio boneco, bem ampliados
    r=np.random.default_rng(len(q)*17+3);o=np.zeros((720,720,3),np.uint8);L=[]
    for n in CHAVE:
        a=np.array(Image.open(f'{PASTA}/{q}/{n}.png').convert('RGBA'));a=a[::6,:a.shape[1]//5][:,::6];y,x=np.nonzero(a[...,3]);L.append(a[y.min():y.max()+1,x.min():x.max()+1])
    for y in range(0,720,120):
        for x in range(0,720,180):
            for _ in range(60):
                a=L[r.integers(0,len(L))];j=r.integers(0,a.shape[0]-10);i=r.integers(0,a.shape[1]-15);c=a[j:j+10,i:i+15]
                if (c[...,3]>0).mean()>.93:break
            o[y:y+120,x:x+180]=np.repeat(np.repeat(c[...,:3],12,0),12,1)
    f=o.astype(float);m=f.mean(2,keepdims=True);return np.clip(m+(f-m)*1.35+12,0,255).astype(np.uint8)
def faz(t):
    q,n,i,col=t;a=np.array(Image.open(f'{PASTA}/{q}/{n}_{i}.png').convert('RGBA'));H=a.shape[0];w=a.shape[1]//5;C,I,F,V,G=[a[:,k*w:(k+1)*w] for k in range(5)]
    I,F,V,G=[x[...,3]/255. for x in(I,F,V,G)];k,N=ciclo(n,i);yy=np.nonzero(C[...,3].any(1))[0];cab=(int(yy[0]),int(yy[0]+.42*(yy[-1]-yy[0])),0,w)
    o,_=gosma.infecta(C.copy(),I,F,V,G,col,q=k,n=N,seed={'sonho':11,'broa':23}[q],chao=H-3*6+6,cabeca=cab,forca=.9,alcance=6);os.makedirs(f'{PASTA}/{q}_g',exist_ok=True);Image.fromarray(o[::2,::2]).save(f'{PASTA}/{q}_g/{n}_{i}.png')
if __name__=='__main__':
    ts=[]
    for q in sys.argv[2].split(','):
        c=colagem(q);so=sys.argv[3].split(',') if len(sys.argv)>3 else None
        ts+=[(q,x['n'],x['i'],c) for x in json.load(open(f'{PASTA}/{q}/lista.json'))['l'] if os.path.exists(f"{PASTA}/{q}/{x['n']}_{x['i']}.png") and(not so or f"{x['n']}_{x['i']}" in so)]
    with Pool(4) as p:p.map(faz,ts,chunksize=1)
    print(len(ts))
