import numpy as np,soundfile as sf,subprocess,re
from concurrent.futures import ThreadPoolExecutor
from scipy.signal import butter,sosfiltfilt
from partitura import *
L=lambda p:sf.read(p,dtype='float32')[0]; ix=lambda s:int(s*ST*SR)
ST_=['Inst','Voices-miolo','Voices-lm','Voices-chaz','Voices-rilley','Voices-urso','Efeito-escolha']
with ThreadPoolExecutor(4) as e: A=dict(zip([(f,k) for f in('atirou','segurou') for k in ST_],e.map(lambda q:L(f'saida/{q[0]}_{q[1]}.wav'),[(f,k) for f in('atirou','segurou') for k in ST_]))); M=dict(zip(('atirou','segurou'),e.map(lambda f:L(f'saida/miolo_{f}.wav'),('atirou','segurou'))))
k0=ix(B(104))
for f in M: d=np.abs(sum(A[f,k] for k in ST_)-M[f]).max(); print(f,'soma das faixas x mix, erro max %.5f'%d,'pico %.2f dBFS'%(20*np.log10(np.abs(M[f]).max())),'amostras no teto',int((np.abs(M[f])>.999).sum()))
k1=ix(B(79))-1500
for k in ST_: print(k,'identico ate o tiro:',np.array_equal(A['atirou',k][:k1],A['segurou',k][:k1]))
# afinacao e nivel, nota por nota
def cents(x,m):
    x=x-x.mean(); f=440*2**((m-69)/12); n=8*len(x); a=np.fft.irfft(abs(np.fft.rfft(x*np.hanning(len(x)),n))**2); w=np.fft.irfft(abs(np.fft.rfft(np.hanning(len(x)),n))**2); lo,hi=int(SR/f/1.19),int(SR/f*1.19)+2; hi=min(hi,len(x)-2); r=a[lo:hi]/w[lo:hi]; j=r.argmax(); 
    if 0<j<len(r)-1: p=.5*(r[j-1]-r[j+1])/(r[j-1]-2*r[j]+r[j+1]); j=j+p
    return 1200*np.log2(SR/(lo+j)/f)
bd=lambda x:sosfiltfilt(butter(2,[250,4500],'band',fs=SR,output='sos'),x.mean(1)).astype('float32')
def nota(nome,f,k,l):
    v=A[f,k]; vb=bd(v); r=bd(M[f]-v); c=[];g=[];fraco=[]
    for s,m,d in sorted(l):
        a,b=ix(s+.18*d),ix(s+.75*d); c.append(cents(v[a:b].mean(1),m)); q=20*np.log10(np.sqrt((vb[a:b]**2).mean()+1e-12)/np.sqrt((r[a:b]**2).mean()+1e-12)); g.append(q)
        if q<0: fraco.append((int(s//16),int(s%16),round(float(q),1)))
    c=np.array(c); fora=[(int(s//16),int(s%16),m,round(float(x))) for (s,m,d),x in zip(sorted(l),c) if abs(x)>50]
    return f'{nome:14s} {len(l):3d} notas | erro mediano {np.median(abs(c)):.0f} cents, fora>50: {len(fora)} {fora[:8]} | voz sobre o resto: mediana {np.median(g):+.1f} dB, pior {min(g):+.1f}, abaixo de 0: {len(fraco)} {fraco[:10]}'
T_=[('lm','atirou','Voices-lm',LM),('chaz','atirou','Voices-chaz',CZ),('rilley','atirou','Voices-rilley',RI),('urso solo','atirou','Voices-urso',UR),('urso vivo','segurou','Voices-urso',URS),('miolo','segurou','Voices-miolo',[x for x,q in MI+FS if q=='miolo']),
 ('roub. lm','atirou','Voices-miolo',[x for x,q in MI if q=='lm']),('roub. chaz','atirou','Voices-miolo',[x for x,q in MI if q=='chaz']),('roub. rilley','atirou','Voices-miolo',[x for x,q in MI if q=='ril']),('roub. urso','atirou','Voices-miolo',[x for x,q in FA if q=='urso'])]
with ThreadPoolExecutor(4) as e:
    for x in e.map(lambda t:nota(*t),T_): print(x)
print('volume por secao (dB RMS):')
for f in M: print(' ',f,{k:round(float(20*np.log10(np.sqrt((M[f][ix(B(v)):ix(B(z))]**2).mean()))),1) for (k,v),z in zip(SEC.items(),list(SEC.values())[1:]+[108])})
for f in M: r=subprocess.run(['ffmpeg','-hide_banner','-i',f'saida/miolo_{f}.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; print(f,re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1],'LUFS, pico real',re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
