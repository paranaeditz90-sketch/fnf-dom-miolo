# empacota desenhos em folha Sparrow (PNG + XML) com recorte, quadros iguais compartilhados, e confere tudo relendo do disco
import numpy as np,re,json,os,xml.etree.ElementTree as ET
from PIL import Image
def _coloca(rs,L,HM):                                               # MaxRects (menor lado curto)
    liv=[(0,0,L,HM)];pos={};ord_=sorted(range(len(rs)),key=lambda i:(-max(rs[i]),-rs[i][0]*rs[i][1]))
    for i in ord_:
        w,h=rs[i];m=None
        for x,y,a,b in liv:
            if w<=a and h<=b:
                s=(y+h,x)
                if m is None or s<m[0]:m=(s,x,y)
        if m is None:return None
        _,x,y=m;pos[i]=(x,y);n=[]
        for X,Y,a,b in liv:
            if x>=X+a or x+w<=X or y>=Y+b or y+h<=Y:n.append((X,Y,a,b));continue
            if x>X:n.append((X,Y,x-X,b))
            if x+w<X+a:n.append((x+w,Y,X+a-x-w,b))
            if y>Y:n.append((X,Y,a,y-Y))
            if y+h<Y+b:n.append((X,y+h,a,Y+b-y-h))
        n=list(dict.fromkeys(n));liv=[r for r in n if not any(r!=q and r[0]>=q[0] and r[1]>=q[1] and r[0]+r[2]<=q[0]+q[2] and r[1]+r[3]<=q[1]+q[3] for q in n)]
    return pos
def empacota(anims,saida,pad=2,larg=(1024,2048,4096),altm=4096):
    """anims: [(prefixo,[(imagem np RGBA, duracao)])]"""
    cor=[];ch={};seq=[]
    for pf,ds in anims:
        k=0
        for im,d in ds:
            a=im[...,3];ys=np.nonzero(a.any(1))[0];xs=np.nonzero(a.any(0))[0];assert len(ys),pf
            y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1;c=im[y0:y1,x0:x1];key=(c.shape,c.tobytes())
            if key not in ch:ch[key]=len(cor);cor.append(c)
            for _ in range(d):seq.append((f'{pf}{k:04d}',ch[key],-x0,-y0,im.shape[1],im.shape[0]));k+=1
    rs=[(c.shape[1]+pad,c.shape[0]+pad) for c in cor];mel=None
    for L in larg:
        p=_coloca(rs,L-pad,altm-pad)
        if p:
            H=max(p[i][1]+rs[i][1] for i in p)+pad;W=max(p[i][0]+rs[i][0] for i in p)+pad;W=(W+3)//4*4;H=(H+3)//4*4
            if mel is None or max(W,H)<max(mel[0],mel[1]):mel=(W,H,p)
    assert mel,('nao coube',saida);W,H,p=mel;F=np.zeros((H,W,4),np.uint8)
    for i,c in enumerate(cor):
        x,y=p[i][0]+pad,p[i][1]+pad;F[y:y+c.shape[0],x:x+c.shape[1]]=c
    F[F[...,3]==0]=0;os.makedirs(os.path.dirname(saida),exist_ok=True);Image.fromarray(F).save(saida+'.png',optimize=True);b=os.path.basename(saida)
    with open(saida+'.xml','w') as f:
        f.write(f'<?xml version="1.0" encoding="utf-8"?>\n<TextureAtlas imagePath="{b}.png">\n')
        for n,i,fx,fy,fw,fh in seq:
            x,y=p[i][0]+pad,p[i][1]+pad;h,w=cor[i].shape[:2];f.write(f'\t<SubTexture name="{n}" x="{x}" y="{y}" width="{w}" height="{h}" frameX="{fx}" frameY="{fy}" frameWidth="{fw}" frameHeight="{fh}"/>\n')
        f.write('</TextureAtlas>\n')
    return confere(saida,anims)
def le(saida):
    F=np.array(Image.open(saida+'.png').convert('RGBA'));o={}
    for s in ET.parse(saida+'.xml').getroot():
        q={k:int(v) for k,v in s.attrib.items() if k!='name'};assert q['x']>=0 and q['y']>=0 and q['x']+q['width']<=F.shape[1] and q['y']+q['height']<=F.shape[0],s.attrib
        assert -q['frameX']+q['width']<=q['frameWidth'] and -q['frameY']+q['height']<=q['frameHeight'] and q['frameX']<=0 and q['frameY']<=0
        o[s.attrib['name']]=(F,q)
    return F,o
def quadro(t):
    F,q=t;im=np.zeros((q['frameHeight'],q['frameWidth'],4),np.uint8);im[-q['frameY']:-q['frameY']+q['height'],-q['frameX']:-q['frameX']+q['width']]=F[q['y']:q['y']+q['height'],q['x']:q['x']+q['width']];return im
def confere(saida,anims):
    F,o=le(saida);n=0;assert max(F.shape[:2])<=4096;pf=[a[0] for a in anims]
    for a in pf:assert not any(b!=a and b.startswith(a) for b in pf),('prefixo ambiguo',a)
    for a,ds in anims:
        k=0
        for im,d in ds:
            z=im.copy();z[z[...,3]==0]=0
            for _ in range(d):
                r=quadro(o[f'{a}{k:04d}']);assert (r==z).all(),(a,k);assert r[...,3].any();k+=1;n+=1
        assert f'{a}{k:04d}' not in o
    assert n==len(o);return dict(folha=os.path.basename(saida),px=f'{F.shape[1]}x{F.shape[0]}',quadros=n,MB=round(os.path.getsize(saida+'.png')/1e6,2),ram=round(F.size/1e6,1))
