# icones em pixel art no formato novo do V-Slice (Sparrow, animacoes idle e losing): cabecas dos sprites no tamanho real; no do Miolo, 1 px = 1 bloco da gosma
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from PIL import Image;import gosma;from folha import empacota
P=sys.argv[1];AQ=os.path.dirname(os.path.abspath(__file__));S=AQ+'/../mod/images/icons/';os.makedirs(S,exist_ok=True);col=np.array(Image.open(AQ+'/colagens/miolo.png').convert('RGB'));R=[];V=[]
def centra(a,n):
    ys=np.nonzero(a[...,3].any(1))[0];xs=np.nonzero(a[...,3].any(0))[0];c=a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1];h,w=c.shape[:2];assert max(h,w)<=n,(h,w);o=np.zeros((n,n,4),np.uint8);y,x=(n-h)//2,(n-w)//2;o[y:y+h,x:x+w]=c;return o
for n in('urso',):                                                         # LM, Chaz e Rilley: caras.py
    a=[np.array(Image.open(f'{P}/{n}{i}.png').convert('RGBA')) for i in(0,1)];t=lambda q:max(np.ptp(np.nonzero(q[...,3])[0]),np.ptp(np.nonzero(q[...,3])[1]))+1;l=max(map(t,a))+1;l+=l&1
    a=[centra(q,l) for q in a];V.append((n,a));R.append(empacota([('idle',[(a[0],1)]),('losing',[(a[1],1)])],S+'icon-'+n))
o=[]
for i in(0,1):
    a=np.array(Image.open(f'{P}/mi{i}.png').convert('RGBA'));L=[a[:,k*300:(k+1)*300] for k in range(7)];d=[]
    for q in range(4 if i else 3):                                          # a gosma do icone tambem ferve
        r,_=gosma.infecta(L[0],L[1][...,3]/255.,L[5][...,3]/255.,L[6][...,3]/255.,L[4][...,3]/255.,col,q=q*3+2*i,n=12 if i else 9,seed=5,forca=.7);d.append((r[::2,::2],2))
    o.append(d)
R.append(empacota([('idle',o[0]),('losing',o[1])],S+'icon-dom-miolo'));V.append(('dom-miolo',[o[0][0][0],o[1][0][0]]))
for r in R:print(r)
v=Image.new('RGB',(2*310,620),(110,120,130))
for j,(n,a) in enumerate(V):
    for i in(0,1):q=Image.fromarray(a[i]).resize((300,300),0);v.paste(q,(j*310+5,i*310+5),q)
v.save(P+'/ic.png')
