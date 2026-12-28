# confere TUDO que esta em mod/ lendo do disco
import os,sys,json,glob;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from PIL import Image;from folha import le,quadro
AQ=os.path.dirname(os.path.abspath(__file__));M=os.path.normpath(AQ+'/../mod')+'/';er=[];nf=nq=0;pt=0;cache={};corte=[]
for x in sorted(glob.glob(M+'images/**/*.xml',recursive=True)):
    b=x[:-4];F,o=le(b);cache[os.path.relpath(b,M+'images')]=o;nf+=1;nq+=len(o);pt+=F.shape[0]*F.shape[1]*4
    if max(F.shape[:2])>4096:er.append(('grande',b))
    for n,t in o.items():
        if not quadro(t)[...,3].any() and 'brasas' not in str(b):er.append(('vazio',b,n))
        q=t[1];a=quadro(t)[...,3]>40
        if '/characters/' in b and (a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any()):corte.append((os.path.basename(b),n,[k for k,v in zip(('topo','baixo','esq','dir'),(a[0].sum(),a[-1].sum(),a[:,0].sum(),a[:,-1].sum())) if v]))
        if not n[-4:].isdigit():er.append(('nome',n))
    fw={(q['frameWidth'],q['frameHeight']) for _,q in o.values()}
    if len(fw)>1 and not any(q in b for q in('receptores','/barra/','/efeitos/','/golpes/')):er.append(('tela varia',b,fw))
for p in glob.glob(M+'images/**/*.png',recursive=True):
    im=Image.open(p)
    if im.mode!='RGBA':er.append(('modo',p,im.mode))
    if max(im.size)>4096:er.append(('grande',p,im.size))
    if not os.path.exists(p[:-4]+'.xml'):pt+=im.size[0]*im.size[1]*4
def tem(asset,pref,onde):
    if asset not in cache:er.append(('sem folha',asset,onde));return
    if not any(n.startswith(pref) for n in cache[asset]):er.append(('prefixo ausente',pref,asset,onde))
    r={n[len(pref):] for n in cache[asset] if n.startswith(pref)}
    if any(len(k)!=4 or not k.isdigit() for k in r):er.append(('prefixo pega outra animacao',pref,asset,sorted(r)[:3]))
for f in sorted(glob.glob(M+'data/**/*.json',recursive=True)):
    d=json.load(open(f));r=os.path.relpath(f,M)
    if '/characters/' in f:
        for a in d['animations']:tem(a.get('assetPath',d['assetPath']),a['prefix'],r)
        nm={a['name'] for a in d['animations']};falta={'idle','singLEFT','singDOWN','singUP','singRIGHT'}-nm
        if falta:er.append(('faltam',r,falta))
        ic='icons/icon-'+d['healthIcon']['id'];[tem(ic,k,r) for k in('idle','losing')];print(r,len(nm),'animacoes; escala',d['scale'])
        if not(d['isPixel'] and d['healthIcon']['isPixel']):er.append(('sem isPixel',r))
    if '/stages/' in f:
        for p in d['props']:
            if p.get('animations'):[tem(p['assetPath'],a['prefix'],r) for a in p['animations']]
            elif not os.path.exists(M+'images/'+p['assetPath']+'.png'):er.append(('sem imagem',p['assetPath'],r))
    if '/notestyles/' in f:
        for k,a in d['assets'].items():
            s=a['assetPath'].split(':')[-1]
            if k=='holdNote':
                if not os.path.exists(M+'images/'+s+'.png'):er.append(('sem rabo',s))
            else:[tem(s,q['prefix'],r) for q in a['data'].values()]
# pes: linha mais baixa e centro da faixa dos pes, por personagem (em px da folha)
for c in('lm','chaz','rilley','urso','dom-miolo'):
    d=json.load(open(f'{M}data/characters/{c}.json'));L=[];vis={}
    for a in d['animations']:
        if a['name'].split('-')[0] in('baleado',):continue
        o=cache[a.get('assetPath',d['assetPath'])]
        for n in sorted(k for k in o if k.startswith(a['prefix'])):
            _,q=o[n];k=(a.get('assetPath'),q['x'],q['y'])
            if k in vis:continue
            im=quadro(o[n])[...,3]>127;y=np.nonzero(im.any(1))[0][-1];xs=np.nonzero(im[max(0,y-9):y+1].any(0))[0];vis[k]=1;L.append((y,xs[0],xs[-1],n))
    ys=np.array([l[0] for l in L]);print(f'pes {c}: base y {ys.min()}..{ys.max()} (moda {np.bincount(ys).argmax()}) em {len(L)} desenhos; fora da moda >2px:',[l[3] for l in L if abs(l[0]-np.bincount(ys).argmax())>2][:12])
print(f'{nf} folhas, {nq} quadros, {pt/1e6:.0f} MB de textura se TUDO carregar junto');print('tocam a borda da tela do quadro (possivel corte):',len(corte));[print('  ',c) for c in corte[:40]]
# pixel art de verdade? nada de borrado (alfa so 0 ou 255) e poucas cores por folha de personagem limpo
for b,o in cache.items():
    F=next(iter(o.values()))[0];al=F[...,3];meio=((al>0)&(al<255)).mean()
    if meio>0 and not b.startswith('padaria/poeira'):er.append(('alfa parcial',b,round(100*meio,3)))
    if b in('characters/lm','characters/chaz','characters/rilley','characters/urso'):print(b,'cores:',len(np.unique(F[al>0][:,:3],axis=0)))
print('ERROS:',er or 'nenhum')
