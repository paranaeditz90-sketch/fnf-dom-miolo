# junta quadros + audio v11 (cortes exatos nos compassos; 6 ms de rampa em cada emenda)
import os,sys,subprocess,numpy as np,wave,struct
T,SAI=sys.argv[1:3];B=16*60/170/4;SEG=[(0,10),(28,36),(43,50),(56,60.35),(62,64),(78,82)];AQ=os.path.dirname(os.path.abspath(__file__));SRC=next(p for p in(AQ+'/../../v11/saida/miolo_atirou.wav',AQ+'/../../musica/ouvir/1_musica_se_ATIRAR.mp3') if os.path.exists(p))
r=subprocess.run(['ffmpeg','-v','error','-i',SRC,'-f','f32le','-ac','2','-ar','44100','-'],capture_output=True,check=True).stdout;x=np.frombuffer(r,'<f4').reshape(-1,2);o=[]
for a,z in SEG:
    p=x[round(a*B*44100):round(z*B*44100)].copy();k=264;p[:k]*=np.linspace(0,1,k)[:,None];p[-k:]*=np.linspace(1,0,k)[:,None];o.append(p)
o=np.concatenate(o);k=int(.35*44100);o[-k:]*=np.linspace(1,0,k)[:,None];(o.astype('<f4')).tofile(T+'/a.f32')
subprocess.run(['ffmpeg','-y','-v','error','-framerate','24','-i',T+'/pv/%04d.jpg','-f','f32le','-ac','2','-ar','44100','-i',T+'/a.f32','-c:v','libx264','-preset','medium','-crf','23','-threads','3','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',f'{len(os.listdir(T+"/pv"))/24:.4f}',SAI],check=True)
