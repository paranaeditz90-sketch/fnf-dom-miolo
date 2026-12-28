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
    return f'{ch} '+{'idle':'parado','mira-hold':'firme','recarrega-hold':'firme','baleado-hold':'caido'}.get(n,n)
def carrega(pasta,sub=''):
    J=json.load(open(f'{T}/{pasta}/lista.json'));A={}
    for q in J['l']:
        f=f'{T}/{sub or pasta}/{q["n"]}_{q["i"]}.png'
        if os.path.exists(f):A.setdefault(q['n'],[]).append((np.array(Image.open(f).convert('RGBA')),q['d']))
    return J,A
def grava(ch,arq,A,filtro):return empacota([(pref(ch,n),A[n]) for n in A if filtro(n) and n!='recarrega-hold'],MOD+arq)
def js(id_,nome,ch,A,esc,flip,cam,sing,asset,outro=None,ic=1.):
    an=[]
    for n in A:
        q=dict(name=n,prefix=pref(ch,n),offsets=[0,0],frameRate=24,looped=n.endswith('-hold'))
        if outro and outro[0](n):q['assetPath']='characters/'+outro[1]
        an.append(q)
    J=dict(version='1.0.2',name=nome,renderType='multisparrow' if outro else 'sparrow',assetPath='characters/'+asset,scale=round(1/esc,5),healthIcon=dict(id=id_,isPixel=False,scale=ic,flipX=False,offsets=[0,0]),danceEvery=2,singTime=sing,startingAnimation='idle',cameraOffsets=cam,offsets=[0,0],flipX=flip,isPixel=False,animations=an)
    json.dump(J,open(DT+id_+'.json','w'),indent=2,ensure_ascii=False)
R=[]
quem=sys.argv[2].split(',')
if 'lm' in quem:
    J,A=carrega('ex_CLM');esc=lambda n:n.split('-')[0] in('mira','atira','recarrega','abaixa');R+=[grava('LM','lm',A,lambda n:not esc(n)),grava('LM','lm-escopeta',A,esc)];js('lm','LM','LM',A,J['esc'],True,[0,0],8,'lm',(esc,'lm-escopeta'))
for id_,p,ch,nm,fl in(('chaz','ex_CCH','Chaz','Chaz',True),('rilley','ex_CRI','Rilley','Rilley',True),('urso','ex_CUR','Urso','Urso',False)):
    if id_ in quem:J,A=carrega(p);R.append(grava(ch,id_,A,lambda n:1));js(id_,nm,ch,A,J['esc'],fl,[0,0],8,id_)
if 'miolo' in quem:
    J,A=carrega('ex_miolo','q_miolo/base');b=lambda n:n.startswith(('singUP','singRIGHT'));R+=[grava('Miolo','dom-miolo',A,lambda n:not b(n)),grava('Miolo','dom-miolo-2',A,b)];js('dom-miolo','Dom Miolo','Miolo',A,J['esc'],False,[0,0],8,'dom-miolo',(b,'dom-miolo-2'))
if 'vozes' in quem:
    for d in('miolo','chaz','rilley','lm','urso'):J,A=carrega('ex_miolo','q_miolo/'+d);R.append(grava('Miolo','dom-miolo-voz-'+d,A,lambda n:1))
for r in R:print(r)
