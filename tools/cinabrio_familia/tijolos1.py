import sys;sys.path.insert(0,'tools')
from gm_tools import *
from gm_tools import _f
import numpy as np
from PIL import Image, ImageDraw
RR=np.load('/tmp/cin/rampas.npy'); ramp=np.concatenate([RR[0][:4],RR[1][4:9]]); rej=RR[0][9]
np.save('/mnt/project-files/cinabrio-familia/rampa-final.npy',np.concatenate([ramp,[rej]]))
open('/mnt/project-files/cinabrio-familia/RAMPA-APROVADA.txt','w').write('Rampa final do cinabrio (08/12): escuros da rampa 1 (cor do teste) + claros da rampa 2 (6 graus pro roxo)\n'+' '.join(hexs(ramp))+'\nrejunte '+hexs([rej])[0]+'\n')
print(hexs(ramp),hexs([rej]))
L_='experimentos/laboratorio_tijolos/assets/minecraft/textures/block/laboratorio/'
full=np.concatenate([[rej],ramp]); rr=np.concatenate([full,np.full((10,1),255.)],1)
def sem_iguais(a,seed=1):
    rng=np.random.default_rng(seed); a=a.copy()
    for _ in range(8):
        q=np.rint(a[...,:3]).astype(int); eq=np.zeros(a.shape[:2],bool)
        eq[:,1:]|=(q[:,1:]==q[:,:-1]).all(-1); eq[1:]|=(q[1:]==q[:-1]).all(-1)
        if not eq.any(): break
        lab=oklab(a); lab[eq,0]+=rng.choice([-1,1],eq.sum())*0.008; a[...,:3]=np.where(eq[...,None],rgb(lab),a[...,:3])
    return a
# bruto = teste 13 na rampa nova
t=abrir(L_+'13_cinnabar_bricks.png'); l,c,h=lch(t); face=c>.07
br=repintar(t,np.concatenate([ramp,np.full((9,1),255.)],1),mascara=face); br[~face,:3]=rej
salvar(br,'/mnt/project-files/cinabrio-familia/cinnabar-rampa-final.png')
cand={44:'10_amethyst_bricks',45:'11_amethyst_bricks',46:'12_amethyst_bricks',72:'38_limestone_bricks',73:'39_smooth_stone_tiles',74:'40_smooth_stone_tiles',75:'41_smooth_stone_tiles',76:'42_smooth_stone_tiles',77:'43_smooth_stone_tiles',78:'44_smooth_stone_tiles',79:'45_dirt_tiles',80:'46_iron_tiles',81:'47_gravel_tiles'}
cols=5; cw=200; im=Image.new('RGB',(cols*cw+20,150+3*215),(90,110,80)); d=ImageDraw.Draw(im)
d.text((10,6),'Rampa final + rejunte   |   à direita: o bruto (teste mantido) na rampa',fill='white',font=_f(18))
for k,cc in enumerate(list(ramp)+[rej]): d.rectangle([10+k*40,40,10+k*40+38,80],fill=tuple(int(v) for v in cc))
d.text((10,86),'  '.join(hexs(list(ramp)+[rej])),fill=(235,235,220),font=_f(12))
im.paste(mosaico(br,2,3).convert('RGB'),(800,8))
for i,(n,f) in enumerate(cand.items()):
    a=abrir(L_+f+'.png'); b=sem_iguais(repintar(a,rr)); salvar(b,f'/tmp/cin/tij_{n}.png')
    x=10+(i%cols)*cw; y=135+(i//cols)*215
    d.text((x,y),str(n),fill='white',font=_f(24))
    im.paste(mosaico(b,2,6).convert('RGB'),(x,y+30))
im.save('/mnt/project-files/cinabrio-familia/tijolos-rodada1.png')
