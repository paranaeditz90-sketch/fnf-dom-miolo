"""Brasas que sobem, com o caminho gravado na folha: o jogo toca a animacao sozinho e o script nao precisa mexer em cada uma a cada quadro (era a conta mais cara do mod).
uso: python3 brasas.py  ->  ../mod/images/efeitos/brasas.png/.xml
12 caminhos ('via00-'..'via11-'), 24 quadros por segundo; 1 texel = 2 px do mundo, passos de 8 px como antes. O desenho so existe uma vez na folha: cada quadro muda apenas o deslocamento.
Canto de cima do quadro = (x da brasa - 40, 200) no mundo; a brasa nasce em y=1010."""
import numpy as np,os,math
from PIL import Image
from efeitos import brasas
AQ=os.path.dirname(os.path.abspath(__file__));D=os.path.join(AQ,'../mod/images/efeitos/');LW,LH=128,420
def folha():
    P=brasas();F=np.zeros((16,8*16+8,4),np.uint8);q=[]
    for i,a in enumerate(P):
        ys=np.nonzero(a[...,3].any(1))[0];xs=np.nonzero(a[...,3].any(0))[0];c=a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1];F[2:2+c.shape[0],2+i*16:2+i*16+c.shape[1]]=c;q.append((2+i*16,2,c.shape[1],c.shape[0]))
    F[F[...,3]==0]=0;vazio=(8*16+2,2,4,4);Image.fromarray(F).save(D+'brasas.png',optimize=True);l=[]
    for v in range(12):
        dura=1900+1700*((v*7+3)%12)/11;alt=380+420*((v*5+1)%12)/11;n=round(dura/1000*24)
        for k in range(n):
            f=k/n;x=round((150*f+34*math.sin(f*9+v*2.1)+40)/8)*4;y=round((1010-alt*f-200)/8)*4
            r=q[(v*3)%8] if f<.86 or math.floor(f*60)%2==0 else vazio
            assert 0<=x and x+r[2]<=LW and 0<=y and y+r[3]<=LH,(v,k,x,y);l.append(f'\t<SubTexture name="via{v:02d}-{k:04d}" x="{r[0]}" y="{r[1]}" width="{r[2]}" height="{r[3]}" frameX="{-x}" frameY="{-y}" frameWidth="{LW}" frameHeight="{LH}"/>\n')
    open(D+'brasas.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<TextureAtlas imagePath="brasas.png">\n'+''.join(l)+'</TextureAtlas>\n');return len(l)
if __name__=='__main__':print('brasas',folha())
