import sys;sys.path.insert(0,'tools')
from gm_tools import *
from gm_tools import _f
import numpy as np
from PIL import Image, ImageDraw
R=np.load('/tmp/cin/rampas2.npy')[0]; r0=R[:9]; rej=R[9]
def mexe(cols,kC):
    a=np.concatenate([cols,np.full((len(cols),1),255.)],1)[None]
    lab=oklab(a)[0]; C=np.hypot(lab[:,1],lab[:,2])*kC; H=np.arctan2(lab[:,2],lab[:,1])
    return rgb(np.stack([lab[:,0],C*np.cos(H),C*np.sin(H)],-1))
L_='experimentos/laboratorio_tijolos/assets/minecraft/textures/block/laboratorio/'
t=abrir(L_+'13_cinnabar_bricks.png'); l,c,h=lch(t); face=c>.07
net=abrir(caminho('block/netherite_block'))
doses=[0.10,0.18,0.26]; out=[]
im=Image.new('RGB',(3*330+20,405),(90,110,80)); d=ImageDraw.Draw(im)
for i,k in enumerate(doses):
    w=np.clip((np.arange(9)-4)/4,0,1)       # 0 no meio, 1 no mais claro
    r=mexe(r0,1+k*w); out.append(np.concatenate([r,[rej]]))
    x=10+i*330
    d.text((x,4),str(i+1),fill='white',font=_f(38)); d.text((x+40,18),f'claros +{int(k*100)}% saturação',fill=(235,235,220),font=_f(18))
    for q,cc in enumerate(list(r)+[rej]): d.rectangle([x+q*31,60,x+q*31+29,100],fill=tuple(int(v) for v in cc))
    cin=repintar(t,np.concatenate([r,np.full((9,1),255.)],1),mascara=face); cin[~face,:3]=rej
    im.paste(cena([['c','c','n','n'],['c','c','n','n'],['c','c','n','n']],{'c':cin,'n':net},escala=5),(x,125))
d.text((10,377),'esquerda: amostra do cinábrio  |  direita: bloco de netherita GM',fill=(235,235,220),font=_f(16))
im.save('/mnt/project-files/cinabrio-familia/rampa-rodada3.png'); np.save('/tmp/cin/rampas3.npy',np.array(out))
for o in out: print(hexs(o))
