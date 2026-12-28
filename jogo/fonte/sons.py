"""Sons dos golpes, no andamento da musica (passo = 88,2 ms).  uso: python3 sons.py PASTA
tiro = gravacao livre de escopeta (lensflare8642, CC0) com grave por baixo; o ferrolho ja vem dentro, pra tras 4 passos depois e pra frente em 6. O resto e sintese propria."""
import sys,os,subprocess,numpy as np,soundfile as sf
from pedalboard import *;from pedalboard.io import AudioFile;from scipy.signal import butter,sosfilt
V=os.path.join(os.path.dirname(os.path.abspath(__file__)),'');SR=44100;PS=60/170/4;f32=lambda x:np.asarray(x,'float32');R=np.random.default_rng(7)
def ler(p):
    with AudioFile(V+p).resampled_to(SR) as f:x=f.read(f.frames).mean(0)
    return f32(x/np.abs(x).max())
def fx(x,*p):x=f32(x);x=x if x.ndim==2 else np.stack([x,x],1);return Pedalboard(list(p))(x.T.copy(),SR).T
def cola(y,x,t,g=1.):i=int(t*SR);n=min(len(x),len(y)-i);y[i:i+n]+=x[:n]*g
def fim(x,s=.12):n=int(s*SR);x[-n:]*=(np.linspace(1,0,n)[:,None] if x.ndim==2 else np.linspace(1,0,n));return x
def banda(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def tiro(afina=1.,grave=52,cano=1.):
    ti=ler('sons/escopeta_tiro_lensflare.mp3');ti=ti[max(0,int(np.argmax(np.abs(ti)>.05))-20):]
    if afina!=1:ti=np.interp(np.arange(0,len(ti)-1,afina),np.arange(len(ti)),ti)
    y=np.zeros(int(1.15*SR),'float32');cola(y,ti,0);y=fx(y,LowShelfFilter(130,7),PeakFilter(2400,3,.8),Distortion(9))*.6;t=np.arange(int(.42*SR))/SR
    s=np.sin(2*np.pi*(grave*t+34*(1-np.exp(-t*26))/26*3.2))*np.exp(-t*7.5)*np.minimum(1,t*900);y[:len(s)]+=f32(s*.75*cano)[:,None]          # soco no peito
    c=banda(R.normal(size=int(.03*SR)),1800,9000)*np.exp(-np.arange(int(.03*SR))/SR*140);y[:len(c)]+=f32(c*.5)[:,None]                                  # estalo
    y+=fx(y,Reverb(room_size=.72,damping=.45,wet_level=1,dry_level=0,width=1))*.34
    bo=ler('sons/escopeta_bombeada_lensflare.mp3');b=np.zeros(len(y),'float32')
    for a_,z_,bate,ps in((.02,.40,.160,4),(.42,.84,.636,6)):
        p=bo[int(a_*SR):int(z_*SR)].copy();p[:200]*=np.linspace(0,1,200);p[-900:]*=np.linspace(1,0,900);p=np.interp(np.arange(0,len(p)-1,afina),np.arange(len(p)),p);cola(b,f32(p),ps*PS-(bate-a_)/afina)
    y+=fx(b,HighpassFilter(90),PeakFilter(2600,3,.8),Compressor(-18,3,3,60))*.62;return fim(fx(y,Limiter(-1.5,80)),.18)
def vento(d,f0,f1,g=1.,sobe=.35):                                           # ar passando: ruido com o filtro andando
    n=int(d*SR);x=R.normal(size=n);o=np.zeros(n);k=16
    for i in range(k):
        f=f0*(f1/f0)**(i/(k-1));w=np.clip(1-np.abs(np.arange(n)/n*(k-1)-i),0,1);o+=banda(x,f*.7,f*1.45)*w
    e=np.arange(n)/n;return f32(o/np.abs(o).max()*np.where(e<sobe,(e/sobe)**1.6,((1-e)/(1-sobe))**1.4)*g)
def tranca(x,h,b):return f32(np.round(np.repeat(x[::h],h)[:len(x)]*b)/b)     # so em som de infectado
def joga():
    x=vento(.62,260,2600,1.,.55);t=np.arange(len(x))/SR;x=x*.7+tranca(x,9,7)*.5;x[:]+=f32(np.sin(2*np.pi*(150*t-60*t*t))*np.exp(-t*7)*.45)
    for a in(.12,.20,.33):n=int(.018*SR);i=int(a*SR);x[i:i+n]=np.resize(x[i:i+n//3].copy(),n)*1.2
    return fim(fx(x,Reverb(room_size=.3,wet_level=.14,dry_level=1),Limiter(-3,60)))
def desvia():return fim(fx(vento(.30,700,3400,.9,.3),HighpassFilter(300),Reverb(room_size=.25,wet_level=.1,dry_level=1)),.05)
def estouro():
    n=int(.7*SR);t=np.arange(n)/SR;x=np.sin(2*np.pi*(62*t+20*(1-np.exp(-t*30))/30*4))*np.exp(-t*9);m=banda(R.normal(size=n),300,2600)*np.exp(-t*11)*(.6+.4*np.sign(np.sin(2*np.pi*38*t*(1-.5*t))));m/=np.abs(m).max()
    g=tranca(f32(m),14,5)*np.exp(-t*5);return fim(fx(f32(x*.9+m*.6+g*.45),Distortion(5),Reverb(room_size=.35,wet_level=.15,dry_level=1),Limiter(-2,60)))
def leva():                                                                 # o Miolo toma o tiro: TV perdendo o canal
    n=int(.5*SR);t=np.arange(n)/SR;p=np.sign(np.sin(2*np.pi*np.cumsum(np.where((t*22).astype(int)%3==0,880,np.where((t*22).astype(int)%3==1,233,1400))*(1-.6*t))/SR));x=p*.35+R.normal(size=n)*.22;x*=np.exp(-t*7)*((t*34).astype(int)%4!=1);return fim(fx(tranca(f32(x),6,6),HighpassFilter(180),LowpassFilter(7000)),.05)
def main(o):
    os.makedirs(o,exist_ok=True)
    for n,x,v in(('tiro',tiro(),.95),('tiro-chaz',tiro(1.17,63,.8),.9),('joga',joga(),.8),('desvia',desvia(),.55),('estouro',estouro(),.9),('leva',leva(),.55)):
        x=x/np.abs(x).max()*v;w=f'/tmp/_{n}.wav';sf.write(w,x,SR);subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-c:a','libvorbis','-q:a','5',f'{o}/{n}.ogg'],check=True);os.remove(w);print(n,round(len(x)/SR,2),'s',os.path.getsize(f'{o}/{n}.ogg')//1024,'KB',end='; ')
    print()
if __name__=='__main__':main(sys.argv[1])
