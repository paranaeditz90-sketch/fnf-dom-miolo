import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from PIL import Image;from folha import empacota
T=sys.argv[1];AQ=os.path.dirname(os.path.abspath(__file__));MOD=AQ+'/../mod/images/characters/';DT=AQ+'/../mod/data/characters/';os.makedirs(DT,exist_ok=True)
NO={'LEFT':'esquerda','DOWN':'baixo','UP':'cima','RIGHT':'direita'}
def pref(ch,n):
    for d,x in NO.items():
        if n=='sing'+d:return f'{ch} canta {x}'
        if n=='sing'+d+'-hold':return f'{ch} segura {x}'
        if n=='sing'+d+'-end':return f'{ch} volta {x}'
        if n=='sing'+d+'miss':return f'{ch} erra {x}'
    return f'{ch} '+{'idle':'parado','mira-hold':'firme','recarrega-hold':'firme','baleado-hold':'caido','idle-arma':'armado','abertura-recarrega':'abre recarga','abertura-guarda':'abre guarda'}.get(n,n)
def carrega(pasta,sub=''):
    J=json.load(open(f'{T}/{pasta}/lista.json'));A={}
    for q in J['l']:
        f=f'{T}/{sub or pasta}/{q["n"]}_{q["i"]}.png'
        if os.path.exists(f):A.setdefault(q['n'],[]).append((np.array(Image.open(f).convert('RGBA')),q['d']))
    return J,A
def grava(ch,arq,A,filtro=lambda n:1):return empacota([(pref(ch,n),A[n]) for n in A if filtro(n) and n!='recarrega-hold'],MOD+arq)
def js(id_,nome,ch,A,esc,flip):                                              # folha no tamanho real do pixel; o jogo amplia (isPixel desliga o borrado)
    an=[dict(name=n,prefix=pref(ch,n),offsets=[0,0],frameRate=24,looped=n.endswith('-hold')) for n in A]
    J=dict(version='1.0.2',name=nome,renderType='sparrow',assetPath='characters/'+id_,scale=esc,healthIcon=dict(id=id_,isPixel=True,scale=1.,flipX=False,offsets=[0,0]),danceEvery=2,singTime=8,startingAnimation='idle',cameraOffsets=[0,0],offsets=[0,0],flipX=flip,isPixel=True,animations=an)
    json.dump(J,open(DT+id_+'.json','w'),indent=2,ensure_ascii=False)
R=[];quem=sys.argv[2].split(',')
for id_,p,ch,nm,fl in(('lm','CLM','LM','LM',True),('chaz','CCH','Chaz','Chaz',True),('rilley','CRI','Rilley','Rilley',True),('urso','CUR','Urso','Urso',False)):
    if id_ in quem:J,A=carrega('px/'+p);R.append(grava(ch,id_,A));js(id_,nm,ch,A,8,fl)
for id_,p,ch,nm in(('seu-sonho','sonho','Sonho','Seu Sonho'),('dona-broa','broa','Broa','Dona Broa')):      # o casal infectado (casal.js + casal_gosma.py)
    if 'casal' in quem:J,A=carrega('cs/'+p,'cs/'+p+'_g');R.append(grava(ch,id_,A));js(id_,nm,ch,A,round(8/3,5),False);d=json.load(open(DT+id_+'.json'));d['healthIcon']['id']='dom-miolo';json.dump(d,open(DT+id_+'.json','w'),indent=2,ensure_ascii=False)
if 'miolo' in quem:J,A=carrega('px/campos','px/q/base');R.append(grava('Miolo','dom-miolo',A));js('dom-miolo','Dom Miolo','Miolo',A,round(8/3,5),False)
if 'vozes' in quem:
    for d in('miolo','chaz','rilley','lm','urso'):J,A=carrega('px/campos','px/q/'+d);R.append(grava('Miolo','dom-miolo-voz-'+d,A))
for r in R:print(r)
