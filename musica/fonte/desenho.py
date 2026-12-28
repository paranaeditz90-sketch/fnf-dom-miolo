import numpy as np,soundfile as sf
from PIL import Image,ImageDraw
from scipy.signal import stft
from partitura import *
im=Image.new('RGB',(1500,1500)); d=ImageDraw.Draw(im)
for n,(p,t0,t1,t) in enumerate([('miolo_atirou',0,153,'inteira, atirou'),('miolo_segurou',0,153,'inteira, segurou'),('atirou_Voices-chaz',62,65.2,'Chaz limpo'),('atirou_Voices-rilley',67.6,71,'Rilley limpa'),('atirou_Voices-urso',87.5,94,'Urso limpo'),('atirou_Voices-miolo',112.8,119,'Urso roubado')]):
    x,_=sf.read(f'saida/{p}.wav',start=int(t0*SR),stop=min(int(t1*SR),N)); g=t1-t0>100; f,tt,S=stft(x.mean(1),SR,nperseg=4096 if g else 2048,noverlap=2048 if g else 1800); S=20*np.log10(abs(S[f<8000])+1e-6); a=np.clip((S+95)/75,0,1)[::-1]
    c=np.stack([np.clip(a*2,0,1),np.clip(a*2-.8,0,1),np.clip(.4-abs(a-.35),0,.4)+np.clip(a*3-2.2,0,1)],2); im.paste(Image.fromarray((c*255).astype('uint8')).resize((1500,235)),(0,n*250+15)); d.text((5,n*250+2),t,fill='white')
    if g: [d.line([(v*16*ST/t1*1500,n*250+15),(v*16*ST/t1*1500,n*250+249)],fill='cyan') for v in SEC.values()]
im.save('desenho.png')
