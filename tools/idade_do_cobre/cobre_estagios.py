# padrao das pecas novas da Idade do Cobre: estagios por rampa (grelha + bloco GM do estagio) e cera padrao
import sys, numpy as np
sys.path.insert(0,'tools'); from gm_tools import *
def ref2(s):
    g=abrir(caminho('block/'+s+'copper_grate')); b=abrir(caminho('block/'+(s+'copper' if s else 'copper_block')))
    return oklab(np.concatenate([g[opaco(g)][:,:3], b.reshape(-1,4)[:,:3]]))
ordena=lambda l: l[np.argsort(l[:,0])]
R0=ordena(ref2('')); Rw=ref2('weathered_')
RE=ordena(ref2('exposed_')); RO=ordena(ref2('oxidized_')); CW=ordena(Rw[Rw[:,1]>0.01]); VW=ordena(Rw[Rw[:,1]<-0.01])
def leva(R,q): t=np.linspace(0,1,len(R)); return np.stack([np.interp(q,t,R[:,k]) for k in range(3)],-1)
def estagios(base, patina):
    M=opaco(base); q=np.interp(oklab(base[...,:3])[...,0],R0[:,0],np.linspace(0,1,len(R0)))
    def pinta(l): o=base.copy(); o[...,:3]=np.where(M[...,None],rgb(l),base[...,:3]); return o
    w=leva(CW,q); p=patina&M; w[p]=leva(VW,q)[p]
    return [base,pinta(leva(RE,q)),pinta(w),pinta(leva(RO,q))]
def patina_juntas(M,pes,seed=7):
    yy,xx=np.mgrid[0:16,0:16]; rng=np.random.default_rng(seed)
    viz=sum(np.roll(M,s,a) for s in (1,-1) for a in (0,1))
    p=M&(viz>=3)&(rng.random((16,16))<0.55); p|=M&(yy>=13)&np.isin(xx,pes)&(rng.random((16,16))<0.7)
    return p
def gauss(a,sg=2):
    r=int(3*sg); k=np.exp(-np.arange(-r,r+1)**2/(2*sg*sg)); k/=k.sum()
    for ax in (0,1): a=sum(w*np.roll(a,i,ax) for i,w in zip(range(-r,r+1),k))
    return a
PARES=[('copper_block','waxed_copper_block'),('exposed_copper','waxed_exposed_copper'),('weathered_copper','waxed_weathered_copper'),('oxidized_copper','waxed_oxidized_copper')]
def cera(est):
    out=[]
    for a,(n,w),f in zip(est,PARES,(0.4,0.7,0.7,0.7)):
        A=oklab(abrir(caminho('block/'+n))[...,:3]); B=oklab(abrir(caminho('block/'+w))[...,:3])
        CA=np.hypot(A[...,1],A[...,2]); CB=np.hypot(B[...,1],B[...,2])
        dL=gauss(B[...,0]-A[...,0]); kC=gauss(CB/np.maximum(CA,1e-4))
        X=oklab(a[...,:3]); X[...,0]+=f*dL; X[...,1:]*=(1+f*(kC-1))[...,None]
        o=a.copy(); M=opaco(a); o[...,:3]=np.where(M[...,None],rgb(X),a[...,:3]); out.append(o)
    return out
