import sys;sys.path.insert(0,'tools')
from gm_tools import *
from gm_tools import _f
import numpy as np
from PIL import Image, ImageDraw
L='experimentos/laboratorio_tijolos/assets/minecraft/textures/block/laboratorio/'
ts=[abrir(L+n+'_cinnabar_bricks.png') for n in ['13','14','15']]
big=np.concatenate(ts,1)
l,c,h=lch(big)
R=rampa(big,9,mascara=c>.07)
rej=de_hex(['#52342F'])
def gira(cols,dH):
    a=np.concatenate([cols,np.full((len(cols),1),255.)],1)[None]
    return ajustar(a,dH=dH)[0,:,:3]
opts=[0,-6,-12]
ramps=[gira(R,d) for d in opts]; rejs=[gira(rej,d) for d in opts]
np.save('/tmp/cin/rampas.npy',np.array([np.concatenate([r,j]) for r,j in zip(ramps,rejs)]))
for d,r,j in zip(opts,ramps,rejs): print(d,hexs(r),hexs(j), [round(float(x)) for x in lch(np.concatenate([r,np.full((9,1),255.)],1))[2]])
red=abrir('assets/minecraft/textures/block/redstone_block.png')
im=Image.new('RGB',(3*330+20,560),(90,110,80)); d=ImageDraw.Draw(im)
for i,(dd,r,j) in enumerate(zip(opts,ramps,rejs)):
    x=10+i*330
    d.text((x,4),str(i+1),fill='white',font=_f(38))
    d.text((x+40,18),['cor do teste','6° pro roxo','12° pro roxo'][i],fill=(235,235,220),font=_f(18))
    for k,cc in enumerate(list(r)+[j[0]]):
        d.rectangle([x+k*31,60,x+k*31+29,100],fill=tuple(int(v) for v in cc))
    tx=ajustar(ts[0],dH=dd)
    sc=cena([['c','c','r','r'],['c','c','r','r'],['c','c','r','r']],{'c':tx,'r':red},escala=5)
    im.paste(sc,(x,120))
d.text((10,128+240+10),'esquerda: tijolo do teste na rampa  |  direita: bloco de redstone GM',fill=(235,235,220),font=_f(16))
im.save('/tmp/cin/rampa-rodada1.png')
