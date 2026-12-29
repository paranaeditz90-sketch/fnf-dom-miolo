"""Sons do menu de pausa (modo varredura): entrar, sair (o mesmo som ao contrario, mais rapido, como a animacao), trocar de opcao e o zumbido de fundo.
uso: python3 pausa_som.py PASTA_DO_MOD   Tudo sintese propria."""
import sys,os;import numpy as np;from pedalboard import *;from scipy.signal import resample_poly
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from sons import SR,f32,fx,cola,fim,banda,vento
from morte_som import grava,N,T
RD=np.random.default_rng(77)
def bipe(f,d=.05,g=1.,harm=.25):t=T(d);e=np.minimum(1,t/.002)*np.exp(-t*7/d*.6);return f32((np.sin(2*np.pi*f*t)+harm*np.sin(4*np.pi*f*t)+harm*.5*np.sin(6*np.pi*f*t))*e*g)
def entra():
    y=np.zeros(N(1.6),'float32')
    t=T(.5);cola(y,f32(np.sin(2*np.pi*(46*t+26*(1-np.exp(-t*22))/22*4))*np.exp(-t*9)*1.1),0,1.)                       # tranco grave: o tempo para
    cola(y,f32(banda(RD.normal(size=N(.09)),1800,9000)*np.exp(-T(.09)*55)*1.4),0,.7)
    cola(y,vento(.62,260,5200,.9,.8),.04,.75)                                                                            # a onda varrendo
    t=T(.75);f=220*2**(t/.75*1.5);cola(y,f32(np.sin(2*np.pi*np.cumsum(f)/SR+1.8*np.sin(2*np.pi*np.cumsum(f*2.01)/SR))*np.sin(np.pi*t/.75)**1.5*.30),.06,1.)
    for i,(a,f_) in enumerate(((.46,1976),(.52,2637),(.58,1976),(.64,3136),(.70,2637),(.77,3951),(.84,3136),(.91,3951))):cola(y,bipe(f_,.045,.20),a,1.)   # caixas se abrindo
    cola(y,bipe(1318.5,.34,.42,.12),1.02,1.);cola(y,bipe(1975.5,.34,.30,.12),1.05,1.)                                    # pronto: mi e si, do tom da musica
    return fim(fx(y,HighpassFilter(32),Reverb(room_size=.55,damping=.4,wet_level=.22,dry_level=1,width=1),Limiter(-2,80)),.35)
def sai():
    y=entra()[:N(1.25)][::-1].copy();y=resample_poly(y,20,27,axis=0);y[:N(.02)]*=np.linspace(0,1,N(.02))[:,None]         # 1,35x mais rapido, igual a animacao
    t=T(.3);b=f32(np.sin(2*np.pi*(52*t))*np.exp(-t*14)*.5);z=np.zeros((len(y)+N(.25),2),'float32');z[:len(y)]=y*.85;i=len(y)-N(.03);n=min(len(b),len(z)-i);z[i:i+n]+=b[:n,None];return fim(z,.2)
def passa():y=np.zeros(N(.14),'float32');cola(y,bipe(2637,.035,.6),0);cola(y,bipe(3520,.04,.45),.03);return fim(y,.03)
def zumbido():                                                               # 16 s que emendam: acorde parado de mi menor, bem baixo, com pulso lento e uns dados passando
    d=16.;n=N(d);t=np.arange(n)/SR;c=lambda f:round(f*d)/d;y=np.zeros((n,2))
    for f,g,p in((41.2,.55,0),(82.41,.42,.2),(123.47,.22,-.3),(164.81,.17,.35),(196.,.12,-.5),(246.94,.09,.5),(329.63,.045,-.2)):
        for k,dd in enumerate((-.0625,.0625)):
            o=np.sin(2*np.pi*c(f+dd*(1+f/160))*t+RD.random()*6)*(1+.35*np.sin(2*np.pi*(1+k)/d*t+RD.random()*6));l=.5+(p+(k-.5)*.5)*.5;y[:,0]+=o*g*(1-l);y[:,1]+=o*g*l
    r=np.tile(RD.normal(size=n),2);r=banda(r,500,2600)[n:];y+=(r*(.5+.5*np.sin(2*np.pi*2/d*t-1.2))**2*.05)[:,None]
    m=np.zeros((n*2,2),'float32')
    for k in range(4):                                                      # sonar a cada 4 s
        x=bipe([1318.5,987.8,1318.5,1480.][k],1.1,.16,.05);i=N(k*4+.5);m[i:i+len(x)]+=x[:,None]
    for k in range(26):x=bipe(float(RD.choice([1976,2637,3136,3951])),.03,.035);i=N(RD.random()*15.5);l=RD.random();m[i:i+len(x),0]+=x*l;m[i:i+len(x),1]+=x*(1-l)
    m=fx(m,Reverb(room_size=.8,damping=.5,wet_level=.4,dry_level=.8));m=m[:n]+m[n:]
    y=y*.55+m;return y/np.abs(y).max()*.6
def main(D):
    o=os.path.join(D,'shared/sounds/pausa');b=os.path.join(D,'shared/music/breakfast-varredura');os.makedirs(o,exist_ok=True);os.makedirs(b,exist_ok=True)
    for n,x in(('entra',entra()),('sai',sai()),('passa',passa())):grava(x,f'{o}/{n}.ogg')
    grava(zumbido(),f'{b}/breakfast-varredura.ogg')
if __name__=='__main__':main(sys.argv[1])
