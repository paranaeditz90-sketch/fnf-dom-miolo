# o que mudou no audio com a recarga da abertura? so pode mudar no Inst/mix entre o compasso 3 passo 6 e o rabo da reverberacao
import soundfile as sf,numpy as np,sys,os
from partitura import *
from scipy.signal import butter,sosfiltfilt
A=sys.argv[1];q=[]
for f in sorted(os.listdir('saida')):
    if not f.endswith('.wav') or f=='vozes.wav':continue
    a=sf.read(f'{A}/{f}',dtype='int16')[0].astype(int);b=sf.read(f'saida/{f}',dtype='int16')[0].astype(int);d=np.abs(a-b).max(1);i=np.nonzero(d>1)[0];fora=[]
    if len(i):fora=(i[0]/SR/ST/16,i[-1]/SR/ST/16)
    print(f'{f:32s} difere (>1/32768) em {len(i):7d} amostras',('do compasso %.2f ao %.2f'%fora) if len(i) else '','| maior diferenca fora do compasso 3-6: %d'%max(d[:int(B(3)*ST*SR)].max(),d[int(B(6)*ST*SR):].max()))
a=sf.read(A+'/atirou_Inst.wav')[0];b=sf.read('saida/atirou_Inst.wav')[0];y=b-a;f=lambda x:sosfiltfilt(butter(2,[800,8000],'band',fs=SR,output='sos'),x.mean(1));s0=int(B(3)*ST*SR);s1=int(B(4.5)*ST*SR);ba,ef=f(a[s0:s1]),f(y[s0:s1])
for n,s in(('ferrolho tras',8),('ferrolho frente',12),('cartucho',14)):
    c=int(s*ST*SR);r=slice(c-int(.02*SR),c+int(.05*SR));k=slice(c-int(.06*SR),c+int(.09*SR));p=(np.argmax(np.abs(ef[k]))-int(.06*SR))/SR*1000;print(f'{n:16s} sobre a base {20*np.log10(np.sqrt((ef[r]**2).mean())/np.sqrt((ba[r]**2).mean())):+.1f} dB | pico a {p:+.0f} ms do tempo')
print('pico do mix',np.abs(sf.read('saida/miolo_atirou.wav')[0]).max())
