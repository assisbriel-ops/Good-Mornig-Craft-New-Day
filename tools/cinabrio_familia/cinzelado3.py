import sys;sys.path.insert(0,'tools')
from gm_tools import *
from gm_tools import _f
import numpy as np
from PIL import Image, ImageDraw
P='/mnt/project-files/cinabrio-familia/'
tij=abrir(P+'tijolos45-r1-3.png'); lt=lch(tij)[0]; mort=tij[lt<0.40][:,:3]   # cores reais do rejunte dos tijolos
rng=np.random.default_rng(5)
def sem_iguais(a,seed=1):
    rng=np.random.default_rng(seed); a=a.copy()
    for _ in range(8):
        q=np.rint(a[...,:3]).astype(int); eq=np.zeros(a.shape[:2],bool)
        eq[:,1:]|=(q[:,1:]==q[:,:-1]).all(-1); eq[1:]|=(q[1:]==q[:-1]).all(-1)
        if not eq.any(): break
        lab=oklab(a); lab[eq,0]+=rng.choice([-1,1],eq.sum())*0.008; a[...,:3]=np.where(eq[...,None],rgb(lab),a[...,:3])
    return a
outs=[]
for i in (1,2):
    a=abrir(P+f'cinzelado-r2-{i}.png'); m=np.zeros((16,16),bool); m[15,:]=True; m[:,15]=True
    a[m,:3]=mort[rng.integers(0,len(mort),m.sum())]
    a=sem_iguais(a); outs.append(a); salvar(a,P+f'cinzelado-r3-{i}.png'); print(medir(a))
im=Image.new('RGB',(2*330+20,470),(90,110,80)); d=ImageDraw.Draw(im)
for i,(b,nome) in enumerate(zip(outs,['círculo e cantos','quadrado no quadrado (alternativo)'])):
    x=10+i*330
    d.text((x,4),str(i+1),fill='white',font=_f(38)); d.text((x+40,18),nome,fill=(235,235,220),font=_f(15))
    im.paste(mosaico(b,1,10).convert('RGB'),(x,60))
    im.paste(cena([['t','t','t','t'],['t','c','c','t'],['t','c','c','t']],{'t':tij,'c':b},escala=4).convert('RGB'),(x,240))
d.text((10,440),'cena: no meio dos tijolos aprovados',fill=(235,235,220),font=_f(16))
im.save(P+'cinzelado-rodada3.png')
