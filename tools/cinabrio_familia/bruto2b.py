import sys;sys.path.insert(0,'tools')
from gm_tools import *
from gm_tools import _f
import numpy as np
from PIL import Image, ImageDraw
R=np.load('/mnt/project-files/cinabrio-familia/rampa-aprovada.npy')
RL=oklab(np.concatenate([R[:9],np.full((9,1),255.)],1)); RL=RL[np.argsort(RL[:,0])]
N=16; Y,X=np.mgrid[0:N,0:N]
def pinta(v):
    t=np.clip(v,0,1)*8; i=np.clip(t.astype(int),0,7); f=(t-i)[...,None]
    lab=RL[i]*(1-f)+RL[i+1]*f; a=np.zeros((N,N,4)); a[...,:3]=rgb(lab); a[...,3]=255; return a
def sem_iguais(a,seed=1):
    rng=np.random.default_rng(seed); a=a.copy()
    for _ in range(8):
        q=np.rint(a[...,:3]).astype(int); eq=np.zeros(a.shape[:2],bool)
        eq[:,1:]|=(q[:,1:]==q[:,:-1]).all(-1); eq[1:]|=(q[1:]==q[:-1]).all(-1)
        eq[:,0]|=(q[:,0]==q[:,-1]).all(-1); eq[0]|=(q[0]==q[-1]).all(-1)
        if not eq.any(): break
        lab=oklab(a); lab[eq,0]+=rng.choice([-1,1],eq.sum())*0.008; a[...,:3]=np.where(eq[...,None],rgb(lab),a[...,:3])
    return a
def grao(seed,amp,dirc='h'):
    rng=np.random.default_rng(seed); g=np.zeros((N,N))
    for _ in range(70):
        y,x=rng.integers(0,N,2); s=rng.normal(0,amp)
        if dirc=='h': g[y,x]+=s; g[y,(x+1)%N]+=s
        else: g[y,x]+=s; g[(y+1)%N,(x+1)%N]+=s
    return g
def dist_toro(ax,ay,bx,by):
    dx=np.abs(ax-bx); dy=np.abs(ay-by); dx=np.minimum(dx,N-dx); dy=np.minimum(dy,N-dy); return dx,dy

# 1 cristais romboedricos encaixados (inspirado na ametista)
rng=np.random.default_rng(7)
S=np.array([[2,3],[8,1],[13,4],[5,8],[11,9],[1,13],[7,14],[14,13],[9.5,5.5]])+rng.uniform(-.4,.4,(9,2))
base=np.array([.55,.42,.62,.5,.58,.46,.6,.4,.68])
D=np.stack([np.hypot(*dist_toro(X,Y,sx,sy)) for sx,sy in S]); idx=D.argmin(0)
v=base[idx].copy()
for k,(sx,sy) in enumerate(S):
    m=idx==k; dx=((X-sx+8)%16)-8; dy=((Y-sy+8)%16)-8
    ang=np.arctan2(dy,dx)
    face=np.where((dx+dy)<0,.12,np.where(dx>dy,-.02,-.10))   # face de cima-esq clara, de baixo escura
    v[m]+=face[m]
# borda: 1px escuro embaixo/direita, 1px claro em cima/esquerda
dn=np.roll(idx,-1,0)!=idx; rt=np.roll(idx,-1,1)!=idx; up=np.roll(idx,1,0)!=idx; lf=np.roll(idx,1,1)!=idx
v[dn|rt]-=.16; v[(up|lf)&~(dn|rt)]+=.08
o1=v+grao(1,.03)

# 2 estratos ondulados (sedimento): faixas de espessura desigual + lentes
lim=[0,3,5.5,9,11,14]; vals=[.62,.45,.70,.52,.38,.58]
amp1=[1.2,.6,1.4,.8,1.1,.5];amp2=[.4,.9,.3,.7,.5,.8]
off=lambda x,k: amp1[k]*np.sin(2*np.pi*x/16+k*2.1)+amp2[k]*np.sin(4*np.pi*x/16+k*1.7)
band=np.zeros((N,N),int)
for k,l in enumerate(lim): band[Y>=l+off(X,k)]=k
v=np.array(vals)[band]
# linha fina de topo de cada estrato (luz) e base (sombra)
v[np.roll(band,1,0)!=band]+=.07; v[np.roll(band,-1,0)!=band]-=.09
for cx,cy,rx,ry,dv in [(4,7,3,1,.12),(12,12.5,2.5,.8,.14),(10,2,2,.7,-.1)]:
    dx,dy=dist_toro(X,Y,cx,cy); v[(dx/rx)**2+(dy/ry)**2<=1]+=dv
o2=v+grao(2,.035)

# 3 massa granular com veio claro diagonal
rng=np.random.default_rng(3); v=np.full((N,N),.5)
for _ in range(22):
    cx,cy=rng.uniform(0,16,2); rx,ry=rng.uniform(1,2.6,2); dv=rng.choice([-1,1])*rng.uniform(.06,.14)
    dx,dy=dist_toro(X,Y,cx,cy); v[(dx/rx)**2+(dy/ry)**2<=1]+=dv
cy=(10+2.2*np.sin(2*np.pi*X/16+.6)+1.0*np.sin(6*np.pi*X/16)); dd=((Y-np.round(cy)+8)%16)-8
v[dd==0]=.82; v[dd==1]-=.14; v[dd==-1]+=.06
cy2=(3+1.5*np.sin(4*np.pi*X/16+2)); d2=((Y-np.round(cy2)+8)%16)-8
m2=(d2==0)&(X>3)&(X<11); v[m2]+=.12; v[np.roll(m2,1,0)]-=.06
o3=v+grao(4,.03,'d')

outs=[sem_iguais(pinta(.5+(o-np.median(o))*g)) for o,g in ((o1,1.9),(o2,2.0),(o3,1.8))]
nomes=['cristais encaixados','estratos ondulados','massa com veio']
for i,b in enumerate(outs): salvar(b,f'/mnt/project-files/cinabrio-familia/bruto-r2b-{i+1}.png'); print(nomes[i],medir(b))
st=abrir(caminho('block/stone')); net=abrir(caminho('block/netherite_block')); red=abrir(caminho('block/redstone_block'))
im=Image.new('RGB',(3*330+20,470),(90,110,80)); d=ImageDraw.Draw(im)
for i,b in enumerate(outs):
    x=10+i*330
    d.text((x,4),str(i+1),fill='white',font=_f(38)); d.text((x+40,18),nomes[i],fill=(235,235,220),font=_f(18))
    im.paste(mosaico(b,1,10).convert('RGB'),(x,60)); im.paste(mosaico(b,3,3).convert('RGB'),(x+170,60))
    im.paste(cena([['s','s','s','s'],['c','c','c','n'],['c','c','c','r']],{'c':b,'s':st,'n':net,'r':red},escala=4).convert('RGB'),(x,240))
d.text((10,440),'cena: pedra em cima; netherita e redstone à direita',fill=(235,235,220),font=_f(16))
im.save('/mnt/project-files/cinabrio-familia/bruto-rodada2.png')
