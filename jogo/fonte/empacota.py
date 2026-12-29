"""Monta a pasta do mod (V-Slice) e o .zip.  uso: python3 empacota.py [VERSAO]
mods/dom-miolo/  <- arte/mod + songs (audio.py) + chart.py + scripts + isto aqui
MOD_SAIDA=pasta muda onde o mod e montado (o zip sai ao lado); SEM_EFEITOS=1 deixa de fora os efeitos de tela que ainda estao em obra"""
import sys,os,shutil,json,zipfile,re
AQ=os.path.dirname(os.path.abspath(__file__));RZ=os.path.join(AQ,'..');AR=os.path.join(AQ,'../../arte/mod');D=os.environ.get('MOD_SAIDA') or os.path.join(RZ,'dom-miolo');ID='reasoning'
sys.path.insert(0,os.path.join(AQ,'../../arte/fonte'));sys.path.insert(0,AQ);[sys.path.insert(0,os.path.join(AQ,q)) for q in('../../musica/fonte','../../v11') if os.path.isdir(os.path.join(AQ,q))]
import numpy as np;from PIL import Image,ImageDraw,ImageFont;import xml.etree.ElementTree as ET
import chart,partitura as pt
SE=bool(os.environ.get('SEM_EFEITOS'));ver=sys.argv[1] if len(sys.argv)>1 else '0.1.0'
CONTATO=(' Quer que eu remova alguma coisa? E so pedir em '+os.environ['CONTATO']+' que eu removo.') if os.environ.get('CONTATO') else ''   # e-mail do autor: vem de fora, nao fica no codigo
J=lambda p:json.load(open(p))
def G(p,o,**k):
    p=os.path.join(D,p);os.makedirs(os.path.dirname(p),exist_ok=True)
    if isinstance(o,str):open(p,'w').write(o)
    elif isinstance(o,Image.Image):o.save(p,optimize=True)
    else:json.dump(o,open(p,'w'),indent=1,ensure_ascii=False)
for q in('data','images','shared','scripts','shaders'):shutil.rmtree(os.path.join(D,q),ignore_errors=True)
def copia(a,b):shutil.copytree(a,os.path.join(D,b),dirs_exist_ok=True)
for q in('characters','notas','padaria','silhueta','barra')+(()if SE else('efeitos',)):copia(f'{AR}/images/{q}',f'shared/images/{q}')
copia(f'{AR}/images/icons','images/icons')
copia(f'{AR}/images/capa','images/freeplay/albumRoll');G('data/ui/freeplay/albums/dom-miolo.json',J(f'{AR}/data/capa.json'))   # capa do disco no Freeplay
for s in('songs','notekinds','characters')+(()if SE else('modules',)):copia(f'{AQ}/scripts/{s}',f'scripts/{s}')
if not SE and os.listdir(f'{AQ}/shaders'):copia(f'{AQ}/shaders','shaders')
# ---- personagens
for c in('lm','chaz','rilley','urso','dom-miolo','seu-sonho','dona-broa'):
    d=J(f'{AR}/data/characters/{c}.json')
    if c=='lm':                                                            # na tela de morte ele fica invisivel (quem morre sao os desenhos de images/morte); a duracao de firstDeath diz ao jogo quando comeca a musica
        for sf_,n in(('',6),('-juntos',9),('-urso',10)):d['animations']+=[dict(name='firstDeath'+sf_,prefix='LM parado',offsets=[0,0],frameRate=1,looped=False,frameIndices=[0]*n)]+[dict(name=x+sf_,prefix='LM parado',offsets=[0,0],frameRate=1,looped=True,frameIndices=[0]) for x in('deathLoop','deathConfirm')]
    G(f'data/characters/{c}.json',d)
G('data/stages/padaria.json',J(f'{AR}/data/stages/padaria.json'))
PX=J(os.environ.get('FNF_ASSETS','/home/user/funkincrew/assets')+'/preload/data/notestyles/pixel.json')['assets']   # o jogo NAO procura a cobertura da nota comprida no fallback (fecha na 1a nota comprida), entao vai copiada
# ---- notas; 'pixel' do jogo cobre o que o estilo nao tem (contagem, julgamentos, faiscas)
for n in('lm','miolo'):
    d=J(f'{AR}/data/notestyles/{n}.json');d['fallback']='pixel';d['assets']['noteStrumline']['offsets']=[26.6,28.6];d['assets']['note'].setdefault('offsets',[0,0]);d['assets']['holdNote']['offsets']=[2,0];[d['assets'].setdefault(k,PX[k]) for k in('holdNoteCover','noteSplash')];G(f'data/notestyles/{n}.json',d)
# ---- setas de golpe: a seta normal do jogo, na direcao dela, so com um detalhe. Dourada com mira = atirar (a da escolha tambem); vermelha com "!" = desviar
import notas_px as npx
def seta_golpe(tipo,i,q):
    velha=npx.COR[i],npx.MARCA;T=24;o=np.zeros((T,T,4),np.uint8);D_=[tuple(c)+(255,) for c in((22,13,28),(255,255,255),(255,70,52),(255,196,60))]
    npx.COR[i]=['#ffb92e','#b86f10','#fff0b4'] if tipo=='tiro' else [['#f5281e','#96101c','#ffb3a4'],['#ff5a2a','#b01c1c','#fff0dc']][q%2]
    if tipo=='desvia':npx.MARCA=[]
    try:a=npx.seta(i,'nota')
    finally:npx.COR[i],npx.MARCA=velha
    o[2:22,2:22]=a
    if tipo=='tiro':                                                       # quatro risquinhos de mira, que fecham e abrem
        g=[0,0,1,1][q];c=D_[2]
        for k in(0,1):
            for a_,b_ in((g+k,11),(g+k,12),(23-g-k,11),(23-g-k,12)):
                for y,x in((a_,b_),(b_,a_)):
                    if o[y,x,3]==0:o[y,x]=c
    else:                                                                  # "!" em pe, sempre legivel
        for y,x in[(y,x) for y in(7,8,9,10,11,14,15) for x in(11,12)]:
            for dy in(-1,0,1):
                for dx in(-1,0,1):
                    if o[y+dy,x+dx,3]:o[y+dy,x+dx]=D_[0]
        for y,x in[(y,x) for y in(7,8,9,10,11,14,15) for x in(11,12)]:o[y,x]=D_[1]
    return o
esc=J(f'{AR}/data/notestyles/lm.json')['assets']['note']['scale']
for tipo,nome in(('tiro','Atirar (Reasoning)'),('desvia','Desviar (Reasoning)')):   # o quadro vale 20x20 como as outras notas (senao o jogo centraliza errado); o desenho passa 2 px para cada lado
    fo=Image.new('RGBA',(26*4,26*4));xm=[]
    for i,dr in enumerate(('Left','Down','Up','Right')):
        for q in range(4):fo.paste(Image.fromarray(seta_golpe(tipo,i,q)),(q*26+1,i*26+1));xm.append(f'\t<SubTexture name="{tipo}{dr}{q:04d}" x="{q*26+1}" y="{i*26+1}" width="24" height="24" frameX="2" frameY="2" frameWidth="20" frameHeight="20"/>')
    G(f'shared/images/notas/{tipo}-notas.png',fo);G(f'shared/images/notas/{tipo}-notas.xml',f'<?xml version="1.0" encoding="utf-8"?>\n<TextureAtlas imagePath="{tipo}-notas.png">\n'+'\n'.join(xm)+'\n</TextureAtlas>\n')
    G(f'data/notestyles/{tipo}.json',dict(version='1.1.0',name=nome,author='LM',fallback='lm',assets=dict(note=dict(assetPath=f'shared:notas/{tipo}-notas',scale=esc,offsets=[0,0],isPixel=True,animated=True,data={k.lower():dict(prefix=tipo+k,frameRate=12,looped=True) for k in('Left','Down','Up','Right')}),holdNoteCover=PX['holdNoteCover'],noteSplash=PX['noteSplash'])))
copia(f'{AR}/images/golpes','shared/images/golpes');copia(f'{AR}/images/morte','shared/images/morte')
import sons;sons.main(os.path.join(D,'shared/sounds/golpes'))
# ---- setas e musica
chart.main(os.path.join(D,'data/songs',ID))
sc=os.path.join(D,'scripts/songs',ID+'.hxc');t=open(sc).read();ur=[[s,l,d] for s,m,d,v,l in chart.faixas([(s,m,d,'urso') for s,m,d in pt.URS])];t=t.replace('/*URSO_CANTA*/[]',json.dumps(ur));assert 'URSO_CANTA*/' not in t;open(sc,'w').write(t)
if not os.path.exists(os.path.join(D,'songs',ID,'Inst.ogg')):import audio;audio.main(os.path.join(D,'songs',ID))
import morte_som;morte_som.main(D)
# ---- menu de pausa: as tabelas entram no script (rosto do LM por quadro, o que falta da musica, pesos da probabilidade)
import chance,pausa_som,glob
copia(f'{AR}/images/pausa','shared/images/pausa');pausa_som.main(D)
pp=os.path.join(D,'scripts/modules/miolo-pausa.hxc');t=open(pp).read();ch=json.load(open(glob.glob(os.path.join(D,'data/songs',ID,'*-chart.json'))[0]))
rs=J(f'{AR}/data/pausa-rosto.json');tb=chance.tabela(ch);tb={k:tb[k] for k in sorted(tb,key=lambda k:k!='normal')}
for m,v in(('/*POSES*/[]',list(rs)),('/*ROSTO*/[]',list(rs.values())),('/*NIVEIS*/[]',list(tb)),('/*RESTA*/[]',list(tb.values())),('/*PESO*/[]',chance.PESO)):assert m in t,m;t=t.replace(m,json.dumps(v,separators=(',',':'),ensure_ascii=False))
open(pp,'w').write(t)
# ---- menus
def texto(l,cor,k,sombra=(16,10,20)):
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',11);w=max(int(f.getlength(x)) for x in l)+4;m=Image.new('L',(w,len(l)*12+3),0);d=ImageDraw.Draw(m);d.fontmode='1'
    for i,x in enumerate(l):d.text(((w-f.getlength(x))//2,i*12),x,255,font=f)
    m=np.array(m)>0;o=np.zeros(m.shape+(4,),np.uint8)
    for a in(-1,0,1):
        for b in(-1,0,1,2):o[np.roll(np.roll(m,b,0),a,1)]=sombra+(255,)
    o[m]=cor+(255,);return Image.fromarray(o).resize((w*k,m.shape[0]*k),0)
import gosma
def letreiro():                                                            # titulo da semana: letra dourada de padaria sendo comida pela gosma do Miolo
    t=np.array(texto(['DOM','MIOLO'],(240,196,110),1));y,x=np.nonzero((t[...,:3]==(240,196,110)).all(-1));m=(t.shape[0]-3)/2
    for j,i in zip(y,x):f=(j%m)/m;t[j,i,:3]=(255,236,170) if f<.3 else (240,190,92) if f<.62 else (206,128,48)
    t=np.pad(t,((5,7),(7,5),(0,0)));C=np.repeat(np.repeat(t,8,0),8,1);h,w=C.shape[:2];ys,xs=np.mgrid[0:h,0:w]/8.;A=C[...,3]>0
    fr=t.shape[1]*.30+3*np.sin(ys*.5)+ys*.35;I=np.clip(.5+(fr-xs)/10.,0,1)*A;Gr=np.clip((fr+8-xs)/10.,0,1)*A;z=np.zeros((h,w))
    r,_=gosma.infecta(C,I,z,z,Gr,np.array(Image.open(os.path.join(AQ,'../../arte/fonte/colagens/miolo.png')).convert('RGB')),q=1,n=8,seed=5,forca=.7);r=Image.fromarray(r[::2,::2]);return r.crop(r.getbbox())
G('images/storymenu/titles/dom-miolo.png',letreiro())
def idle(c):
    im=Image.open(f'{AR}/images/characters/{c}.png').convert('RGBA');s=ET.parse(f'{AR}/images/characters/{c}.xml').getroot();q=[x for x in s if 'parado' in x.get('name')][0];g=lambda k:int(q.get(k));return im.crop((g('x'),g('y'),g('x')+g('width'),g('y')+g('height')))
m=idle('dom-miolo');G('images/storymenu/props/dom-miolo.png',m);l=idle('lm').transpose(0);G('images/storymenu/props/lm-miolo.png',l.resize((l.width*5,l.height*5),0))
P=lambda a,x,y:dict(assetPath='storymenu/props/'+a,scale=1.0,isPixel=False,offsets=[x,y],animations=[],danceEvery=0,startingAnimation='')
G('data/levels/dom-miolo.json',dict(version='1.0.0',name='DOM MIOLO',titleAsset='storymenu/titles/dom-miolo',props=[P('dom-miolo',150,24),P('lm-miolo',330,60)],background='#7a1f2b',songs=[ID]))
ic=Image.open(f'{AR}/images/icons/icon-dom-miolo.png').convert('RGBA');q=ET.parse(f'{AR}/images/icons/icon-dom-miolo.xml').getroot()[0];g=lambda k:int(q.get(k));mi=ic.crop((g('x'),g('y'),g('x')+g('width'),g('y')+g('height')))
bg=Image.new('RGBA',(256,256),(122,31,43,255));bg.alpha_composite(mi,((256-mi.width)//2,(256-mi.height)//2));G('_polymod_icon.png',bg)
fr=Image.new('RGBA',(64,48));p=mi.resize((mi.width//4,mi.height//4),0);fr.paste(p,((64-p.width)//2,(48-p.height)//2));G('images/freeplay/icons/dom-miolopixel.png',fr)
G('_polymod_meta.json',dict(title='Dom Miolo',description='Mod de fa feito por LM, tema Pibby. LM contra Dom Miolo na musica Reasoning. A voz do LM NAO e nossa: e do critter, de Critterpedia (Bumfuzzle 2026). Creditos completos no CREDITS.md.'+CONTATO,contributors=[dict(name='LM',role='Criador, personagens'),dict(name='Critterpedia',role='Voz do LM (critter, Bumfuzzle 2026)'),dict(name='bubbl',role='Voz do LM (critter, Bumfuzzle 2026)'),dict(name='Agua Tonica',role='Port do Bumfuzzle 2026 para V-Slice',url='https://www.youtube.com/@aguatonica')],api_version='0.8.0',mod_version=ver,license='Uso privado; ver CREDITS.md'))
cr=open([q for q in(f'{AQ}/CREDITS.md',f'{AQ}/../../CREDITS.md','/home/user/fnf-dom-miolo/CREDITS.md') if os.path.exists(q)][0]).read();G('CREDITS.md',cr+('\n## Contato\n'+CONTATO.strip()+'\n' if CONTATO else ''))
z=os.path.join(os.path.dirname(os.path.abspath(D)),f'dom-miolo-v{ver}.zip')
if os.path.exists(z):os.remove(z)
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as f:
    for r,_,fs in sorted(os.walk(D)):
        for n in sorted(fs):a=os.path.join(r,n);f.write(a,os.path.relpath(a,D),zipfile.ZIP_STORED if n.endswith(('.ogg','.png')) else None)
print(z,os.path.getsize(z)//1024,'KB')
