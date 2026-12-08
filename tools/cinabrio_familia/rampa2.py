import sys;sys.path.insert(0,'tools')
from gm_tools import *
from gm_tools import _f
import numpy as np
from PIL import Image, ImageDraw
M=np.load('/tmp/cin/mix.npy'); mix=M[:9]; rej=M[9]
def rot(cols,dHs):
    a=np.concatenate([cols,np.full((len(cols),1),255.)],1)[None]
    lab=oklab(a)[0]; L=lab[:,0]; C=np.hypot(lab[:,1],lab[:,2]); H=np.arctan2(lab[:,2],lab[:,1])+np.radians(dHs)
    return rgb(np.stack([L,C*np.cos(H),C*np.sin(H)],-1))
L_='experimentos/laboratorio_tijolos/assets/minecraft/textures/block/laboratorio/'
t=abrir(L_+'13_cinnabar_bricks.png'); l,c,h=lch(t); face=c>.07
net=abrir(caminho('block/netherite_block'))
alvos=[-14,-22,-30]   # giro do tom mais escuro (graus); o meio fica parado
nomes=['leve','médio','forte']
im=Image.new('RGB',(3*330+20,470),(90,110,80)); d=ImageDraw.Draw(im); out=[]
for i,a_ in enumerate(alvos):
    w=np.clip((4-np.arange(9))/4,0,1)**1.3      # 1 no mais escuro, 0 do meio pra cima
    # matiz atual: escuros 23, claros 17 -> leva os escuros para 17 + giro
    base=np.array([23,23,23,23,17,17,17,17,17.]); dH=(17-base)*(np.arange(9)<4)+a_*w
    r=rot(mix,dH); j=rot(rej[None],[a_*0.9])[0]; out.append(np.concatenate([r,[j]]))
    x=10+i*330
    d.text((x,4),str(i+1),fill='white',font=_f(38)); d.text((x+40,18),nomes[i],fill=(235,235,220),font=_f(18))
    for k,cc in enumerate(list(r)+[j]): d.rectangle([x+k*31,60,x+k*31+29,100],fill=tuple(int(v) for v in cc))
    hh=lch(np.concatenate([r,np.full((9,1),255.)],1)[None])[2][0]
    d.text((x,104),'matiz '+' '.join(str(int(round(v))) for v in hh),fill=(235,235,220),font=_f(12))
    cin=repintar(t,np.concatenate([r,np.full((9,1),255.)],1),mascara=face); cin[~face,:3]=j
    sc=cena([['c','c','n','n'],['c','c','n','n'],['c','c','n','n']],{'c':cin,'n':net},escala=5)
    im.paste(sc,(x,125))
d.text((10,125+240+12),'esquerda: amostra do cinábrio  |  direita: bloco de netherita GM',fill=(235,235,220),font=_f(16))
im.save('/mnt/project-files/cinabrio-familia/rampa-rodada2.png'); np.save('/tmp/cin/rampas2.npy',np.array(out))
for o in out: print(hexs(o))
