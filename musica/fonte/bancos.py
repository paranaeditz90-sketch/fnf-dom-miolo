"""Corta escalas e arpejos gravados (VocalSet, CC BY 4.0) em notas soltas, com a altura de cada uma. Uma nota gravada pra cada nota pedida: nada de esticar uma vogal so."""
import numpy as np,glob,pickle,sys
from multiprocessing import Pool
from pedalboard.io import AudioFile
SR=44100; h=220; w=1024; W=1600; hn=np.hanning(W); ww=np.fft.irfft(abs(np.fft.rfft(hn,4096))**2)
def ler(p):
    with AudioFile(p).resampled_to(SR) as a: return a.read(int(a.frames)).mean(0)
def cortar(p):
    try: x=ler(p)
    except Exception: return np.zeros(10),[]
    fem='female' in p; A,B=SR//(1100 if fem else 620),SR//(130 if fem else 75)
    fr=np.lib.stride_tricks.sliding_window_view(x,w)[::h]; e=np.sqrt((fr**2).mean(1)); th=.10*np.percentile(e,95)
    ii=[i for i in range(len(e)) if e[i]>th and i*h+W<len(x)]; F=np.zeros(len(e)); Q=np.zeros(len(e))
    if not ii: return x,[]
    s=np.stack([x[i*h:i*h+W] for i in ii]); s=(s-s.mean(1,keepdims=True))*hn; a=np.fft.irfft(abs(np.fft.rfft(s,4096))**2,axis=1); r=a[:,A:B]/a[:,:1]*(ww[0]/ww[A:B]); k=(r>.92*r.max(1,keepdims=True)).argmax(1)
    for n in range(len(ii)):
        j=k[n]
        while j+1<r.shape[1] and r[n,j+1]>r[n,j]: j+=1
        F[ii[n]]=SR/(j+A); Q[ii[n]]=r[n,j]
    M=np.where(F>0,69+12*np.log2(np.maximum(F,1)/440),0); o=[]; i=0
    while i<len(e):
        if e[i]<=th or Q[i]<.6: i+=1; continue
        j=i
        while j+1<len(e) and e[j+1]>th and Q[j+1]>.5 and abs(M[j+1]-np.median(M[i:j+1]))<.8: j+=1
        if (j-i)*h/SR>.09: o.append(dict(a=i*h,b=j*h+w//2,m=float(np.median(M[i:j+1])),sd=float(np.std(M[i:j+1])),q=float(Q[i:j+1].mean()),e=float(e[i:j+1].mean()),v=p[-5]))
        i=j+1
    return x,o
def banco(nome,padroes):
    ps=sorted(sum([glob.glob('bancos/'+p) for p in padroes],[])); X=[];S=[];pos=0
    with Pool(4) as P:
        for x,o in P.imap(cortar,ps):
            for s in o: s['a']+=pos; s['b']+=pos; S.append(s)
            X.append(x.astype('float32')); pos+=len(x)
    if not X: return
    pickle.dump((np.concatenate(X),S),open(f'bancos/{nome}.pkl','wb')); m=np.array([s['m'] for s in S]); d=np.array([(s['b']-s['a'])/SR for s in S])
    print(f'{nome}: {len(ps)} arquivos, {len(S)} notas, altura {np.percentile(m,[3,25,50,75,97]).round(1)}, duracao s {np.percentile(d,[10,50,90]).round(2)}, longas>.45s: {(d>.45).sum()}, nitidez {np.median([s["q"] for s in S]):.2f}')
if __name__=='__main__':
    banco('chaz_m4',['male4__*__fast_forte__*.wav','male4__*__belt__*.wav']); banco('chaz_m10',['male10__*__fast_forte__*.wav','male10__*__belt__*.wav'])
    banco('ril_f8',['female8__*__fast_forte__*.wav','female8__*__belt__*.wav']); banco('ril_f9',['female9__*__fast_forte__*.wav','female9__*__belt__*.wav'])
    banco('urso_m2',['male2__*__breathy__*.wav']); banco('urso_m4',['male4__*__breathy__*.wav','male3__*__breathy__*.wav'])
