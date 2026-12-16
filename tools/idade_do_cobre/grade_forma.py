import sys, numpy as np
sys.path.insert(0,'tools'); from gm_tools import *
from PIL import Image
OVA=["..XX..",".X..X.","X....X","X....X","X....X","X....X","X....X","X....X",".X..X.","..XX.."]
LONGO=["..XX..",".X..X."]+["X....X"]*12+[".X..X.","..XX.."]
RED=["..XX..",".X..X.","X....X","X....X","X....X","X....X",".X..X.","..XX.."]
def novo(): return np.zeros((16,16),bool), np.full((16,16),0.0)
def barra(m,v,x0,w=2):
    for i in range(w):
        x=(x0+i)%16; m[:,x]=True; v[:,x]=(0.06 if i==0 else -0.07) if w==2 else 0.0
def anel(m,v,pat,ox,oy):
    h=len(pat); w=len(pat[0]); cx=ox+w/2; cy=oy+h/2
    for j,row in enumerate(pat):
        for i,c in enumerate(row):
            if c!='X': continue
            x=(ox+i)%16; y=(oy+j)%16
            nx=(ox+i+.5-cx)/(w/2); ny=(oy+j+.5-cy)/(h/2); n=np.hypot(nx,ny)+1e-6
            m[y,x]=True; v[y,x]=-0.05*(nx+ny)/n/1.2
def forma(pat,offs):
    m,v=novo(); barra(m,v,0,1); barra(m,v,15,1); barra(m,v,7)
    for ox,o in ((1,offs[0]),(9,offs[1])):
        for k in range(16//len(pat)): anel(m,v,pat,ox,o+len(pat)*k)
    return m,v
ref=np.concatenate([abrir(caminho('block/copper_grate'))[opaco(abrir(caminho('block/copper_grate')))], abrir(caminho('block/copper_block')).reshape(-1,4)])
lab=oklab(ref[:,:3]); lab=lab[np.argsort(lab[:,0])]
def pintar(m,v,seed=3):
    rng=np.random.default_rng(seed)
    L=0.60+v+np.repeat(rng.normal(0,0.010,(8,16)),2,0); Lc=np.clip(L,lab[0,0],lab[-1,0])
    out=np.zeros((16,16,4)); out[...,:3]=rgb(np.stack([Lc,np.interp(Lc,lab[:,0],lab[:,1]),np.interp(Lc,lab[:,0],lab[:,2])],-1)); out[...,3]=m*255
    return out
# --- oxidacao (igual a aprovada: opcao 1, patina nas juntas e pe) ---
def ref2(s):
    g=abrir(caminho('block/'+s+'copper_grate')); b=abrir(caminho('block/'+(s+'copper' if s else 'copper_block')))
    return oklab(np.concatenate([g[opaco(g)][:,:3], b.reshape(-1,4)[:,:3]]))
ordena=lambda l: l[np.argsort(l[:,0])]
R0=ordena(ref2('')); Rw=ref2('weathered_')
RE=ordena(ref2('exposed_')); RO=ordena(ref2('oxidized_')); CW=ordena(Rw[Rw[:,1]>0.01]); VW=ordena(Rw[Rw[:,1]<-0.01])
def leva(R,q): t=np.linspace(0,1,len(R)); return np.stack([np.interp(q,t,R[:,k]) for k in range(3)],-1)
def estagios(base):
    M=opaco(base); q=np.interp(oklab(base[...,:3])[...,0],R0[:,0],np.linspace(0,1,len(R0)))
    def pinta(l): o=base.copy(); o[...,:3]=np.where(M[...,None],rgb(l),base[...,:3]); return o
    yy,xx=np.mgrid[0:16,0:16]; rng=np.random.default_rng(7)
    viz=sum(np.roll(M,s,a) for s in (1,-1) for a in (0,1))
    p=M&(viz>=3)&(rng.random((16,16))<0.55); p|=M&(yy>=13)&np.isin(xx,[0,7,8,15])&(rng.random((16,16))<0.7)
    w=leva(CW,q); w[p]=leva(VW,q)[p]
    return [base,pinta(leva(RE,q)),pinta(w),pinta(leva(RO,q))]
tira=lambda L: np.concatenate(L,1)
atual=np.load('/mnt/project-files/idade-do-cobre/grade_oxid.npy')[0]
ops=[estagios(pintar(*forma(RED,(0,0)))), estagios(pintar(*forma(RED,(0,4)))), estagios(pintar(*forma(LONGO,(0,8))))]
np.save('/mnt/project-files/idade-do-cobre/grade_forma.npy',np.stack([tira(o) for o in ops]))
def extra(a):
    W=Image.new('RGBA',(64,40),(150,190,230,255)); st=Image.open(caminho('block/stone_bricks')).convert('RGBA')
    for c in range(4):
        t=Image.fromarray(np.clip(a[:,c*16:c*16+16],0,255).astype(np.uint8),'RGBA')
        W.paste(st,(c*16,24)); W.paste(t,(c*16,0),t); W.paste(t.crop((0,8,16,16)),(c*16,16),t.crop((0,8,16,16)))
    return W.resize((W.width*5,W.height*5),Image.NEAREST)
prancha_revisao(atual,[tira(o) for o in ops],['elos alinhados','elos alternados','elos compridos alternados'],extra=extra,escala=5).save('/mnt/project-files/idade-do-cobre/grade-forma-rodada1.png')
