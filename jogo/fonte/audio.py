"""Junta as faixas da musica no jeito que o V-Slice toca.  uso: python3 audio.py PASTA_songs/ID
Inst = final 'atirou'.  Voices-lm = quem o jogador canta (LM, Chaz, Rilley e o solo do Urso).  Voices-dom-miolo = Miolo do final 'atirou'.
Voices-segurou = TUDO que muda no outro final (Inst + Miolo + Urso + efeito), mudo ate o compasso 79; o script troca uma pela outra."""
import sys,os,subprocess,numpy as np,soundfile as sf
V=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../v11/saida/');SR=44100;ST=60/170/4;ix=lambda b:int(round(b*16*ST*SR))
L=lambda f,k:sf.read(V+f'{f}_{k}.wav',dtype='float32')[0]
def rampa(x,i,ms=4,sobe=True):                                    # liga/desliga sem estalo
    n=int(ms*SR/1000);g=np.zeros(len(x),'float32') if sobe else np.ones(len(x),'float32')
    if sobe:g[i:]=1;g[i:i+n]=np.linspace(0,1,n)
    else:g[i:]=0;g[i-n:i]=np.linspace(1,0,n)
    return x*g[:,None]
def main(o):
    os.makedirs(o,exist_ok=True);T=ix(79);T2=T-int(.12*SR)                       # a terceira voz abre 120 ms antes: ate o compasso 79 os dois Inst sao iguais, entao a troca (feita uns 60 ms antes) nao aparece
    F={'Inst':L('atirou','Inst')+L('atirou','Efeito-escolha'),
       'Voices-lm':L('atirou','Voices-lm')+L('atirou','Voices-chaz')+L('atirou','Voices-rilley')+rampa(L('atirou','Voices-urso'),T,sobe=False),
       'Voices-dom-miolo':L('atirou','Voices-miolo')+rampa(L('atirou','Voices-urso'),T),
       'Voices-segurou':rampa(L('segurou','Inst')+L('segurou','Efeito-escolha')+L('segurou','Voices-miolo')+L('segurou','Voices-urso'),T2)}
    pk=max(float(np.abs(x).max()) for x in F.values());g=min(1,.97/pk);print('pico',{k:round(float(np.abs(x).max()),2) for k,x in F.items()},'ganho',round(g,3))
    c='Voz do LM: critter, de Critterpedia (Bumfuzzle 2026), nao e nossa. Demais creditos: ver CREDITS.md'
    for k,x in F.items():
        sf.write(f'/tmp/_{k}.wav',x*g,SR)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'/tmp/_{k}.wav','-c:a','libvorbis','-q:a','5','-metadata','comment='+c,f'{o}/{k}.ogg'],check=True);os.remove(f'/tmp/_{k}.wav')
        print(k,os.path.getsize(f'{o}/{k}.ogg')//1024,'KB')
if __name__=='__main__':main(sys.argv[1])
