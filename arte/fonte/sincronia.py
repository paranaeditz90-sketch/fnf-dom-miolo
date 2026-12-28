# mede a sincronia NO MP4 pronto: quadro do evento x audio x tempo da partitura
import subprocess,numpy as np,json,sys
V=sys.argv[1];T=sys.argv[2];B=16*60/170/4;SM=B/16;SEG=[(0,10),(28,36),(43,50),(56,60.35),(62,64),(78,82)];cum=[0]
for a,z in SEG:cum.append(cum[-1]+(z-a)*B)
def saida(t):
    for i,(a,z) in enumerate(SEG):
        if a*B-1e-6<=t<z*B:return cum[i]+t-a*B
W,H=160,90;r=subprocess.run(['ffmpeg','-v','error','-i',V,'-vf',f'scale={W}:{H}','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout;F=np.frombuffer(r,np.uint8).reshape(-1,H,W).astype(float);m=F.mean((1,2))
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'<f4')
print('quadros',len(F),'audio s',round(len(a)/48000,3))
def q1(t):return int(np.floor(saida(t)*24+.5-1e-9))                       # 1o quadro cujo meio (n+.5)/24 ja passou do evento
for n,t in(('batida cai 4.0',4*B),('clarao refrao 28.0',28*B),('silhuetas 44.0',44*B),('inverte 56.0',56*B),('inverte 56.1t',56*B+4*SM),('inverte 56.2t',56*B+8*SM),('apaga 59.9',59*B+9*SM),('tiro 79.0',79*B),('clarao final 80.0',80*B)):
    k=q1(t);j=range(max(1,k-4),min(len(F),k+6));d=[abs(m[i]-m[i-1]) for i in j];o=list(j)[int(np.argmax(d))] if k else 0;print(f'{n}: partitura {t:.3f}s -> mp4 {saida(t):.3f}s | maior salto de luz no quadro {o} = {o/24:.3f}s | atraso {1000*(o/24-saida(t)):+.0f} ms')
def onset(t,fc=2000):
    s=saida(t);x=a[int((s-.12)*48000):int((s+.12)*48000)];x=np.abs(np.diff(x));e=np.convolve(x,np.ones(96)/96,'same');g=e[96:]/(e[:-96]+1e-5+e.max()*.02);return s-.12+(np.argmax(g)+96)/48000
for n,s in(('abertura ferrolho atras',3*16+8),('abertura ferrolho frente',3*16+12),('tiro',79*16),('ferrolho atras p8',79*16+8),('ferrolho frente p12',79*16+12)):
    t=s*SM;o=onset(t);print(f'som {n}: partitura {t:.3f} -> mp4 {saida(t):.3f}; ataque no audio {o:.3f} ({1000*(o-saida(t)):+.0f} ms); quadro do desenho {q1(t)} ({q1(t)/24:.3f}s)')
N=json.load(open(T+'/notas.json'));e=[]
for c in N:
    for n in N[c]:
        s=saida(n['t'])
        if s is not None:e.append(q1(n['t'])/24-s)
e=np.array(e)*1000;print('notas na previa:',len(e),'erro do 1o quadro do canto: %.0f..%.0f ms (medio abs %.0f)'%(e.min(),e.max(),abs(e).mean()))
# fotossensibilidade: trocas de luz de tela cheia (>25%% do branco) por segundo
L=m/255;tr=[i for i in range(1,len(L)) if abs(L[i]-L[i-1])>.25];mx=max(sum(1 for i in tr if s<=i<s+24) for s in range(len(L)));print('trocas de luz de tela cheia: total',len(tr),'; maximo em 1 s:',mx,'(= %.1f clarões/s; limite usual 3)'%(mx/2),'quadros',tr)
