"""Mixagem. Regra do LM (dono do mod): glitch de VOZ so em quem ta infectado. O Inst e o mesmo nos dois finais ate o compasso 104."""
import numpy as np,soundfile as sf,json,os
from concurrent.futures import ThreadPoolExecutor
from scipy.signal import butter,sosfiltfilt
from scipy.ndimage import maximum_filter1d,uniform_filter1d
from pedalboard import *
from pedalboard.io import AudioFile
from partitura import *
f32=lambda x:np.asarray(x,'float32')
def fx(x,*p): x=f32(x); x=x if x.ndim==2 else np.stack([x,x],1); return Pedalboard(list(p))(x.T.copy(),SR).T
def rms(x,v):
    a=np.abs(x).max(1)>1e-3; return x if not a.any() else x*np.float32(v/np.sqrt((x[a]**2).mean()))
def ler(p):
    with AudioFile(p).resampled_to(SR) as a: return a.read(int(a.frames)).mean(0)
I=lambda k:np.load(f'_i_{k}.npy'); V=lambda k:np.load(f'_v_{k}.npy')
ix=lambda s:int(s*ST*SR); sg=lambda s,d:slice(ix(s),ix(s)+int(d*ST*SR))
def curva(p): x,y=zip(*p); return f32(10**(np.interp(np.arange(N)/SR/ST/16,x,y)/20))[:,None]
banda=lambda x,a,b:f32(sosfiltfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x,axis=0)); suave=lambda x,n=2600:np.clip(uniform_filter1d(np.abs(x).max(1),n)/.10,0,1)[:,None]
# ---------- BASE
pan=lambda x,p:f32(x.mean(1,keepdims=True)*np.array([[np.cos((p+1)*np.pi/4),np.sin((p+1)*np.pi/4)]])*1.41)
amp=lambda x,p,hz:pan(fx(x,HighpassFilter(95),Distortion(17),PeakFilter(450,-4,1),PeakFilter(hz,5,.8),LowpassFilter(5600),LowpassFilter(7000),Compressor(-16,3,5,90)),p)
def bateria():
    b=rms(I('bat'),.13); b=fx(b,PeakFilter(62,5,1),PeakFilter(330,-4,1),HighShelfFilter(6000,4),Compressor(-14,4,8,90)); b=b+.5*fx(b,Distortion(16),Compressor(-26,8,1,60),HighpassFilter(90)); b=rms(f32(np.tanh(b*2.2)),.17); return b+.10*fx(b,HighpassFilter(300),Reverb(room_size=.35,wet_level=1,dry_level=0))
def baixo():
    sub=np.zeros(N,'float32')
    for s,m,d,v in T['baixo']: i=ix(s);L=int(d*ST*SR);t=np.arange(L)/SR; sub[i:i+L]+=np.sin(2*np.pi*440*2**((m-69)/12)*t)*np.minimum(1,np.minimum(t/.004,(L/SR-t)/.012))
    return rms(fx(I('baixo'),HighpassFilter(45),Distortion(13),LowpassFilter(3800),Compressor(-18,5,4,70)),.10)+np.stack([sub]*2,1)*.13
def molhado(k,*p,alvo,sala,mol): x=rms(fx(I(k),*p),alvo); return x+mol*fx(x,Reverb(room_size=sala,wet_level=1,dry_level=0))
ex=ThreadPoolExecutor(4)
J=dict(bt=ex.submit(bateria),ba=ex.submit(baixo),gt=ex.submit(lambda:rms(amp(I('gtE'),-.85,1700)+amp(I('gtD'),.85,2300),.115)),co=ex.submit(molhado,'cordas',HighpassFilter(200),HighShelfFilter(5000,3),alvo=.045,sala=.75,mol=.5),ch=ex.submit(molhado,'coro',HighpassFilter(250),alvo=.055,sala=.85,mol=.6),cx=ex.submit(molhado,'caixinha',alvo=.075,sala=.8,mol=.5),
  vi=ex.submit(molhado,'violao',HighpassFilter(80),PeakFilter(250,-2,1),HighShelfFilter(5000,2),Compressor(-20,2.5,10,120),alvo=.085,sala=.7,mol=.28),
  tS=ex.submit(lambda:molhado('cordasS',HighpassFilter(200),alvo=.045,sala=.8,mol=.6)+molhado('coroS',HighpassFilter(250),alvo=.06,sala=.85,mol=.6)+molhado('violaoS',HighpassFilter(80),alvo=.075,sala=.75,mol=.35)),
  tA=ex.submit(lambda:molhado('cordasA',HighpassFilter(200),alvo=.045,sala=.8,mol=.6)+molhado('coroA',HighpassFilter(250),alvo=.06,sala=.85,mol=.6)+molhado('caixinhaA',alvo=.06,sala=.8,mol=.6)))
J={k:v.result() for k,v in J.items()}
duck=np.ones(N,'float32')
for s,m,d,v in T['bat']:
    if m==36: i=ix(s); L=int(.11*SR); duck[i:i+L]=np.minimum(duck[i:i+L],np.linspace(.3,1,L))
J['ba']*=duck[:,None]; J['gt']*=(.45+.55*duck)[:,None]
t=np.arange(N)/SR; ps=np.arange(N)+SR*.0022*np.sin(2*np.pi*.9*t)+SR*.0004*np.sin(2*np.pi*6.3*t); J['cx']=f32(np.stack([np.interp(ps,np.arange(N),J['cx'][:,c]) for c in(0,1)],1))       # fita velha
R=np.random.default_rng(9); ri=np.zeros((N,2),'float32')
for b,n_,g,pt in((6,32,.045,2.2),(24,58,.075,2.5),(58,22,.06,2.),(76,32,.035,2.),(79.5,8,.09,1.5),(95,16,.06,3),(103,16,.06,3)): q=sg(B(b),n_); L=q.stop-q.start; u=np.zeros(N,'float32'); u[q]=R.standard_normal(L)*np.linspace(0,1,L)**pt; ri+=fx(u,HighpassFilter(1500))*g
im=np.zeros(N,'float32'); FL_=(8,28,36,46,50,54,56,80,88,96,104)
for b in FL_: i=ix(B(b)); x=np.arange(int(1.1*SR))/SR; im[i:i+len(x)]+=np.sin(2*np.pi*np.cumsum(38+70*np.exp(-x*9))/SR)*np.exp(-x*3.2)*(1 if b not in(8,46,50,54) else .6)
bus=J['bt']+J['gt']+J['ba']+J['co']+J['ch']+J['cx']+J['vi']+ri+np.stack([im]*2,1)*.22; cauda=dict(atirou=J['tA'],segurou=J['tS']); del J
# coracao, na hora da escolha
hb=np.zeros(N,'float32')
for j,s in enumerate(list(range(B(74),B(78),8))+[B(78)+0,B(78)+8]):
    for o,g in((0,1.),(2.6,.7)): i=ix(s+o); x=np.arange(int(.22*SR))/SR; hb[i:i+len(x)]+=np.sin(2*np.pi*np.cumsum(46+46*np.exp(-x*38))/SR)*np.exp(-x*16)*g*(.35+.65*min(1,j/7))
hb=np.stack([hb]*2,1); hb=hb+.35*fx(hb,Distortion(20),HighpassFilter(120),LowpassFilter(900)); bus+=hb*.42                      # o chiado do grave faz ouvir no celular
# ---------- VOZES
sala=lambda x,g=.07,r=.18:x+fx(x,HighpassFilter(400),Reverb(room_size=r,damping=.6,wet_level=1,dry_level=0,width=.6))*g
grudar=lambda x:fx(x,Compressor(-20,5,6,60),Gain(3))
def amassa(v,h,b): return f32(np.round(np.repeat(v[::h],h)[:N]*b)/b)
roub={'lm':amassa(V('lm_roubada'),7,5)*1.35,'chaz':amassa(V('chaz_roubada'),5,6)*1.3,'ril':amassa(V('ril_roubada'),4,6)*1.25}
cad=lambda x,nv=None:(nv or rms)(fx(x/6,HighpassFilter(120),Distortion(9),PeakFilter(300,-3,1),PeakFilter(1300,4,.8),PeakFilter(2900,6,.8),LowpassFilter(9000)),.17)
base_m=V('miolo')+sum(roub.values()); uA=amassa(V('urso_A'),4,8)*1.2
def igualA(x,v): p=x[:ix(B(79))]; a=np.abs(p).max(1)>1e-3; return x*np.float32(v/np.sqrt((p[a]**2).mean()))      # nivela pela parte comum aos dois finais
def miolo(e): x=base_m+V('miolo_A' if e=='atirou' else 'miolo_S')+(uA if e=='atirou' else 0); x=igualA(grudar(cad(x,igualA)),.17); return sala(x+rms(grudar(cad(amassa(V('urso_F'),4,8))),.17)*.72 if e=='atirou' else x)
VM=dict(ex.map(lambda e:(e,miolo(e)),('atirou','segurou')))
def igualar(x,l,alvo=None):
    lv=[np.sqrt((x[ix(s):ix(s+d*.7)]**2).mean()) for s,m,d in l]; a=np.median(lv)
    for (s,m,d),v in zip(l,lv): x[ix(s):ix(s+d)]*=np.float32(np.clip((a/(v+1e-9))**.5,.71,1.41))
    return x
def fecho(x,l):                                                    # segura o que espeta, eco so no fim da frase, um pouco de sala
    asp=banda(x,2300,4200); e=np.sqrt(np.maximum(uniform_filter1d((asp**2).mean(1),500),0)); lim=np.percentile(e[e>1e-4],70); y=x-asp*f32(1-np.minimum(1,lim/np.maximum(e,1e-9)))[:,None]*.7; y=rms(y,.17); f_=np.zeros_like(y); st=sorted(b for b,_,_ in l)
    for a,m,d in l:
        if not any(0<=b-(a+d)<2 for b in st): f_[sg(a,d)]=y[sg(a,d)]
    eco=fx(f_,HighpassFilter(500),LowpassFilter(3200),Delay(ST*4,.28,1.)); eco=np.stack([eco[:,0],np.roll(eco[:,1],int(ST*2*SR))],1); return f32(y+eco*.13+fx(y,HighpassFilter(600),Reverb(room_size=.30,damping=.5,wet_level=1,dry_level=0,width=1))*.055)
VL=fecho(igualar(rms(fx(V('lm_limpa')/6,HighpassFilter(70),PeakFilter(1500,3,.8),PeakFilter(2900,5,.8),Compressor(-22,2.5,6,70)),.17),LM),LM)
VC=fecho(igualar(rms(fx(V('chaz_limpa')/6,HighpassFilter(100),PeakFilter(1300,3,.8),PeakFilter(3000,4,.8),Compressor(-22,2.5,6,70)),.17),CZ),CZ)
VR=fecho(igualar(rms(fx(V('ril_limpa')/6,HighpassFilter(160),PeakFilter(900,-2,1),PeakFilter(3200,3,.8),Compressor(-22,2.5,6,70)),.17),RI),RI)
def urso(v,l,g,resp=0): x=rms(fx(v/6,HighpassFilter(75),PeakFilter(260,2,.9),PeakFilter(1800,3,.8),HighShelfFilter(6000,3),Compressor(-24,2.5,8,110)),.15); x=igualar(x,l); x=x+fx(x,HighpassFilter(250),Reverb(room_size=.72,damping=.45,wet_level=1,dry_level=0,width=1))*g; return x+(sala(np.stack([V('ar')]*2,1)*.085,.25,.7) if resp else 0)
VU=urso(V('urso_limpa'),UR,.24,1); VUs=urso(V('urso_S'),URS,.12)
# ---------- GLITCH: mexe no Inst e no Miolo. Nas vozes limpas, nunca.
assert all(np.isfinite(x).all() for x in(bus,VL,VC,VR,VU,VUs,*VM.values())),'numero quebrado (NaN) em alguma faixa'
LIMPAS=dict(lm=VL.copy(),chaz=VC.copy(),ril=VR.copy(),urso=VU.copy(),ursoS=VUs.copy()); INF=[bus,VM['atirou'],VM['segurou']]
MAPA=[]; ms=lambda s:round(s*ST*1000); marca=lambda s,tipo,d=0,**k:MAPA.append(dict(ms=ms(s),compasso=int(s//16),passo=round(s%16,2),tipo=tipo,dur_ms=ms(d),**k))
def stut(x,s,d,p):
    q=sg(s,d);L=q.stop-q.start;g=int(p*ST*SR);c=x[q.start:q.start+g].copy();c[-90:]*=np.linspace(1,0,90)[:,None];c[:40]*=np.linspace(0,1,40)[:,None];x[q]=np.concatenate([c]*(L//g+1))[:L]
def fita(x,s,d): q=sg(s,d);L=q.stop-q.start;src=x[q].copy();p=np.cumsum(np.linspace(1,0,L)**.8);x[q]=np.stack([np.interp(p,np.arange(L),src[:,c]) for c in(0,1)],1)
x_=bus[sg(B(3)+12,4)][::-1].copy(); bus[sg(B(3)+12,4)]=x_
vozes=lambda:np.abs(np.stack([VM['atirou'],VM['segurou'],VL,VC,VR,VU,VUs]).max(0)-np.stack([VM['atirou'],VM['segurou'],VL,VC,VR,VU,VUs]).min(0))
can=suave(vozes()); bus-=banda(bus,600,4000)*.58*f32(can); cl=suave(VL+VC+VR+VU+VUs); bus-=banda(bus,130,420)*.45*f32(suave(VL))
for a in range(3): INF[a]=[bus,VM['atirou'],VM['segurou']][a]
GL=np.zeros((N,2),'float32'); buracos=[]; AR=lambda n_:next('amostras/'+n_+e for e in('.mp3','.flac') if os.path.exists('amostras/'+n_+e)); CACHE={}
def tv(nome,s,d,g,ini=0.,vel=1.,p=0.):
    L=int(d*ST*SR); x=CACHE.setdefault(nome,ler(AR(nome)))[int(ini*SR):]; x=np.interp(np.arange(L)*vel%(len(x)-1),np.arange(len(x)),x); x=x/(np.sqrt((x**2).mean())+1e-6); x=np.tanh(x*.8); x[:40]*=np.linspace(0,1,40); x[-40:]*=np.linspace(1,0,40); k=ix(s); GL[k:k+L]+=f32(x[:,None]*np.array([np.cos((p+1)*np.pi/4),np.sin((p+1)*np.pi/4)])*1.41*g)
def canal(s,d,g=.20,ini=0.): tv('procura_canal',s,d,g,ini); buracos.append((s,d)); marca(s,'canal',d)
def trava(s,d,mseg):
    q=sg(s,d);L=q.stop-q.start;n_=int(mseg*SR/1000); marca(s,'trava',d)
    for x in INF: c=x[q.start-n_:q.start].copy(); c[:30]*=np.linspace(0,1,30)[:,None]; c[-30:]*=np.linspace(1,0,30)[:,None]; x[q]=np.concatenate([c]*(L//n_+1))[:L]
def caixinha_tv(s,d):
    q=sg(s,d); marca(s,'alto_falante_tv',d)
    for x in INF: x[q]=np.tanh(fx(x[q],HighpassFilter(700),HighpassFilter(700),LowpassFilter(2600),LowpassFilter(2600))*2.6)*.6
def fim_de_parte(b,mseg=30,ini=1.5): trava(B(b)-3,1.5,mseg); canal(B(b)-1.5,1.5,.20,ini)      # como na referencia: meio segundo quebrando e clarao cravado no tempo 1
mv=lambda s,d,p:[stut(x,s,d,p) for x in INF[1:]]
# abertura: TV velha
tv('amb_chiado_tv',0,B(8),.030); canal(B(0)+14,2,.10,.3); tv('vhs_glitch',B(3)+8,3,.09); fim_de_parte(8,34,3.6)
fim_de_parte(12,28,1.5); fim_de_parte(20,33,2.2); tv('erro_digital',B(15)+14,2,.12,1.78); mv(B(19)+6,2,.5)
tv('amb_chiado_tv',B(24),58,.045); tv('vhs_glitch',B(26)+8,3,.10,p=.4); canal(B(27)+8.5,1.6,.22,3.7)
bus[sg(B(27)+10,6)]=0; GL[sg(B(27)+10,6)]=0; marca(B(27)+10,'silencio',6)
# refrao (mesmos glitches aprovados)
o=20; tv('erro_digital',B(8+o),1.5,.13,1.78); mv(B(9+o)+10,2,.5); trava(B(9+o)+12,2,42); canal(B(9+o)+14,2,.20,2.2); tv('erro_digital',B(10+o)+15,1,.20,1.78); canal(B(11+o)+9,1,.20,.8); trava(B(11+o)+13,3,19); tv('vhs_glitch',B(12+o)+14,2,.14,p=-.4); trava(B(13+o)+13,1.5,33); canal(B(13+o)+14.5,1.5,.20,4.4)
fim_de_parte(36,24,5.2); mv(B(37)+12,3,.5); trava(B(39)+13,2,38); canal(B(39)+15,1,.2,2.8); caixinha_tv(B(43)+6,6); canal(B(43)+12,4,.22,3.6)
# vozes roubadas: canal troca, o Miolo repete com a voz do outro
for b in(46,50,54): fim_de_parte(b,30,b/20); mv(B(b)+12,2,.5); mv(B(b+1)+10,3,.4); trava(B(b+1)+13,3,(36,27,21)[(b-46)//4]); tv('erro_digital',B(b)+15,1,.18,1.78)
for i in range(8): canal(B(56)+i*4+3.2,.8,.17,.4*i+.3)
for i in range(8): tv('procura_canal',B(58)+i*2+1.6,.4,.17,.3*i)
trava(B(59)+6,3,23); 
for x in INF[1:]: fita(x,B(59)+9,3.5)
fita(bus,B(59)+9,3.5); tv('sem_sinal2',B(59)+9,3,.10,1.); 
for x in INF: x[sg(B(59)+12.5,3.5)]=0
GL[sg(B(59)+12.5,3.5)]=0; marca(B(59)+12.5,'silencio',3.5+8); marca(B(60),'tela_preta',32); tv('amb_chiado_tv',B(60)+4,B(2)-4,.012)
# Urso: nada de glitch. So na escolha a TV volta, baixinho
tv('amb_chiado_tv',B(76),32,.028); marca(B(78)+8,'NOTA_DO_TIRO',8); marca(B(79),'resposta_da_escolha',8)
for x in(bus,): x[sg(B(78)+13,3)]*=.15
fim_de_parte(84,28,1.5); mv(B(82)+8,2,.5); fim_de_parte(88,31,2.2); fim_de_parte(90,24,.8); fim_de_parte(92,36,4.4); fim_de_parte(94,22,3.1); caixinha_tv(B(95)+6,5); canal(B(95)+11,3,.22,3.6); trava(B(95)+14,2,17)
for b in(97,99,101): tv('erro_digital',B(b)+15,1,.18,1.78); mv(B(b)+12,2,.5)
trava(B(103)+12,2.5,24); canal(B(103)+14.5,1.5,.22,5.2); mv(B(104)+4,4,.6)
for s_,d_ in buracos:
    for x in INF: x[sg(s_,d_)]*=.03
GL*=f32(1-.6*cl); bus+=GL
for nome,x,y in(('lm',VL,LIMPAS['lm']),('chaz',VC,LIMPAS['chaz']),('ril',VR,LIMPAS['ril']),('urso',VU,LIMPAS['urso']),('ursoS',VUs,LIMPAS['ursoS'])): assert np.array_equal(x,y),'glitch encostou em '+nome
for b in FL_: marca(B(b),'clarao')
# ---------- dois Inst: iguais ate o compasso 104
fimA=np.zeros((N,2),'float32'); GLa=GL; k0=ix(B(104)); din=curva([(0,-8),(3.9,-7),(7.9,-4.5),(8,-4),(15.9,-3.5),(16,-2.5),(23.9,-2),(24,-6),(27.5,-2.5),(28,-.8),(43.9,-.8),(44,-3),(45.9,-3),(46,-.8),(48,-3),(49.9,-3),(50,-.8),(52,-3),(53.9,-3),(54,-.8),(59.8,0),(60,-8),(62,-9),(66,-8.5),(73.9,-6.5),(74,-8),(76,-7),(79.9,-1),(80,0),(95.9,0),(96,.8),(108,.8)])
def inst(e):
    x=bus.copy(); c=cauda[e].copy()
    if e=='atirou':                                                 # a caixinha morre junto com a TV
        fita(c,B(106)+6,8); c[ix(B(106)+14):]=0; g=ler(AR('amb_chiado_tv')); g=np.resize(g/np.sqrt((g**2).mean()),N)[:,None]*.02; q=sg(B(105),30); x[q]+=f32(g[q]); y=ler(AR('sem_sinal2')); q=sg(B(106)+12,3); y=y[int(1*SR):][:q.stop-q.start]; x[q.start:q.start+len(y)]+=f32(y/np.sqrt((y**2).mean()))[:,None]*.05
    assert np.abs(c[:k0-50]).max()<1e-6; x=x+c*1.25; return fx(x,Compressor(-10,1.8,25,120),HighShelfFilter(9000,2))*din*(curva([(0,0),(79+6/16,0),(79+7.4/16,-9),(79+14.5/16,-9),(79+15.7/16,0),(108,0)]) if e=='atirou' else 1)
IN=dict(ex.map(lambda e:(e,inst(e)),('atirou','segurou')))
voc=curva([(0,-2.5),(23.9,-2.5),(24,-1),(27.9,0),(28,1.9),(43.9,1.9),(44,1.),(59.9,1.5),(60,0),(79.9,0),(80,2.5),(108,2.5)])*.92
for e in VM: VM[e]*=voc
VL*=voc*curva([(0,0),(27.9,0),(28,2),(43.9,2),(44,1),(59.9,1),(60,0),(79.9,0),(80,2),(108,2)]); VC*=voc*curva([(0,1.5),(108,1.5)]); VR*=voc*curva([(0,.5),(108,.5)]); VU*=voc*curva([(0,-3.5),(66,-3.5),(73,-2),(108,-2.5)]); VUs*=voc*curva([(0,3.5),(95.9,3.5),(96,5.5),(103.9,5.5),(104,1.5),(105,-3),(108,-3)]); VM['atirou']*=curva([(0,0),(104.7,0),(105,4.5),(108,4.5)]); VM['segurou']*=curva([(0,0),(95.9,0),(96,-1.8),(103.9,-1.8),(104,0),(108,0)])
# a resposta: tiro ou ar
EF={e:np.zeros((N,2),'float32') for e in IN}; ti=ler('sons/escopeta_tiro_lensflare.mp3'); ti=ti/abs(ti).max(); ti=ti[max(0,int(np.argmax(np.abs(ti)>.05))-44):].copy(); ti[:44]*=np.linspace(0,1,44); y=np.zeros(N,'float32'); i=ix(B(79)); y[i:i+len(ti)]=ti; y=np.stack([y]*2,1); y=fx(y,LowShelfFilter(120,6),Distortion(6))*.55; EF['atirou']+=y+fx(y,Reverb(room_size=.9,damping=.3,wet_level=1,dry_level=0,width=1))*.5*curva([(0,0),(79+5.5/16,0),(79+7.3/16,-11),(108,-11)])
# ele recarrega no tempo: ferrolho pra tras no 3, pra frente no 4, e o refrao cai no 1
def recarga(b,som=1.05,sala_=.16):                       # ferrolho pra tras no passo 8, pra frente no 12, cartucho no chao no 14
    bo=ler('sons/escopeta_bombeada_lensflare.mp3'); bo=bo/abs(bo).max(); y=np.zeros(N,'float32')
    for a_,z_,bate,passo in((.02,.40,.160,8),(.42,.84,.636,12)):
        p=bo[int(a_*SR):int(z_*SR)].copy(); p[:200]*=np.linspace(0,1,200); p[-900:]*=np.linspace(1,0,900); j=ix(B(b)+passo)-int((bate-a_)*SR); y[j:j+len(p)]+=p
    p=ler('sons/escopeta_cartucho_lensflare.mp3'); p=p/abs(p).max(); j=ix(B(b)+14)-int(.198*SR); y[j:j+len(p)]+=p*.3
    y=fx(y,HighpassFilter(90),PeakFilter(180,4,.8),PeakFilter(2600,3,.8),Compressor(-18,3,3,60))*som; return y+fx(y,Reverb(room_size=.55,damping=.4,wet_level=1,dry_level=0,width=1))*sala_
EF['atirou']+=recarga(79)
# abertura: LM ja entra com a arma na mao e recarrega antes de a batida cair (compasso 3 -> 4). Vai no Inst, igual nos dois finais
y=recarga(3,.8,.22); marca(B(3)+8,'abertura_ferrolho_tras',4); marca(B(3)+12,'abertura_ferrolho_frente',4)
for e in IN: IN[e]=IN[e]+y
marca(B(79),'tiro',0,final='atirou'); marca(B(79)+8,'recarga_ferrolho_tras',4,final='atirou'); marca(B(79)+12,'recarga_ferrolho_frente',2,final='atirou'); marca(B(79)+14,'cartucho_no_chao',0,final='atirou')
q=sg(B(79)+2,14); L=q.stop-q.start; EF['atirou'][q]+=f32(np.sin(2*np.pi*3520*np.arange(L)/SR)*np.minimum(1,np.arange(L)/9000)*np.linspace(1,.2,L)*.018)[:,None]                    # zumbido no ouvido
so_=ler('bancos/male2__long_tones__inhaled__m2_long_inhaled_o.wav')[int(.35*SR):int(1.45*SR)][::-1]; so_=np.interp(np.arange(0,len(so_)-1,1.5),np.arange(len(so_)),so_); so_=so_/np.sqrt((so_**2).mean())*np.linspace(1,0,len(so_))**1.3*np.minimum(1,np.arange(len(so_))/2500); y=np.zeros(N,'float32'); y[i:i+len(so_)]=so_*.07; EF['segurou']+=sala(np.stack([y]*2,1),.4,.7)                    # ele solta o ar
ca=ler('sons/escopeta_cartucho_lensflare.mp3'); ca=ca/abs(ca).max()*.22; j=ix(B(79)+8); y=np.zeros(N,'float32'); y[j:j+len(ca)]=ca; EF['segurou']+=sala(np.stack([y]*2,1),.4,.7)
ff=np.ones(N,'float32'); L=int(1.6*SR); ff[-L:]=np.linspace(1,0,L)**1.5
def pacote(e): d={'Inst':IN[e],'Voices-miolo':VM[e],'Voices-lm':VL,'Voices-chaz':VC,'Voices-rilley':VR,'Voices-urso':VU+(VUs if e=='segurou' else 0),'Efeito-escolha':EF[e]}; return {k:v*ff[:,None] for k,v in d.items()}
P={e:pacote(e) for e in IN}; G0=1.45; GR={}                       # um limitador por final; ate o tiro (compasso 79) saem identicos, que e onde o jogo troca
for e,p in P.items(): pk=np.maximum(np.abs(sum(p.values())).max(1)*G0,np.max([np.abs(v).max(1) for v in p.values()],0)*G0*.76/.97); GR[e]=f32(uniform_filter1d(np.minimum(1,.76/np.maximum(maximum_filter1d(pk,441),1e-6)),441))
for e in GR: print(e,'limitador: refrao %.1f dB, final %.1f dB'%tuple(20*np.log10(GR[e][ix(B(a)):ix(B(b))]).mean() for a,b in((28,44),(80,104))))
import sys; os.makedirs('saida',exist_ok=True)
def grava(a): n_,x=a; sf.write(n_,x,SR,subtype='PCM_16')
W=[]
for e,p in P.items():
    p={k:v*G0*GR[e][:,None] for k,v in p.items()}; W+=[(f'saida/{e}_{k}.wav',v) for k,v in p.items()]+[(f'saida/miolo_{e}.wav',sum(p.values()))]
list(ex.map(grava,W)); MAPA.sort(key=lambda x:x['ms']); json.dump(dict(bpm=BPM,passos_por_compasso=16,secoes={k:ms(B(v)) for k,v in SEC.items()},eventos=MAPA),open('saida/mapa.json','w'),ensure_ascii=False,indent=1); print(len(MAPA),'ganchos no mapa')
