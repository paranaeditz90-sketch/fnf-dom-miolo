import subprocess,soundfile as sf
from concurrent.futures import ThreadPoolExecutor
from partitura import *
F=dict(MS='/usr/share/sounds/sf3/MuseScore_General.sf3',FL='/usr/share/sounds/sf2/FluidR3_GM.sf2')
def rend(k):
    p,g=PROG[k]; midi(f'/tmp/_v10_{k}.mid',[(k,T[k],g,9 if k=='bat' else 0)]); subprocess.run(['fluidsynth','-niq','-R','0','-C','0','-g','0.5','-r',str(SR),'-O','float','-F',f'/tmp/_v10_{k}.wav',F[p],f'/tmp/_v10_{k}.mid'],check=True,capture_output=True)
    x=sf.read(f'/tmp/_v10_{k}.wav',dtype='float32')[0]; o=np.zeros((N,2),'float32'); o[:min(N,len(x))]=x[:N]; np.save(f'_i_{k}.npy',o); return k,len(T[k])
with ThreadPoolExecutor(4) as e: print(dict(e.map(rend,T)))
