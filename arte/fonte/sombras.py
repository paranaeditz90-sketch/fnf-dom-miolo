"""Sombra no piso de quem esta de frente para o clarao: a silhueta do proprio personagem deitada para longe da luz.  uso: python3 sombras.py -> ../mod/images/efeitos/sombra-*.png
1 px = 8 do mundo. O pe fica em (16, 4) da imagem."""
import numpy as np,os
from PIL import Image
from folha import le,quadro
AQ=os.path.dirname(os.path.abspath(__file__));M=AQ+'/../mod/images/'
B4=(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])+.5)/16
def faz(c,pf,espelha=False):
    _,o=le(M+'characters/'+c);m=quadro(o[pf+'0000'])[...,3]>0;m=m[:,::-1] if espelha else m;ys,xs=np.nonzero(m);b=ys.max();cx=(xs[ys>b-6].min()+xs[ys>b-6].max())/2;W,H=112,22;a=np.zeros((H,W,4),np.uint8)
    for y in range(H):
        for x in range(W):
            alt=(y-4)/.26 if y>=4 else -1                                        # quanto da altura do corpo cai nesta linha
            if alt<0:s=abs((x-16)/17.)<1-((4-y)/4.)**2;k=1.
            else:
                X=x-16-alt*.92;j=int(round(b-alt));i=int(round(cx+X*.9));s=0<=j<m.shape[0] and 0<=i<m.shape[1] and m[j,i];k=1-.62*alt/62.
            if s and k>B4[y%4,x%4]*.9:a[y,x]=(9,5,12,255)
    Image.fromarray(a).save(M+f'efeitos/sombra-{c}.png',optimize=True);print(c,a[...,3].any(0).sum(),a[...,3].any(1).sum())
if __name__=='__main__':
    for c,p,e in(('lm','LM parado',False),('chaz','Chaz parado',False),('rilley','Rilley parado',False),('urso','Urso parado',True)):faz(c,p,e)
