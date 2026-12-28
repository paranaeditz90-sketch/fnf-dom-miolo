import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from PIL import Image;import gosma
P=sys.argv[1];AQ=os.path.dirname(os.path.abspath(__file__));S=AQ+'/../mod/images/icons/';os.makedirs(S,exist_ok=True);col=np.array(Image.open(AQ+'/colagens/miolo.png').convert('RGB').resize((384,384),1))
o=Image.new('RGBA',(300,150))
for i in(0,1):o.paste(Image.open(f'{P}/lm{i}.png'),(150*i,0))
o.save(S+'icon-lm.png');o=Image.new('RGBA',(300,150))
for i in(0,1):
    a=np.array(Image.open(f'{P}/mi{i}.png').convert('RGBA'));L=[a[:,k*150:(k+1)*150] for k in range(5)]
    r,_=gosma.infecta(L[0],L[1][...,3]/255.,L[2][...,3]/255.,L[3][...,3]/255.,L[4][...,3]/255.,col,q=2+3*i,n=16,seed=5,forca=.7);o.paste(Image.fromarray(r),(150*i,0))
o.save(S+'icon-dom-miolo.png')
v=Image.new('RGB',(1200,620),(110,120,130))
for j,n in enumerate(('dom-miolo','lm')):
    q=Image.open(S+f'icon-{n}.png').resize((600,300),1);v.paste(q,(0,j*310),q);q=Image.open(S+f'icon-{n}.png');v.paste(q,(650,j*310+80),q)
v.save(P+'/ic.png')
