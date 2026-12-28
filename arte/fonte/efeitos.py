"""Luz que vem de tras do Miolo e brasas, para o modulo miolo-efeitos.  uso: python3 efeitos.py
1 px daqui = 8 px do mundo (o pixel do cenario). Faixas de cor com reticula 4x4, nada de degrade liso.
luz.png/.xml: 'parede' (8 forcas, por cima da parede e atras de tudo) e 'chao' (8 forcas, por cima do piso), as duas para somar (blend add).
e 'brasa' (8 pedacinhos que sobem). Tudo na mesma folha, para o jogo desenhar de uma vez."""
import numpy as np,os
from folha import empacota
AQ=os.path.dirname(os.path.abspath(__file__));D=os.path.join(AQ,'../mod/images/efeitos/')
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.
RAMPA=np.array([(0,0,0),(34,10,3),(78,28,7),(142,62,16),(208,116,42),(250,184,104),(255,236,190)],np.uint8)   # quanto SOMA em cada faixa
def faixas(I):
    h,w=I.shape;d=np.tile(B4,(h//4+1,w//4+1))[:h,:w];n=len(RAMPA)-1;k=np.clip(np.floor(np.clip(I,0,1)*n+d*.98),0,n).astype(int)
    o=np.zeros((h,w,4),np.uint8);o[...,:3]=RAMPA[k];o[...,3]=np.where(k>0,255,0);return o
def parede():
    X0,Y0,w,h=-241,-100,216,113;ys,xs=np.mgrid[0:h,0:w];x=X0+8*xs+4.;y=Y0+8*ys+4.;r=[]
    for f in range(1,9):
        k=f/8.;lx=np.hypot((x-430)/(520+530*k),(y-380)/(470+420*k));I=(.45+.95*k)*np.clip(1-lx**1.25,0,1)
        raio=np.arctan2(y-380,x-430);I*=1+.10*np.sin(raio*22+1)*np.clip(lx*1.6,0,1)                       # raios largos bem de leve: a faixa fica torta, nao um circulo perfeito
        r.append(faixas(I));assert not r[-1][:,-1,3].any()                                                # tem que apagar antes da beirada direita, senao vira um risco reto
    return r
def chao():
    X0,Y0,w,h=-200,804,238,58;ys,xs=np.mgrid[0:h,0:w];x=X0+8*xs+4.;y=Y0+8*ys+4.;r=[]
    for f in range(1,9):
        k=f/8.;I=(.25+.70*k)*np.clip(1-np.hypot((x-500)/(560+640*k),(y-800)/(260+260*k))**1.2,0,1);r.append(faixas(I));assert not r[-1][:,-1,3].any()
    return r
def brasas():
    Q=(255,236,170);L=(255,150,44);V=(236,58,24);A=(255,206,74);C=(96,240,255);M=(255,64,200);G=(70,255,110)
    N=None;d=[[[Q,A],[A,L]],[[L,L,V]],[[A],[L],[V]],[[N,Q],[A,L],[V,N]],[[Q,A,L],[N,V,V]],[[C,C],[N,G]],[[M,M,Q]],[[A,Q,A],[L,L,V],[N,V,N]]];r=[]
    for m in d:
        o=np.zeros((3,3,4),np.uint8)
        for j,l in enumerate(m):
            for i,c in enumerate(l):
                if c:o[j,i]=c+(255,)
        r.append(np.repeat(np.repeat(o,4,0),4,1))                                  # 4 texels por pixel: pedaco de 1 texel o jogo nao desenha
    return r
if __name__=='__main__':
    print(empacota([('parede',[(a,1) for a in parede()]),('chao',[(a,1) for a in chao()]),('brasa',[(a,1) for a in brasas()])],D+'luz'))
