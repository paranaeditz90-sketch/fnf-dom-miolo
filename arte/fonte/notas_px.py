# setas do LM em pixel art (limpas): grade de 20 px, guardadas no tamanho real; saem em TEMP/lm_*.png para notas.py
import sys,numpy as np;from PIL import Image;from scipy import ndimage as nd
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
COR=[['#b877e6','#7c3fb0','#ecd2ff'],['#3f8cff','#2356c4','#c6e4ff'],['#45c463','#1f8442','#ccfac8'],['#f0503f','#ad2430','#ffd0b8']];K='#160d1c'  # corpo, sombra, luz: esquerda, baixo, cima, direita
GIRA=[1,2,0,3];OITO=np.ones((3,3),bool)
def forma(n=16):                                                            # seta para CIMA, simetrica, n par
    m=np.zeros((n,n),bool);c=n//2
    for y in range(c):m[y,c-y-1:c+y+1]=1
    m[c,:]=1;m[c+1,1:n-1]=1;m[c+2:,c-4:c+4]=1;m[c+1,1:3]=1;return m
MARCA=[(4,7),(4,8),(5,7),(5,8),(6,7),(6,8),(7,4),(8,4),(8,5),(7,11),(8,11),(8,10)]            # as tres marcas da testa
def poe(T,m,y=None,x=None):
    o=np.zeros((T,T),bool);n=m.shape[0];p=(T-n)//2;o[p:p+n,p:p+n]=m;return o
def seta(i,modo,f=0):
    T=28 if modo=='confirm' else 20;g=np.rot90(forma(14 if modo=='press' else 16),GIRA[i]);m=poe(T,g);a,b,l=COR[i]
    if modo=='static':a,b,l='#8b8296','#5f576b','#bab2c4'
    if modo=='press':a,b,l=b,'#3a2348' if i==0 else '#142f70' if i==1 else '#0f4a26' if i==2 else '#64131f',a
    if modo=='confirm':a,b,l='#ffffff' if f<2 else l,l if f<2 else a,'#ffffff'
    o=np.zeros((T,T,4),np.uint8);c=lambda k,v:o.__setitem__(k,(*hx(v),255));ct=nd.binary_dilation(m)&~m
    if modo=='confirm':                                                     # clarao em degraus: aro grosso que afina + faiscas quadradas que se abrem
        r1=nd.binary_dilation(m,OITO,iterations=[3,3,2,2][f])&~nd.binary_dilation(m);c(r1,COR[i][0]);r0=nd.binary_dilation(m,OITO,iterations=2)&~nd.binary_dilation(m);c(r0,COR[i][2] if f<2 else COR[i][0])
    c(ct,K);c(m,a);v=lambda dy,dx:np.roll(np.roll(m,dy,0),dx,1)
    som=m&~(v(-1,0)&v(0,-1));c(som,b)
    if modo!='confirm':som2=m&~v(-2,0)&~som;c(som2&(modo=='nota'),b)
    luz=m&~(v(1,0)&v(0,1))&~(m&~v(-1,0));c(luz,l)
    if modo=='nota':
        k=np.zeros((16,16),bool)
        for y,x in MARCA:k[y,x]=1
        c(poe(T,np.rot90(k,GIRA[i])),l)
    if modo=='confirm':
        d=[10,12,13,13][f]
        for q in range(8):
            an=q*np.pi/4+np.pi/8;y,x=int(round(13.5+d*np.sin(an)*1.02)),int(round(13.5+d*np.cos(an)*1.02));s=2 if f<2 else 1
            if f<3 or q%2:c((slice(max(0,min(T-s,y)),max(0,min(T-s,y))+s),slice(max(0,min(T-s,x)),max(0,min(T-s,x))+s)),COR[i][2] if q%2 else '#ffffff')
    return o
def rabo(W=10,H=24):                                                        # 8 colunas: corpo e ponta por direcao; o corpo emenda em si mesmo
    o=np.zeros((H,W*8,4),np.uint8)
    for i,(a,b,l) in enumerate(COR):
        for p in(0,1):
            f=H if not p else H-2;x=(i*2+p)*W
            for u,c in zip(range(1,9),[K,l,a,a,a,a,b,K]):o[:f,x+u]=(*hx(c),255)
            if p:o[f-3:,x:x+W]=0;o[f-3,x+2:x+8]=(*hx(b),255);o[f-3,x+1]=o[f-3,x+8]=o[f-3,x+2]=o[f-3,x+7]=(*hx(K),255);o[f-2,x+3:x+7]=(*hx(K),255)
    return o
if __name__=='__main__':
    T=sys.argv[1];g=lambda a,n:Image.fromarray(a).save(f'{T}/{n}.png')
    for i in range(4):
        for m in('nota','static','press'):g(seta(i,m),f'lm_{m}{i}')
        for f in range(4):g(seta(i,'confirm',f),f'lm_confirm{i}_{f}')
    g(rabo(),'lm_rabo');v=Image.new('RGBA',(28*8,28*4),(96,104,118,255))
    for i in range(4):
        for j,(m,f) in enumerate((('nota',0),('static',0),('press',0),('confirm',0),('confirm',1),('confirm',2),('confirm',3))):q=Image.fromarray(seta(i,m,f));v.alpha_composite(q,(j*28+(28-q.width)//2,i*28+(28-q.height)//2))
        r=Image.fromarray(rabo()[:, i*20:i*20+20]);v.alpha_composite(r,(7*28+4,i*28+2))
    v.convert('RGB').resize((28*8*7,28*4*7),0).save(T+'/notas_px.png')
