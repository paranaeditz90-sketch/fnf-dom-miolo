import numpy as np,soundfile as sf,subprocess,os
from concurrent.futures import ThreadPoolExecutor
from partitura import *
os.makedirs('entrega',exist_ok=True); ix=lambda s:int(s*ST*SR)
c='Voz do LM: critter, de Critterpedia (Bumfuzzle 2026), nao e nossa. Demais creditos: ver CREDITS.md'
def tr(p,a,z,g=1.): x=sf.read(f'saida/{p}.wav',start=ix(B(a)),stop=ix(B(z)),dtype='float32')[0]*g; k=600; x[:k]*=np.linspace(0,1,k)[:,None]; x[-3000:]*=np.linspace(1,0,3000)[:,None]; return [x,np.zeros((int(.7*SR),2),'float32')]
P=tr('atirou_Voices-chaz',44,46)+tr('atirou_Voices-miolo',46,48)+tr('atirou_Voices-rilley',48,50)+tr('atirou_Voices-miolo',50,52)+tr('atirou_Voices-urso',61.6,66,1.7)+tr('atirou_Voices-miolo',80,84)
sf.write('saida/vozes.wav',np.concatenate(P),SR); t=0
for n,p in zip(('Chaz','Miolo com a voz do Chaz','Rilley','Miolo com a voz da Rilley','Urso','Miolo com a voz do Urso'),P[::2]): print('%4.1f s  %s'%(t/SR,n)); t+=len(p)+int(.7*SR)
def cod(a): e,s,q=a; subprocess.run(['ffmpeg','-y','-loglevel','error','-i',e,*q,'-metadata','comment='+c,s],check=True)
J=[('saida/miolo_atirou.wav','entrega/1_musica_se_ATIRAR.mp3',['-b:a','256k']),('saida/miolo_segurou.wav','entrega/2_musica_se_SEGURAR.mp3',['-b:a','256k']),('saida/vozes.wav','entrega/3_vozes_sozinhas.mp3',['-b:a','192k'])]
for f in('atirou','segurou'):
    os.makedirs(f'entrega/mod/{f}',exist_ok=True); J+=[(f'saida/{f}_{k}.wav',f'entrega/mod/{f}/{k}.ogg',['-c:a','libvorbis','-q:a','6']) for k in('Inst','Voices-miolo','Voices-lm','Voices-chaz','Voices-rilley','Voices-urso','Efeito-escolha')]
with ThreadPoolExecutor(4) as e: list(e.map(cod,J))
for f in('1_musica_se_ATIRAR','2_musica_se_SEGURAR'):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'entrega/{f}.mp3','-f','f32le','-ac','2','-'],capture_output=True).stdout; x=np.frombuffer(r,'float32'); print(f,'%.1f s'%(len(x)/2/44100),'pico %.3f'%abs(x).max(),'amostras acima de 1:',int((abs(x)>1).sum()))
