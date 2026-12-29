"""Probabilidade de vencer do menu de pausa (scripts/modules/miolo-pausa.hxc).
De onde vem: simula milhares de partidas com as regras do mod (vida por acerto e erro, dreno do Miolo com o chao de 0,3, golpes de 0,42), com gente de todo nivel e com ma fase no meio, fotografa a partida
em varios pontos e ajusta uma regressao logistica a "chegou vivo ao fim?". PESO e o resultado; tabela() e o que ainda falta da musica no comeco de cada compasso.
Os jogadores simulados sao suposicao nossa; as regras sao as do jogo. Conferir ou refazer: python3 chance.py CHART.json  (imprime previsto -> real)"""
import json,sys,numpy as np
BAR=60000/170*4;DR=dict(easy=.006,normal=.0095,hard=.0145);EP=[(28,32),(36,40),(80,84),(96,104)]   # os mesmos numeros de scripts/songs/reasoning.hxc
PESO=[0.0181, -0.57, 0.5035, 3.9243, -1.2861, 0.2689, -0.0735, 0.2752, -0.5095, -1.1459, 0.05]
rng=np.random.default_rng(1)
def eventos(C,d):                                                          # (tipo, compasso, valor): m = nota do Miolo, p = nota de quem joga, g = tiro, x = desvio
    e=[]
    for n in sorted(C['notes'][d],key=lambda n:n['t']):
        b=n['t']/BAR;k=n.get('k') or ''
        if n['d']>=4:e.append(('m',b,DR[d]*(1.2 if any(a<=b<c for a,c in EP) else 1)))
        elif k=='tiro':continue
        else:e.append(('g' if k.startswith('atira') else 'x' if k.startswith('desvia') else 'p',b,.12*n.get('l',0)/1000))
    return e
def tabela(C):
    r={}
    for d in C['notes']:
        ev=eventos(C,d);r[d]=[]
        for b in range(110):
            f=[e for e in ev if e[1]>=b];r[d]+=[sum(e[0]!='m' for e in f),round(sum(e[2] for e in f if e[0]=='m'),3),round(sum(e[2] for e in f if e[0]!='m'),3),sum(e[0]=='x' for e in f)]
    return r
def roda(C,d,N=24000):
    ev=eventos(C,d);n=len(ev)
    h=np.clip(1-rng.gamma(1.6,.055,N),.35,.998);s=rng.uniform(.25,.95,N);cai=rng.uniform(.001,.015,N);volta=1/rng.uniform(5,18,N);pior=rng.uniform(.35,.8,N)
    v=np.ones(N);vivo=np.ones(N,bool);ruim=np.zeros(N,bool);q=np.full(N,.018);cur=np.full(N,.018)
    np_=np.array([1. if e[0]!='m' else 0 for e in ev]);rest=np.cumsum(np_[::-1])[::-1];dre=np.array([e[2] if e[0]=='m' else 0 for e in ev]);rd=np.cumsum(dre[::-1])[::-1];seg=np.array([e[2] if e[0]!='m' else 0 for e in ev]);rs=np.cumsum(seg[::-1])[::-1];xs=np.array([1. if e[0]=='x' else 0 for e in ev]);rx=np.cumsum(xs[::-1])[::-1]
    X=[];ix=[];nt=0
    foto=set(np.linspace(0,n-6,34).astype(int))
    for i,(t,b,a) in enumerate(ev):
        if i in foto:
            Q=(q*0+ (S+.018*14)/(nt+14)) if nt else q
            X.append(np.stack([v,cur,Q,np.full(N,rest[i]),np.full(N,rd[i]),np.full(N,rs[i]),np.full(N,rx[i]),np.full(N,b)],1));ix.append(vivo.copy())
        if t=='m':v=np.where(v>.3,np.maximum(.3,v-a),v);continue
        muda=rng.random(N);ruim=np.where(ruim,muda>volta,muda<cai);ac=rng.random(N)<np.where(ruim,h*pior,h);r=rng.random(N)
        g=np.where(r<s*.35,.04,np.where(r<s,.03,np.where(r<s+(1-s)*.8,.015,0.)))
        dv=np.where(ac,g+a+(.06 if t in'gx'and t=='g' else 0),-.08-(.42 if t=='x' else 0))
        val=np.where(ac,g,-.08)
        S=(0 if nt==0 else S)+val;nt+=1;cur=cur+(val-cur)/12
        v=np.minimum(2,v+dv);vivo&=v>0;v=np.where(vivo,v,0)
    return np.concatenate([x[k] for x,k in zip(X,ix)]),np.concatenate([vivo[k] for k in ix]),h,vivo
def feats(X):
    v,cur,Q,n,rd,rs,rx,b=X.T;m=.45*cur+.55*Q
    n=np.maximum(n,1);sg=.045*np.sqrt(n+4);net=m*n+rs*.9-rd-rx*.03
    z=(v+net)/sg
    folga=v/ .08/np.sqrt(4+.12*n)
    return np.stack([np.ones(len(v)),v,np.sqrt(v),m*50,cur*50,np.clip(z,-6,6),np.clip(net,-4,4),folga,np.sqrt(n)/10,m*50*np.sqrt(n)/10,(rd/n)*50],1)
def ajusta(F,y,it=25,l=1.):
    w=np.zeros(F.shape[1])
    for _ in range(it):
        p=1/(1+np.exp(-np.clip(F@w,-30,30)));g=F.T@(y-p)-l*w;H=(F*(p*(1-p))[:,None]).T@F+l*np.eye(len(w));w+=np.linalg.solve(H,g)
    return w
if __name__=='__main__':
    C=json.load(open(sys.argv[1]));XX=[];YY=[]
    for d in DR:
        X,y,h,vv=roda(C,d);XX.append(X);YY.append(y);print(d,'vence no total %.2f'%vv.mean(),{f'{a:.2f}+':round(float(vv[(h>=a)&(h<a+w)].mean()),2) for a,w in((.99,.02),(.96,.03),(.92,.04),(.88,.04),(.8,.08),(.6,.2))})
    F=np.concatenate([feats(X) for X in XX]);y=np.concatenate(YY).astype(float);k=rng.random(len(y))<.5
    w=ajusta(F[k],y[k]);p=1/(1+np.exp(-F@w));t=~k
    print('pesos',np.round(w,3).tolist());o=np.argsort(p[t]);r=np.empty(t.sum());r[o]=np.arange(t.sum());Y=y[t]>0;print('AUC %.3f brier %.3f'%((r[Y].mean()-(Y.sum()-1)/2)/(~Y).sum(),((p[t]-y[t])**2).mean()))
    for i,(d,X,yy) in enumerate(zip(DR,XX,YY)):
        P=1/(1+np.exp(-feats(X)@w));print(d,'previsto->real',[(round(float(P[(P>=a)&(P<a+.1)].mean()),2),round(float(yy[(P>=a)&(P<a+.1)].mean()),2)) for a in np.arange(0,1,.1) if ((P>=a)&(P<a+.1)).sum()>300])
    S=lambda v,cur,Q,n,rd,rs,rx,b:round(100/(1+np.exp(-(feats(np.array([[v,cur,Q,n,rd,rs,rx,b]],float))@w)[0])))
    # hard: 361 notas de quem joga, dreno 6.9; meio = metade
    evh=eventos(C,'hard');n0=sum(e[0]!='m' for e in evh);d0=sum(e[2] for e in evh if e[0]=='m');s0=sum(e[2] for e in evh if e[0]!='m');print('hard total notas',n0,'dreno %.2f seg %.2f'%(d0,s0))
    for nome,a in(('comeco',(1,.018,.018,n0,d0,s0,7,8)),('meio, perfeito, vida cheia',(2,.033,.032,n0*.5,d0*.5,s0*.5,5,54)),('meio, bom, vida .8',(.8,.02,.02,n0*.5,d0*.5,s0*.5,5,54)),('meio, bom, no chao .3',(.3,.02,.02,n0*.5,d0*.5,s0*.5,5,54)),('meio, errou 3 agora, .3',(.3,-.005,.015,n0*.5,d0*.5,s0*.5,5,54)),('meio, desandou, .16',(.16,-.03,.005,n0*.5,d0*.5,s0*.5,5,54)),('fim, bom, .3',(.3,.02,.02,20,.4,.1,0,103)),('fim, cheio',(1.9,.02,.02,20,.4,.1,0,103)),('fim, mal, .1',(.1,-.03,.0,30,.5,.1,0,102))):print('  ',nome,S(*a),'%')
