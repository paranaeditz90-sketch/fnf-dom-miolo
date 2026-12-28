# Gosma com glitch (estilo Pibby): forma quadrada, movimento viscoso, colagem escondida vista por janelinhas.
# Tudo em unidades de 2 px (U) da folha. Sementes fixas: o mesmo desenho sai sempre igual.
import numpy as np
from scipy import ndimage as nd
U=2
def _h(*a):
    v=0x9E3779B9
    for q in a: v=((v^(int(q)*0x85EBCA6B&0xffffffff))*0xC2B2AE35)&0xffffffff; v^=v>>15
    return v/4294967296.
def ruido1(s,seed,per=None):                                   # ruido suave 1D
    i=np.floor(s).astype(int); f=s-i; f=f*f*(3-2*f)
    a=np.array([_h(seed,k) for k in i]); b=np.array([_h(seed,k+1) for k in i]); return a+(b-a)*f
def ruido2(x,y,seed):
    x=np.asarray(x,float);y=np.asarray(y,float);g=np.random.default_rng(seed).random((64,64));i=np.floor(x).astype(int);j=np.floor(y).astype(int);u=x-i;v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);i&=63;j&=63;i2=(i+1)&63;j2=(j+1)&63
    return (g[j,i]*(1-u)+g[j,i2]*u)*(1-v)+(g[j2,i]*(1-u)+g[j2,i2]*u)*v
def segmentos(n,seed,ws):
    r=np.random.default_rng(seed);o=[];x=0
    while x<n: w=int(r.choice(ws));o.append((x,min(n,x+w)));x+=w
    return o
def _med(a,k=U):
    h,w=a.shape[0]//k*k,a.shape[1]//k*k;return a[:h,:w].reshape(h//k,k,w//k,k).mean((1,3))
def amplia(m,k,sh):
    r=np.zeros(sh,m.dtype);q=np.repeat(np.repeat(m,k,0),k,1);r[:q.shape[0],:q.shape[1]]=q[:sh[0],:sh[1]];return r
FUNDO=np.array([(9,8,13),(15,10,21),(7,14,17),(13,11,13),(5,5,8)],np.uint8)
def tinta(sh,colagem,seed,modo=None,dens=1.,desl=(0,0),esp=0,ris=1.):  # cor da gosma: quase preto + janelinhas para a colagem
    H,W=sh;r=np.random.default_rng(seed*7919+13);D=np.zeros((H,W,3),np.uint8)+FUNDO[0]
    for _ in range(H*W//2600): x,y=r.integers(0,W),r.integers(0,H);D[y//U*U:y//U*U+U*int(r.integers(2,9)),x//U*U:x//U*U+U*int(r.integers(3,16))]=FUNDO[r.integers(0,5)]
    c=colagem
    if esp&1:c=c[:,::-1]
    if esp&2:c=c[::-1]
    T=c.shape[0];iy=(np.arange(H)+desl[1])%T;ix=(np.arange(W)+desl[0])%T;fundo=c[iy][:,ix]
    modo=seed%3 if modo is None else modo;mw,mh=[(4,2),(6,3),(10,4)][modo];J=np.zeros((H,W),bool);alvo=.285*dens;n=int(H*W*alvo/(mw*mh*U*U*.92))
    X=r.integers(0,W//U,n);Y=r.integers(0,H//U,n);w=np.maximum(1,(mw*(.35+1.3*r.random(n))).round().astype(int));h=np.maximum(1,(mh*(.4+1.2*r.random(n))).round().astype(int))
    den=ruido2(X/22.,Y/22.,seed//4+5);ok=r.random(n)<np.clip(.25+1.5*den,0,1)
    for a,b,p,q in zip(X[ok]*U,Y[ok]*U,w[ok]*U,h[ok]*U): J[max(0,b-U):b+q+U,max(0,a-U):a+p+U]=False;J[b:b+q,a:a+p]=True
    n2=int(H*W/3000*ris);X=r.integers(0,W//U,n2)*U;Y=r.integers(0,H//U,n2)*U                 # tracinhos horizontais claros
    D[J]=fundo[J]
    for a,b,l,k in zip(X,Y,r.integers(3,11,n2)*U,r.random(n2)): D[b:b+U,a:a+l]=(226,228,232) if k<.4 else (120,118,128)
    return D,J
def infecta(C,I,F,Vz,Gr,colagem,q=0,n=24,seed=1,forca=1.,S=None,chao=None,dens=1.,seco=False,cabeca=None,ris=1.,seg=1,alcance=15):
    """C rgba limpo; I,F,Vz,S alfa 0..1. q = desenho atual, n = desenhos do ciclo (emenda sem estalo)."""
    H,W=C.shape[:2];A=C[...,3]/255.;fi=2*np.pi*q/n
    Mu=_med(A);Iu=_med(I);h,w=Mu.shape;any_=Mu>.02;corpo=Mu>.5
    Iw=np.maximum(Iu,1.25*nd.gaussian_filter(Iu,alcance));lim=.50;solido=(Iu>lim)&any_
    Su=None
    if S is not None: Su=_med(S)>.35
    # ---- buracos de tijolo: pequenos longe da gosma, grandes e emendados perto
    bur=np.zeros_like(solido);r=np.random.default_rng(seed*31+7);y=0;bi=0
    while y<h:
        bh=int(r.choice([3,4,4,5,6]));x=-int(r.integers(0,6))
        while x<w:
            bw=int(r.choice([4,5,6,7,8,10]));a=r.random();b=r.random();cy=min(h-1,y+bh//2);cx=min(w-1,max(0,x+bw//2));v=Iw[cy,cx];bi+=1
            if .055<v<lim+.1 and Mu[cy,cx]>.6:
                s=(v-.055)/(lim-.055);s=min(1,s+.10*np.sin(fi*(1+(bi%2))+6.28*b))                     # respira devagar, em ciclo
                if a<.30+.72*s and s>.03:
                    ww=max(2,int(round(bw*(.38+.72*s))));hh=max(1,int(round(bh*(.42+.66*s))));xx=x+int((bw-ww)*b);bur[max(0,y):y+hh,max(0,xx):max(0,xx+ww)]=True
            x+=bw
        y+=bh
    bur&=corpo&~solido
    # ---- grupos: onde a borda ferve
    ys,xs=np.mgrid[0:h,0:w];env=np.clip(_med(Gr)*1.15,0,1)*(.72+.28*np.clip((ruido2(xs/9.,ys/9.,seed*3+1)-.3)/.3,0,1));env=env*forca
    g0=solido.copy()
    if Su is not None: g0|=Su;env=np.maximum(env,nd.maximum_filter(Su,9)*(.12+.62*np.clip((ruido2(xs/13.,ys/13.,seed*3+9)-.42)/.22,0,1)))
    livre=~(any_|(Su if Su is not None else False))
    bl=nd.gaussian_filter((~livre).astype(float),3.5);gy,gx=np.gradient(bl);m=np.hypot(gx,gy)+1e-6;ny,nx=-gy/m,-gx/m   # normal para fora
    ext=np.zeros_like(solido);pele=np.zeros_like(solido)
    onda=lambda s,k,f:.5+.5*np.sin(s*k-fi*f+seed)
    # quantiza a borda dos grupos (degrau vivo no lugar do contorno liso)
    b4=nd.binary_dilation(g0,iterations=1)&(env>.25);k=2;q4=_med((g0&(env>.25)).astype(float),k)>.3;pele|=amplia(q4,k,g0.shape)&nd.binary_dilation(g0,iterations=2)
    # borda de CIMA: horizonte de predios / BAIXO: penduradas + pingos
    top=g0&np.vstack([np.ones((1,w),bool),livre[:-1]]);bot=g0&np.vstack([livre[1:],np.ones((1,w),bool)])
    lch=h if chao is None else chao//U
    for si,(x0,x1) in enumerate(segmentos(w,seed*5+2,[2,2,3,4,4,5,6,8])):
        xm=(x0+x1)//2;r1,r2,r3,r4=_h(seed,si,1),_h(seed,si,2),_h(seed,si,3),_h(seed,si,4);jit=_h(seed,si,q//2 if n>=12 else q,9)
        for sinal,E in((-1,top),(1,bot)):
            yy=np.nonzero(E[:,x0:x1].any(1))[0]
            if not len(yy):continue
            gr=np.split(yy,np.nonzero(np.diff(yy)>10)[0]+1)
            for g in gr:
                y0=int(g.min() if sinal<0 else g.max());e=env[y0,xm]*np.clip((sinal*ny[y0,xm]-.30)/.35,0,1)
                if e<.12:continue
                lg=x1-x0
                if sinal<0:                                                                        # predio: altura = onda viscosa + altura propria da coluna; alguns finos e altos
                    al=e*(3+24*(.35+.65*onda(xm,.13,1))*(.25+.95*r1)*(1 if si%2 else .30)+3*jit)
                    a,b=x0,x1
                    if r2>.72: al+=e*(8+22*r3)*(.35+.65*onda(xm,.45,1+si%2));b=x0+(1 if r4>.88 else 2)
                    al=int(round(al/2)*2)
                    if al<1:continue
                    ext[max(0,y0-al):y0+4,a:b]=True
                    if b<x1: ext[max(0,y0-int(al*.3)//2*2):y0+4,x0:x1]=True
                else:
                    if y0>=lch-6: continue
                    al=int(round(e*(2+15*(.3+.7*onda(xm,.19,1))*(.2+.9*r1)*(1 if si%2 else .3)+3*jit*r2)));fim=min(lch,y0+al)
                    ext[y0-3:fim,x0:(x1 if r3>.4 or lg<3 else x1-1)]=True
                    if r4>.34:                                                                     # pingo viscoso: estica, afina, solta um bloquinho e volta
                        f=(q/n*(1+si%2 if n>=16 else 1)*max(1,round(n/24))+r2*7)%1;L=e*(14+42*r3)
                        if f<.55: c=(f/.55)**1.4;l=L*(.12+.88*c);lw=max(1,round(lg*(1-.7*c)))
                        else: c=min(1,(f-.55)/.22);l=L*(.12+.88*(1-c)**2);lw=max(1,round(lg*(.3+.7*c)))
                        xa=x0+(lg-lw)//2;ext[y0-3:min(lch,y0+int(l)),xa:xa+lw]=True
                        ext[y0-3:min(lch,y0+int(l*.4)),x0:x1]=True
                        if f>=.55:
                            z=(f-.55)/.45;yb=int(y0+L+80*z*z)
                            if yb<lch-2: ext[yb:yb+max(2,int(4-2*z)),xa:xa+2]=True
    # LADOS: degraus e lascas horizontais
    esq=g0&np.hstack([np.ones((h,1),bool),livre[:,:-1]]);dir_=g0&np.hstack([livre[:,1:],np.ones((h,1),bool)])
    for si,(y0,y1) in enumerate(segmentos(h,seed*5+3,[1,2,2,3,3,4,5,6])):
        ym=(y0+y1)//2;r1,r2,r3=_h(seed,si,11),_h(seed,si,12),_h(seed,si,13);jit=_h(seed,si,q//2 if n>=12 else q,19)
        for sinal,E in((-1,esq),(1,dir_)):
            xx=np.nonzero(E[y0:y1].any(0))[0]
            if not len(xx):continue
            for g in np.split(xx,np.nonzero(np.diff(xx)>8)[0]+1):
                x0=int(g.min() if sinal<0 else g.max());e=env[ym,x0]*np.clip((sinal*nx[ym,x0]-.30)/.35,0,1)
                if e<.12:continue
                al=e*(2+10*(.3+.7*onda(ym,.21,1))*(.3+.9*r1)*(1 if si%2 else .4)+4*jit*r2)
                a,b=y0,y1
                if r2>.88: al+=e*(8+14*r3)*(.4+.6*onda(ym,.4,1+si%2));b=min(y1,y0+2)
                al=int(round(al))
                if al<1:continue
                if sinal<0: ext[a:b,max(0,x0-al):x0+3]=True
                else: ext[a:b,x0-2:x0+al+1]=True
    if chao is not None: ext[lch:]=False;pele[lch:]=False
    # ---- blocos soltos e riscos em volta dos grupos
    solto=np.zeros_like(solido)
    if not seco:
        cand=np.argwhere(nd.binary_dilation(ext,iterations=9)&~nd.binary_dilation(ext|(~livre),iterations=3)&livre);rr=np.random.default_rng(seed*97+q*11+3)
        if len(cand):
            for j in rr.integers(0,len(cand),max(3,int(ext.sum()/170))):
                y,x=cand[j]
                if y>=lch-3:continue
                if rr.random()<.45: solto[y:y+1,x:x+int(rr.integers(3,10))]=True
                else: s=int(rr.integers(1,4));solto[y:y+s,x:x+s+int(rr.integers(0,3))]=True
        solto&=livre
    # ---- pinta
    qc=(q*2+2)//3 if n>=24 else (q+1)//seg%max(1,n//seg);im=q//6 if n>=12 else min(q//4,max(0,n//4-1));desl=(61*im+3*q,37*im+2*q)   # colagem quase parada atras; as janelinhas e que trocam
    D,J=tinta((H,W),colagem,seed*1000+qc,dens=dens,esp=im%4,desl=desl,ris=ris)
    up=lambda m_:amplia(m_,U,(H,W));SO=up(solido);BU=up(bur);EX=up(ext|pele);SL=up(solto);out=C.copy()
    gos=SO|BU
    out[gos,:3]=D[gos]
    if Su is not None: EX|=up(Su)
    out[EX,:3]=D[EX];out[EX,3]=255
    out[SL,:3]=D[SL];out[SL,3]=255
    # borda da gosma sempre preta: a silhueta segura
    tudo=EX|(SO&(A>.5));miolo_=nd.binary_erosion(tudo|(A>.5),iterations=U);bd=tudo&~miolo_;out[bd,:3]=FUNDO[0]
    # vazio da rachadura: mesma colagem, mais densa
    v=Vz>.5
    if v.any(): D2,_=tinta((H,W),colagem,seed*1000+qc+501,dens=dens*1.35,esp=im%4,desl=(200+desl[0],90+desl[1]));k=v&~EX;out[k,:3]=D2[k]
    # o claro ESCORRE em faixas verticais dentro da gosma (rosto)
    if cabeca is not None:
        y0c,y1c,x0c,x1c=[int(v/U) for v in cabeca]
        for si,(a,b) in enumerate(segmentos(w,seed*5+4,[1,2,2,3,3,4,5])):
            if b<=x0c or a>=x1c or _h(seed,si,31)<.42:continue
            col=(Iu[y0c:y1c,a:b].mean(1)<.40)&corpo[y0c:y1c,a:b].all(1)
            z=np.nonzero(col[:-1]&~col[1:])[0]
            for z0 in z[:2]:
                yb=y0c+z0
                if Iu[min(h-1,yb+4),a]<.35:continue
                L=int(5+(8+30*_h(seed,si,32))*(.55+.45*np.sin(fi+si*1.7)));cor=C[max(0,yb*U-3),a*U:b*U,:3]
                for k in range(L*U):
                    yy=yb*U+k
                    if yy<H:
                        m_=(A[yy,a*U:b*U]>.9)&~EX[yy,a*U:b*U]&gos[yy,a*U:b*U]
                        if (k//U)%(7+si%5)!=5: out[yy,a*U:b*U][m_,:3]=cor[m_]
    # tracos do rosto boiam por cima, em negativo
    f=(F*(gos&~(EX&~(A>.5))))[...,None];out[...,:3]=np.where(f>0,out[...,:3]*(1-f)+np.array([247,236,200])*f,out[...,:3]).astype(np.uint8)
    out[out[...,3]==0]=0
    return out,dict(gosma=gos|EX|SL|v,limpo=(A>.5)&~(gos|EX|SL|v))
