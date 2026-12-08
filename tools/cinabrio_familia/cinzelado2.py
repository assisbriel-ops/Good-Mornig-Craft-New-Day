import sys;sys.path.insert(0,'tools')
from gm_tools import *
from gm_tools import _f
import numpy as np
from PIL import Image, ImageDraw
F=np.load('/mnt/project-files/cinabrio-familia/rampa-final.npy'); ramp=F[:9]
brilho=de_hex(['#ED9393','#F5B4B4']); rej=de_hex(['#572F3A'])[0]
cols=np.concatenate([ramp,brilho])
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
TIJ=abrir('/mnt/project-files/cinabrio-familia/tijolos45-r1-3.png')
def receita(a):
    l,c,h=lch(a); buraco=l<0.40; f=l[~buraco]
    # casa a distribuicao de claridade da face com a dos tijolos aprovados (histograma)
    lt,ct,ht=lch(TIJ); ft=np.sort(lt[lt>=0.40])
    rk=np.searchsorted(np.sort(f),l,side='left')/len(f)
    Ln=np.interp(rk,np.linspace(0,1,len(ft)),ft)
    out=a.copy(); out[...,:3]=pela_L(Ln,cols)
    lab=oklab(np.array([[list(rej)+[255]]],float))[0,0]; ml=lab[0]-0.025+(l-np.median(l[buraco]))
    Cr=np.hypot(lab[1],lab[2]); Hr=np.arctan2(lab[2],lab[1])-np.radians(8); lab=[lab[0],Cr*np.cos(Hr),Cr*np.sin(Hr)]
    out[...,:3]=np.where(buraco[...,None],rgb(np.stack([ml,np.full_like(ml,lab[1]),np.full_like(ml,lab[2])],-1)),out[...,:3])
    return sem_iguais(out)
ops=[(29,'círculo e cantos','cobogo_ajustado_1_circulo_e_cantos'),(33,'quadrado no quadrado (alternativo)','cobogo_referencia_1_quadrado_no_quadrado')]
tij=abrir('/mnt/project-files/cinabrio-familia/tijolos45-r1-3.png'); bru=abrir('/mnt/project-files/cinabrio-familia/cinnabar-rampa-final.png')
im=Image.new('RGB',(2*330+20,500),(90,110,80)); d=ImageDraw.Draw(im)
for i,(n,nome,f) in enumerate(ops):
    b=receita(abrir('experimentos/gm_gostei/09_cobogo/'+f+'.png')); salvar(b,f'/mnt/project-files/cinabrio-familia/cinzelado-r2-{i+1}.png'); print(nome,medir(b))
    x=10+i*330
    d.text((x,4),str(i+1),fill='white',font=_f(38)); d.text((x+40,18),f'{nome}',fill=(235,235,220),font=_f(15))
    im.paste(mosaico(b,1,10).convert('RGB'),(x,60))
    im.paste(cena([['t','t','t','t'],['t','c','c','t'],['t','c','c','t']],{'t':tij,'c':b},escala=4).convert('RGB'),(x,240))
d.text((10,440),'cena: no meio dos tijolos aprovados',fill=(235,235,220),font=_f(16))
im.crop((0,0,680,470)).save('/mnt/project-files/cinabrio-familia/cinzelado-rodada2.png')
