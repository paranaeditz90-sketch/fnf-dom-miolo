# folhas de contato: le das folhas prontas do mod (nao dos desenhos soltos)
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from PIL import Image,ImageDraw,ImageFont;from folha import le,quadro
AQ=os.path.dirname(os.path.abspath(__file__));M=AQ+'/../mod/';F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19);BG=(128,134,142)
def desenhos(ch,anim,voz=None):                                            # quadros distintos, em ordem
    d=json.load(open(f'{M}data/characters/{ch}.json'));a=[q for q in d['animations'] if q['name']==anim][0];s=a.get('assetPath',d['assetPath']);o=C.setdefault(s,le(M+'images/'+s)[1]);r=[];u=None
    v=C.setdefault('v'+str(voz),le(f'{M}images/characters/dom-miolo-voz-{voz}')[1]) if voz else None;i=0
    while f"{a['prefix']}{i:04d}" in o:
        n=f"{a['prefix']}{i:04d}";q=quadro(o[n]);k=(q.tobytes(),)
        if k!=u:
            im=Image.fromarray(q)
            if voz and n in v:w=Image.fromarray(quadro(v[n])).resize(im.size,0);im=im.copy();im.alpha_composite(w)
            r.append(im)
        u=k;i+=1
    return r
def folha(ch,linhas,saida,alt=200,larg=2400):
    L=[[(rot,desenhos(ch,an,vz)) for rot,an,vz in li] for li in linhas];b=[im.getchannel('A').point(lambda v:255*(v>60)).getbbox() for li in L for _,ds in li for im in ds];x0,y0,x1,y1=min(q[0] for q in b),min(q[1] for q in b),max(q[2] for q in b),max(q[3] for q in b)
    por=max(sum(len(ds) for _,ds in li) for li in L);por=min(por,14);cw=(larg-20)//por;e=min(alt/(y1-y0),(cw-4)/(x1-x0));e=max(1,int(e)) if e>=1 else e;a=int((y1-y0)*e);w=int((x1-x0)*e);y=10;pl=[]
    for li in L:
        c=0
        for rot,ds in li:
            pl.append((rot,None,12+(c%por)*cw,y+(c//por)*(a+34)))
            for im in ds:pl.append((None,im,10+(c%por)*cw,y+(c//por)*(a+34)+26));c+=1
        y+=(-(-c//por))*(a+34)+8
    o=Image.new('RGB',(larg,y+4),BG);d=ImageDraw.Draw(o)
    for rot,im,x,yy in pl:
        if rot:d.text((x,yy),rot,fill=(24,26,30),font=F)
        else:c=im.crop((x0,y0,x1,y1)).resize((w,a),0);o.paste(c,(x,yy),c)
    o.save(f'{AQ}/../previa/{saida}.png');print(saida,o.size)
C={};SG=[('esquerda','singLEFT'),('baixo','singDOWN'),('cima','singUP'),('direita','singRIGHT')]
P1=lambda miss=0:[[('parado (idle)','idle',None)]]+[[(f'canta {p}',a,None),('segura',a+'-hold',None),('volta',a+'-end',None)]+([('erra',a+'miss',None)] if miss else []) for p,a in SG]
q=sys.argv[1].split(',') if len(sys.argv)>1 else ['lm','chaz','rilley','urso','dom-miolo']
if 'lm' in q:folha('lm',P1(1)+[[('abertura: arma na mao','idle-arma',None),('guarda','abertura-guarda',None)],[('abertura: recarrega','abertura-recarrega',None)],[('mira','mira',None),('abaixa','abaixa',None)],[('atira','atira',None)],[('recarrega','recarrega',None)]],'folha_lm',240,2800)
for c in('chaz','rilley'):
    if c in q:folha(c,P1(),'folha_'+c,250)
if 'urso' in q:folha('urso',P1()+[[('baleado -> caido (fica respirando)','baleado',None),('caido','baleado-hold',None)]],'folha_urso',250,3000)
if 'dom-miolo' in q:folha('dom-miolo',P1()+[[(f'voz roubada {v}: {p}',a,v) for p,a in SG[k:k+2]] for v in('chaz','rilley','lm','urso') for k in(0,2)],'folha_dom-miolo',260,3000)
