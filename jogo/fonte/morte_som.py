"""Som da cena de morte: uma faixa pronta por versao (so LM / com todos / com todos e o Urso), nos tempos de scripts/modules/miolo-morte.hxc, e a musica da tela de morte.
uso: python3 morte_som.py PASTA_DO_MOD   Tudo sintese propria; a musica e um pedaco do nosso instrumental na metade da velocidade."""
import sys,os,subprocess;import numpy as np,soundfile as sf;from pedalboard import *;from scipy.signal import resample_poly
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from sons import SR,f32,fx,cola,fim,banda,vento,tranca,R
N=lambda d:int(d*SR);T=lambda d:np.arange(N(d))/SR
def corte():                                                               # lamina: ar curto, estalo e o metal cantando
    a=vento(.16,1800,9000,.9,.7);t=T(.9);m=sum(np.sin(2*np.pi*f*t+k)*np.exp(-t*d)*g for k,(f,d,g) in enumerate(((3170,9,.5),(4720,12,.35),(6890,16,.25),(2210,7,.25))));e=banda(R.normal(size=N(.9)),2500,11000)*np.exp(-t*60)*1.2
    y=np.zeros(N(1.0),'float32');cola(y,a,0,.6);cola(y,f32(m*.35+e*.5),.10);return fim(fx(y,HighpassFilter(500),Reverb(room_size=.6,wet_level=.25,dry_level=1)))
def molhado(d=.35,g=1.,f0=950,f1=230,n=5):                                  # carne: varreduras curtas e cheias de agua
    y=np.zeros(N(d+.15),'float32')
    for k in range(n):t=T(.03+.07*R.random());f=f0*(1+R.normal()*.3)*(f1/f0)**(t/t[-1]);s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.abs(np.sin(np.pi*t/t[-1]))**.6+banda(R.normal(size=len(t)),300,2600)*np.sin(np.pi*t/t[-1])*1.4;cola(y,f32(s*.5*(1-k/n*.5)),R.random()*d*.8*(k>0),g)
    return y
def jorro(d=.9,pulsos=5):                                                   # sangue esguichando, no pulso do coracao
    t=T(d);r=banda(R.normal(size=N(d)),700,4200)*(.25+.75*np.maximum(0,np.sin(2*np.pi*pulsos/d*t))**2)*np.exp(-t*1.6/d);y=f32(r*.55)
    for k in range(int(d*16)):cola(y,molhado(.03,.22,1500,500,1),R.random()*(d-.2))
    return y
def baque(f=70,d=.4,g=1.,duro=.4):t=T(d);return f32((np.sin(2*np.pi*(f*t+f*.35*(1-np.exp(-t*35))/35*6))*np.exp(-t*13)+banda(R.normal(size=N(d)),150,1400)*np.exp(-t*38)*duro)*g)
def estala(n=9,d=.22,g=1.):                                                 # osso
    y=np.zeros(N(d+.08),'float32')
    for k in range(n):t=T(.02+.02*R.random());cola(y,f32(banda(R.normal(size=len(t)),900,7000)*np.exp(-t*220)*2.2+np.sin(2*np.pi*(240+500*R.random())*t)*np.exp(-t*160)*.7),d*(k/n)+R.random()*.012,g*(.6+.4*R.random()))
    return y
def rasga(d=.42):                                                           # tecido abrindo: graos cada vez mais juntos ate arrebentar
    y=np.zeros(N(d+.1),'float32');p=0.
    while p<d:t=T(.016);cola(y,f32(banda(R.normal(size=len(t)),600,6500)*np.exp(-t*190)*2),p,.35+.75*p/d);p+=.028*(1-p/d*.82)+.002
    return y
def chia(d=1.,g=1.):                                                        # gosma: TV sem canal, triturada, engrossando
    t=T(d);e=(t/d)**1.3*(1-np.clip((t-d+.08)/.08,0,1));x=R.normal(size=N(d))*.5*(.5+.5*np.sign(np.sin(2*np.pi*(9+22*t/d)*t)))+np.sign(np.sin(2*np.pi*(47+30*np.floor(t*14)%3*18)*t))*.4+np.sin(2*np.pi*41*t)*.6;return f32(tranca(f32(x),13,5)*e*g)
def tranco_():t=T(.12);return tranca(f32(np.sign(np.sin(2*np.pi*(90+900*R.random())*t))*np.exp(-t*18)*.5+R.normal(size=len(t))*np.exp(-t*30)*.6),15,4)
def acorda():                                                               # os olhos abrem: golpe de TV com um grave que fica
    t=T(1.5);x=np.sign(np.sin(2*np.pi*np.cumsum(np.where((t*20).astype(int)%3==0,1180,np.where((t*20).astype(int)%3==1,311,740)))/SR))*np.exp(-t*9)*.6+R.normal(size=len(t))*np.exp(-t*12)*.6;g=np.sin(2*np.pi*(36*t+8*(1-np.exp(-t*20))))*np.exp(-t*1.9)*1.1+tranca(f32(np.sin(2*np.pi*55*t)),40,3)*np.exp(-t*2.6)*.35
    return fim(fx(f32(tranca(f32(x),11,5)+g),Distortion(7),Reverb(room_size=.7,wet_level=.22,dry_level=1)),.3)
def do_lm(L,s,v):                                                           # s = inicio, v = velocidade da animacao
    q=lambda n:s+n/24/v;L+=[(q(0)-.10,corte(),1.),(q(9),molhado(.3,1.,n=7),1.),(q(9),jorro(1.25,7),.95),(q(26),baque(82,.4,1.,.7),1.),(q(26),molhado(.12,.8,700,220,3),.9),(q(33),baque(95,.25,.6),.7),(q(37),baque(100,.2,.4),.5),(q(30),baque(70,.3,.6),.6),(q(40),baque(56,.5,1.1,.5),1.),(q(41),molhado(.2,.7),.7),(q(66),chia(24/24/v+.06),.75)]
    n=90
    for d in(2,2,2,2,2,2,3,3,3):L+=[(q(n),tranco_(),.55),(q(n),estala(3,.05,.7),.6)];n+=d
    L+=[(q(111)-.02,acorda(),1.),(q(111),estala(8,.12,1.),.9)]
def cena(quem):
    L=[]
    if quem=='miolo':do_lm(L,.35,1.);fimt=6.4
    else:
        L+=[(.40,chia(.45),.5),(.80,vento(.09,900,5000,.8,.8),.8),(.82,baque(62,.45,1.2,.9),1.),(.83,estala(6,.07,1.),.9),(.83,molhado(.35,1.,n=8),1.),(.9,jorro(.9,4),.7),(1.3,molhado(.3,.6),.5)]
        L+=[(1.80,vento(.2,300,1500,.9,.6),.6),(1.97,baque(90,.2,.8),.8),(1.97,chia(.3),.4),(2.18,estala(8,.4,.7),.7),(2.30,rasga(.52),1.),(2.83,baque(58,.5,1.2,1.),1.),(2.83,estala(12,.10,1.2),1.),(2.84,molhado(.5,1.2,n=12),1.),(2.9,jorro(1.1,3),.85),(3.22,baque(75,.35,.8),.8)]
        if quem=='urso':L+=[(2.90,chia(.5),.6),(3.40,baque(48,.6,1.4,1.),1.),(3.41,estala(14,.12,1.3),1.),(3.42,molhado(.3,1.,n=8),.9)]+[z for a in(3.65,3.86,4.08) for z in((a,estala(9,.12,1.),.85),(a,molhado(.14,.9),.8),(a,baque(60,.2,.7),.7))]+[(4.18,molhado(.12,.8,400,900,3),.7),(4.5,baque(140,.15,.4),.5)]
        do_lm(L,4.6 if quem=='urso' else 3.7,29/24);fimt=(4.6 if quem=='urso' else 3.7)+5.5
    if quem!='miolo':L=[(a+.55,x,g) for a,x,g in L]+[(0.,chia(.9),.28)];fimt+=.55   # .55 = 'atraso' do modulo
    y=np.zeros((N(fimt),2),'float32')
    for a,x,g in L:
        x=x if x.ndim==2 else np.stack([x,x],1);i=max(0,N(a));x=x[max(0,-N(a)):];n=min(len(x),len(y)-i);y[i:i+n]+=x[:n]*g
    y=y+fx(y,HighpassFilter(200),Reverb(room_size=.55,damping=.5,wet_level=1,dry_level=0))*.16
    return fim(fx(y,Compressor(-14,3,2,90),Gain(2.5),Limiter(-1.2,80)),.4)
def musica(inst):                                                           # verso do nosso instrumental, uma oitava abaixo e na metade do andamento, abafado, com chiado de TV: 8 compassos, emenda sem estalo
    x,sr=sf.read(inst);x=x.mean(1) if x.ndim==2 else x;x=resample_poly(x,SR,sr) if sr!=SR else x;b=60/170*4;a=x[int(8*b*SR):int(16*b*SR)];n=len(a)*2;m=f32(np.interp(np.arange(n)/2,np.arange(len(a)),a));l=np.concatenate([m,m])
    y=fx(l,LowpassFilter(720),LowpassFilter(1500),PeakFilter(180,2.5,.8),Reverb(room_size=.88,damping=.7,wet_level=.45,dry_level=.8,width=1),Compressor(-20,2.5,10,200))[n:2*n]
    t=np.arange(n)/SR;c=banda(R.normal(size=n),1800,6000)*.012*(1+.8*np.sign(np.sin(2*np.pi*t*round(n/SR*.7)/(n/SR))))
    for k in range(int(n/SR*3)):i=R.integers(0,n-400);c[i:i+int(R.integers(20,300))]+=R.normal()*.03
    y=y+c[:,None];return y/np.abs(y).max()*.72
def volta():                                                                # tentar de novo: a fita volta e estala
    t=T(3.4);f=90*np.exp(t*1.9);x=np.where(t<1.1,np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(t/1.1)**2*.4+R.normal(size=len(t))*(t/1.1)**2*.35,0);y=fx(tranca(f32(x),9,6),Reverb(room_size=.6,wet_level=.2,dry_level=1));a=acorda();i=N(1.1);n=min(len(a),len(y)-i);y[i:i+n]+=a[:n]*.9;return fim(fx(y,Limiter(-2,60)),.8)
def grava(x,p,q='5'):
    assert np.isfinite(x).all(),p
    x=x*min(1,.84/max(np.abs(x).max(),1e-9))                                 # folga: o ogg estica os picos
    os.makedirs(os.path.dirname(p),exist_ok=True);w='/tmp/_morte_%d.wav'%os.getpid();sf.write(w,x,SR);subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-c:a','libvorbis','-q:a',q,p],check=True);os.remove(w);print(os.path.basename(p),round(len(x)/SR,2),'s',os.path.getsize(p)//1024,'KB')
def main(D,inst=None):
    s=D+'/shared/sounds/gameplay/gameover/';m=D+'/shared/music/gameplay/gameover/'
    grava(np.zeros((N(.1),2),'float32'),s+'fnf_loss_sfx-miolo.ogg')          # o jogo sempre toca este no primeiro quadro; o nosso som e a faixa da cena
    for q in('miolo','juntos','urso'):grava(cena(q),s+f'morte-{q}.ogg')
    grava(musica(inst or D+'/songs/reasoning/Inst.ogg'),m+'gameOver-miolo.ogg','4');grava(volta(),m+'gameOverEnd-miolo.ogg')
if __name__=='__main__':main(*sys.argv[1:])
