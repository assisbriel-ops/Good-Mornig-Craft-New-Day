import sys;sys.path.insert(0,'tools')
from gm_tools import *
from gm_tools import _f
import numpy as np
from PIL import Image, ImageDraw
F=np.load('/mnt/project-files/cinabrio-familia/rampa-final.npy'); ramp=F[:9]; rej=F[9]
a=abrir('experimentos/laboratorio_tijolos/assets/minecraft/textures/block/laboratorio/11_amethyst_bricks.png')
l,c,h=lch(a); mort=l<0.375
def pela_L(Lmap,cols):
    rl=oklab(np.concatenate([cols,np.full((len(cols),1),255.)],1)); rl=rl[np.argsort(rl[:,0])]
    L=np.clip(Lmap,rl[0,0],rl[-1,0])
    return rgb(np.stack([L,np.interp(L,rl[:,0],rl[:,1]),np.interp(L,rl[:,0],rl[:,2])],-1))
def sem_iguais(a,seed=1):
    rng=np.random.default_rng(seed); a=a.copy()
    for _ in range(8):
        q=np.rint(a[...,:3]).astype(int); eq=np.zeros(a.shape[:2],bool)
        eq[:,1:]|=(q[:,1:]==q[:,:-1]).all(-1); eq[1:]|=(q[1:]==q[:-1]).all(-1)
        if not eq.any(): break
        lab=oklab(a); lab[eq,0]+=rng.choice([-1,1],eq.sum())*0.008; a[...,:3]=np.where(eq[...,None],rgb(lab),a[...,:3])
    return a
brilho=de_hex(['#ED9393','#F5B4B4'])        # icone de regeneracao GM
rej_frio=de_hex(['#572F3A'])[0]             # pele do hoglin GM
def monta(cols,rj,mortar_var=True):
    out=a.copy(); out[...,:3]=pela_L(l,cols)
    lab=oklab(np.array([[list(rj)+[255]]],float))[0,0]
    ml=lab[0]+(l-np.median(l[mort]))*1.0
    mm=np.stack([ml,np.full_like(ml,lab[1]),np.full_like(ml,lab[2])],-1)
    out[...,:3]=np.where(mort[...,None],rgb(mm),out[...,:3]); return sem_iguais(out)
ops=[('brilho no topo',monta(np.concatenate([ramp,brilho]),rej),'claros do ícone de regeneração'),
     ('rejunte frio',monta(ramp,rej_frio),'rejunte da pele do hoglin'),
     ('os dois',monta(np.concatenate([ramp,brilho]),rej_frio),'regeneração + hoglin')]
antes=abrir('/tmp/cin/tij_45.png')
for i,(n,b,_) in enumerate(ops): salvar(b,f'/mnt/project-files/cinabrio-familia/tijolos45-r1-{i+1}.png'); print(n,medir(b))
im=Image.new('RGB',(4*250+20,420),(90,110,80)); d=ImageDraw.Draw(im)
tod=[('antes','sem brilho','',antes)]+[(str(i+1),n,f,b) for i,(n,b,f) in enumerate(ops)]
for i,(r,n,f,b) in enumerate(tod):
    x=10+i*250
    d.text((x,4),r,fill='white',font=_f(32)); d.text((x,44),n,fill=(235,235,220),font=_f(15)); d.text((x,64),f,fill=(235,235,220),font=_f(11))
    im.paste(mosaico(b,1,10).convert('RGB'),(x,84)); im.paste(mosaico(b,3,3).convert('RGB'),(x,254))
im.crop((0,0,1020,404)).save('/mnt/project-files/cinabrio-familia/tijolos45-brilho-rodada1.png')
