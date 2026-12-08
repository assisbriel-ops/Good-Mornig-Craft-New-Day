import sys;sys.path.insert(0,'tools')
from gm_tools import *
from gm_tools import _f
import numpy as np
from PIL import Image, ImageDraw
P='/mnt/project-files/cinabrio-familia/'
F=np.load(P+'rampa-final.npy'); ramp=F[:9]; brilho=de_hex(['#ED9393','#F5B4B4']); cols=np.concatenate([ramp,brilho])
def pela_L(Lmap,cols):
    rl=oklab(np.concatenate([cols,np.full((len(cols),1),255.)],1)); rl=rl[np.argsort(rl[:,0])]
    L=np.clip(Lmap,rl[0,0],rl[-1,0])
    out=np.zeros(Lmap.shape+(4,)); out[...,:3]=rgb(np.stack([L,np.interp(L,rl[:,0],rl[:,1]),np.interp(L,rl[:,0],rl[:,2])],-1)); out[...,3]=255; return out
def sem_iguais(a,seed=1):
    rng=np.random.default_rng(seed); a=a.copy()
    for _ in range(10):
        q=np.rint(a[...,:3]).astype(int); eq=np.zeros(a.shape[:2],bool)
        eq[:,1:]|=(q[:,1:]==q[:,:-1]).all(-1); eq[1:]|=(q[1:]==q[:-1]).all(-1)
        eq[:,0]|=(q[:,0]==q[:,-1]).all(-1); eq[0]|=(q[0]==q[-1]).all(-1)
        if not eq.any(): break
        lab=oklab(a); lab[eq,0]+=rng.choice([-1,1],eq.sum())*0.006; a[...,:3]=np.where(eq[...,None],rgb(lab),a[...,:3])
    return a
Y,X=np.mgrid[0:16,0:16]
def grao(seed,amp):
    rng=np.random.default_rng(seed); g=np.zeros((16,16))
    for _ in range(60):
        y,x=rng.integers(0,16,2); s=rng.normal(0,amp); g[y,x]+=s; g[y,(x+1)%16]+=s
    return g
aro=(X==0)|(Y==0)|(X==15)|(Y==15); linha=~aro&((X==1)|(Y==1)|(X==14)|(Y==14))
Lm=0.58
def base(miolo):
    L=miolo.copy(); L[aro]=Lm-0.065+grao(9,.006)[aro]; L[linha]=Lm+0.02+grao(8,.004)[linha]; return L
o1=base(Lm+grao(1,.010))
sheen=(14-(X+Y))/28*0.07                          # brilho diagonal: claro em cima-esquerda
o2=base(Lm+sheen+grao(2,.010))
cy=8+2*np.sin(2*np.pi*X/16+.5); veio=np.abs(Y-cy)<0.6
o3=Lm+grao(3,.010); o3[veio]+=.05; o3[np.roll(veio,1,0)&~veio]-=.03; o3=base(o3)
outs=[sem_iguais(pela_L(o,cols)) for o in (o1,o2,o3)]
nomes=['liso','brilho diagonal','veio sutil']
tij=abrir(P+'tijolos45-r1-3.png'); bru=abrir(P+'cinnabar-rampa-final.png'); cz=abrir(P+'cinzelado-r3-1.png')
im=Image.new('RGB',(3*330+20,480),(90,110,80)); d=ImageDraw.Draw(im)
for i,b in enumerate(outs):
    salvar(b,P+f'polido-r1-{i+1}.png'); print(nomes[i],medir(b))
    x=10+i*330
    d.text((x,4),str(i+1),fill='white',font=_f(38)); d.text((x+40,18),nomes[i],fill=(235,235,220),font=_f(17))
    im.paste(mosaico(b,1,10).convert('RGB'),(x,60)); im.paste(mosaico(b,3,3).convert('RGB'),(x+170,60))
    im.paste(cena([['b','b','t','t'],['p','p','c','t'],['p','p','t','t']],{'t':tij,'c':cz,'b':bru,'p':b},escala=4).convert('RGB'),(x,240))
d.text((10,448),'cena: polido embaixo à esquerda, com o bruto em cima, tijolos e cinzelado à direita',fill=(235,235,220),font=_f(15))
im.save(P+'polido-rodada1.png')
