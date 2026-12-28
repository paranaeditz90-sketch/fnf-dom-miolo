"""Vozes, cada uma no seu canal. Quem ta sao sai limpo daqui e NUNCA passa por glitch."""
import numpy as np,json,pickle,sys
from multiprocessing import Pool
from scipy.signal import butter,sosfilt
from pedalboard import time_stretch
from pedalboard.io import AudioFile
from partitura import *
def ler(p):
    with AudioFile(p).resampled_to(SR) as a: return a.read(int(a.frames)).mean(0)
lp=lambda x,hz:sosfilt(butter(2,hz,'low',fs=SR,output='sos'),x); hp=lambda x,hz:sosfilt(butter(2,hz,'high',fs=SR,output='sos'),x)
# ---------- Miolo (voz aprovada, igual a do teste)
def f0(x,lo,hi,hop=220,w=1400):
    f=[];q=[];h=np.hanning(w);W=np.fft.irfft(abs(np.fft.rfft(h,4*w))**2);A_,B_=int(SR/hi),int(SR/lo)
    for i in range(0,len(x)-w,hop):
        s=x[i:i+w]; a=np.fft.irfft(abs(np.fft.rfft((s-s.mean())*h,4*w))**2); r=a[A_:B_]/(a[0]+1e-9)*W[0]/W[A_:B_]; k=r.argmax(); f.append(SR/(k+A_)); q.append(r[k])
    return np.array(f),np.array(q),np.arange(len(f))*hop+w/2
def plano(x,lo,hi,alvo,qmin):
    f,q,t=f0(x,lo,hi); ok=q>qmin; f=np.interp(np.arange(len(x)),t[ok],f[ok]); pos=np.concatenate([[0],np.cumsum(f)])[:-1]/alvo; return np.interp(np.arange(0,pos[-1]),pos,x)
def marcas(x,P):
    e=np.convolve(np.abs(x),np.ones(25)/25,'same'); m=[int(np.argmax(e[:int(P)]))]
    while m[-1]+1.3*P<len(x)-2*P: c=m[-1]+P; a=int(c-.12*P); m.append(a+int(np.argmax(e[a:int(c+.12*P)])))
    return np.array(m)
class Garganta:
    def __init__(g,x,alvo,ini,fim): g.x=x; g.P=SR/alvo; g.m=marcas(x,g.P); g.ini=ini; g.fim=fim
    def nota(g,freq,L,corpo):
        o=np.zeros(L+4000); t=0.; W=int(2*g.P/corpo); h=np.hanning(W); k=np.arange(W)-W//2; vai=g.fim-g.ini; ax=np.arange(len(g.x))
        while t<L:
            i=int(t); p=g.ini+(i if i<vai else vai*.35+abs((i-vai)%(1.3*vai)-.65*vai)); c=g.m[np.argmin(abs(g.m-p))]; q=c+k*corpo; z=q.astype(int).clip(0,len(g.x)-2); fr=q-z
            o[max(0,i-W//2):i-W//2+W]+=((g.x[z]*(1-fr)+g.x[z+1]*fr)*h)[max(0,W//2-i):][:len(o)-max(0,i-W//2)]; t+=SR/freq[min(i,L-1)]
        return o[:L]
def miolo(notes,sem):
    R=np.random.default_rng(sem); VG={}
    for v in 'aeo':
        y=ler(f'amostras/m5_long_forte_{v}.wav')[:int(4*SR)]; y=plano(y,100,170,130.,.8); e=np.convolve(y**2,np.ones(2000)/2000,'same'); a=int(np.argmax(e>.35*e.max())); VG[v]=Garganta(y/np.sqrt(e.max()),130.,a+int(.10*SR),a+int(.62*SR))
    gr=ler('amostras/rosnado_bravo_qubodup.mp3'); gr=gr/np.sqrt((gr**2).mean()); o=np.zeros(N); pm=None
    for j,(s,m,d) in enumerate(sorted(notes)):
        L=int(d*ST*(.80 if d>1 else .86)*SR); t=np.arange(L)/SR; F=440*2**((m-69)/12); r=1-.16*np.exp(-t*75)
        if d>=3: r=r*(1+.013*np.sin(2*np.pi*5.7*t)*np.clip((t-.12)*8,0,1))
        fr=F*r; v='a' if (pm is None or d>=3) else ('e' if m>pm else 'o'); y=VG[v].nota(fr,L,.84); y=y/np.sqrt((y**2).mean()); y2=VG['o'].nota(fr/2,L,.70); y=y+.45*y2/np.sqrt((y2**2).mean()); cons='b' if j%3 else 'd'
        abre=np.clip(t/.030,0,1)**1.5; y=lp(y,650)*(1-abre)*1.3+y*abre; z=R.standard_normal(L)*np.exp(-t*(170 if cons=='d' else 240)); y=y+(hp(z,2500)*.9 if cons=='d' else lp(z,900)*1.6)
        e=.62+.75*np.exp(-t*16); e[:70]*=np.linspace(0,1,70); q=min(L//3,int(.022*SR)); e[-q:]*=np.linspace(1,0,q); i=int(s*ST*SR); o[i:i+L]+=y*e
        o[i:i+L]+=.22*np.resize(gr[2000:],L)*np.exp(-t*14)*np.minimum(1,t/.003); pm=m
    return o
def torto(x,m):                                                 # quantos semitons a nota saiu do lugar
    x=x-x.mean(); L=len(x); f=440*2**((m-69)/12); h=np.hanning(L); a=np.fft.irfft(abs(np.fft.rfft(x*h,8*L))**2); w=np.fft.irfft(abs(np.fft.rfft(h,8*L))**2); lo=int(SR/f/1.15); hi=min(int(SR/f*1.15)+2,L-2)
    if hi-lo<4: return 0.
    q=a[lo:hi]/w[lo:hi]; j=int(q.argmax())
    if j in(0,len(q)-1): return 0.
    return 12*np.log2(SR/(lo+j+.5*(q[j-1]-q[j+1])/(q[j-1]-2*q[j]+q[j+1]))/f)
def silaba(y,j,tipo,R):                                         # consoante na frente da vogal, igual o Miolo faz
    if not tipo: return y
    L=len(y); t=np.arange(L)/SR; mole=tipo=='ril'; ab=np.clip(t/(.042 if mole else .028),0,1)**1.5; y=lp(y,950 if mole else 700)*(1-ab)*(1. if mole else 1.25)+y*ab
    if mole: return y+(hp(R.standard_normal(L)*np.exp(-t*260),3000)*.35 if j%3==2 else 0)
    z=R.standard_normal(L)*np.exp(-t*(170 if j%3==0 else 240)); return y+(hp(z,2500)*.7 if j%3==0 else lp(z,900)*1.2)
# ---------- vozes por notas gravadas
class Banco:
    def __init__(g,nome,formante):                               # formante: quantos semitons a gravacao sobe (garganta menor) ou desce (maior)
        g.f=formante; g.uso=[]; g.info=[]; g.nome=nome; g.v=None; g.lm=nome=='critter'
        if nome=='critter': g.x=np.load('voz_critter/x.npy').astype(float); S=[dict(a=i*220,b=j*220+700,m=m,sd=sd,q=q,e=e) for i,j,m,sd,q,e in json.load(open('voz_critter/seg.json'))]; S=[s for s in S if s['q']>.88 and s['sd']<.45 and s['e']>.02]
        else: g.x,S=pickle.load(open(f'bancos/{nome}.pkl','rb')); g.x=g.x.astype(float); S=[s for s in S if s['q']>.8 and s['sd']<.5]
        E=np.sqrt(np.convolve(g.x**2,np.ones(441)/441,'same'))
        for s in S: s['antes']=E[max(0,s['a']-1500):max(1,s['a']-500)].mean()/(s['e']+1e-9)
        g.S=S
    def nota(g,m,L,liga=False):
        def custo(k):
            s=g.S[k]; rz=2**((m-s['m'])/12); n=s['b']-s['a']; return abs(m-s['m']-g.f)*.55+max(0,abs(m-s['m'])-5)*2+max(0,L*rz-n)/(L*rz)*2.6+(0 if liga else max(0,s['antes']-.35)*1.6)+(1-s['q'])*4+(1.2 if k in g.uso[-5:] else 0)+(0 if g.lm else (.7*(s['v'] in 'ie') if 'urso' in g.nome else .8*(s['v']==g.v)))
        k=min(range(len(g.S)),key=custo); g.uso.append(k); s=g.S[k]; y=g.x[max(0,s['a']-260):s['b']]; rz=2**((m-s['m'])/12); f=1.
        if g.lm: y=np.interp(np.arange(0,len(y)-1,rz),np.arange(len(y)),y)
        else:                                                    # afina pelo pedaco usado de verdade, e entra escorregando de leve
            g.v=s['v']; o=y
            for _ in range(2): y=np.interp(np.arange(0,len(o)-1,rz),np.arange(len(o)),o); n=min(L,len(y)); rz*=2**(-np.clip(torto(y[int(.16*n):int(.78*n)],m),-1.5,1.5)/12)
            q=np.arange(int(len(o)/rz)+800); esc=dict(ril=1.6,chaz=.8).get(g.nome.split('_')[0],.5); p=np.cumsum(rz*2**(-esc*np.exp(-q/SR/.018)/12)); y=np.interp(p[p<len(o)-1],np.arange(len(o)),o)
        if len(y)<L: f=len(y)/L; c=time_stretch(y[None].astype('float32'),SR,stretch_factor=f)[0]; y=np.zeros(L); y[:min(L,len(c))]=c[:L]
        g.info.append((m-s['m'],1/f)); y=y[:L]; return y/(np.sqrt((y**2).mean())+1e-9)
    def cantar(g,notes,porta=.86,sai=.028,entra=60,liga=False,sil=None):
        o=np.zeros(N); R=np.random.default_rng(11)
        for j,(s,m,d) in enumerate(sorted(notes)):
            L=int(d*ST*(porta if d<3 else porta-.02*(not liga))*SR); y=silaba(g.nota(m,L,liga),j,sil,R); e=np.ones(L); e[:entra]=np.linspace(0,1,entra); q=min(L//3,int(sai*SR)); e[-q:]=np.cos(np.linspace(0,np.pi/2,q)); i=int(s*ST*SR); o[i:i+L]+=y*e
        return o
def ar():                                                        # o Urso puxando o ar (gravacoes de gente respirando)
    o=np.zeros(N); arq=[('a',.35,1.9),('e',.45,1.7),('o',.35,1.45),('u',.40,1.35),('i',.45,1.7)]
    for j,(b,p) in enumerate(PUXA):
        v,a,z=arq[j%5]; y=ler(f'bancos/male2__long_tones__inhaled__m2_long_inhaled_{v}.wav')[int(a*SR):int(z*SR)]; y=np.interp(np.arange(0,len(y)-1,2.6 if b<76 else 2.1),np.arange(len(y)),y); y=lp(y,7000)/np.sqrt((y**2).mean()); L=len(y); e=np.minimum(1,np.arange(L)/(.05*SR))*np.minimum(1,np.arange(L,0,-1)/(.06*SR)); i=int((B(b)+p)*ST*SR); o[i:i+L]+=y*e*(.32+.02*j)
    return o
import importlib.util,os
_s=importlib.util.spec_from_file_location('v10p','partitura_v10.py'); V10=importlib.util.module_from_spec(_s); _s.loader.exec_module(V10); import partitura as V11
NOVAS=['lm_limpa','miolo','miolo_A','miolo_S']
def lista(P,t): return sorted(P.LM if t=='lm_limpa' else [x for x,q in dict(miolo=P.MI,miolo_A=P.FA,miolo_S=P.FS)[t] if q=='miolo'])
def mudou(t):
    a,b=lista(V10,t),lista(V11,t); assert all(int(s//16)==int((s+d-.01)//16) for s,m,d in a+b),'nota atravessa compasso'
    return [k for k in range(BARS) if [x for x in a if x[0]//16==k]!=[x for x in b if x[0]//16==k]]
so=lambda l,q:[x for x,v in l if v==q]
def faz(t):
    nome=t
    if t=='miolo': r=miolo(so(MI,'miolo'),5)
    elif t=='miolo_A': r=miolo(so(FA,'miolo'),6)
    elif t=='miolo_S': r=miolo(so(FS,'miolo'),6)
    else:
        qual,parte=t.split('_'); g=Banco(*dict(lm=('critter',0),chaz=('chaz_m4',2.5),ril=('ril_f8',1.5),urso=('urso_m2',-2.5))[qual]); L={'lm_limpa':LM,'chaz_limpa':CZ,'ril_limpa':RI,'urso_limpa':UR,'urso_S':URS,'urso_A':so(FA,'urso'),'urso_F':FANT}.get(t) or so(MI,qual)
        r=g.cantar(L,.97,.07,300,True) if qual=='urso' and parte not in 'AF' else g.cantar(L,sil=dict(chaz='chaz',ril='ril',urso='urso').get(qual))
        i=np.array(g.info); nome+=f": {len(i)} notas, ajuste {np.median(i[:,0]):+.1f} (de {i[:,0].min():+.1f} a {i[:,0].max():+.1f}), esticadas>1.5x: {(i[:,1]>1.5).sum()}, max {i[:,1].max():.2f}x"
        if t=='urso_limpa': np.save('_v_ar.npy',ar().astype('float32'))
    if t in NOVAS and os.path.exists(f'antigas/_v_{t}.npy'):                                               # so os compassos mudados entram; o resto continua sendo a gravacao aprovada
        o=np.load(f'antigas/_v_{t}.npy'); bs=mudou(t); nome+=f' | compassos trocados: {bs}'
        for b in bs: q=slice(int(B(b)*ST*SR),int(B(b+1)*ST*SR)); o[q]=r[q]
        r=o
    np.save(f'_v_{t}.npy',r.astype('float32')); return nome
TAR=['miolo','miolo_A','miolo_S','lm_limpa','lm_roubada','chaz_limpa','chaz_roubada','ril_limpa','ril_roubada','urso_limpa','urso_S','urso_A','urso_F']
if __name__=='__main__':
    with Pool(4) as p:
        for x in p.imap_unordered(faz,sys.argv[1:] or TAR,chunksize=1): print(x)
