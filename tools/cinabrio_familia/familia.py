import sys;sys.path.insert(0,'tools')
from gm_tools import *
from gm_tools import _f
import numpy as np
from PIL import Image, ImageDraw
M=np.load('/tmp/cin/mix.npy'); mix=M[:9]; rej=M[9]
L='experimentos/laboratorio_tijolos/assets/minecraft/textures/block/laboratorio/'
t=abrir(L+'13_cinnabar_bricks.png'); l,c,h=lch(t)
face=c>.07
cin=repintar(t,np.concatenate([mix,np.full((9,1),255.)],1),mascara=face)
cin[~face,:3]=rej
salvar(cin,'/tmp/cin/amostra_mix.png')
mc=medir(cin); Lc=mc['L'][1]; Cc=mc['C']
lc,cc,hc=lch(cin); Lc=float(np.median(lc[face])); Cc=float(np.median(cc[face]))
blocos=[('netherite_block','netherita'),('redstone_block','redstone'),('red_concrete','concreto vermelho'),('red_wool','lã vermelha'),
 ('red_glazed_terracotta','vitrificada vermelha'),('fire_coral_block','coral de fogo'),('red_mushroom_block','cogumelo vermelho'),
 ('red_shulker_box','shulker vermelha'),('ancient_debris_side','detrito ancestral'),('red_nether_bricks','tijolo do Nether vermelho'),
 ('cherry_planks','tábua de cerejeira'),('red_terracotta','terracota vermelha')]
cols=4; cw=300; chh=250
im=Image.new('RGB',(cols*cw+20,150+3*chh),(90,110,80)); d=ImageDraw.Draw(im)
d.text((10,6),'Rampa do cinábrio (escuros do 2 + claros do 3) e rejunte',fill='white',font=_f(22))
for k,cc_ in enumerate(list(mix)+[rej]):
    d.rectangle([10+k*44,44,10+k*44+42,84],fill=tuple(int(v) for v in cc_))
d.text((10,92),'  '.join(hexs(list(mix)+[rej])),fill=(235,235,220),font=_f(13))
d.text((10,114),'Em cada par: esquerda = bloco GM, direita = amostra do cinábrio. Números = diferença do bloco para o cinábrio.',fill=(235,235,220),font=_f(14))
for i,(n,nome) in enumerate(blocos):
    a=abrir(caminho('block/'+n)); la,ca,ha=lch(a); m=opaco(a)
    dL=(float(np.median(la[m]))-Lc)*100; dC=(float(np.median(ca[m]))/Cc-1)*100
    x=10+(i%cols)*cw; y=150+(i//cols)*chh
    sc=cena([['b','b','c','c'],['b','b','c','c']],{'b':a,'c':cin},escala=4)
    im.paste(sc,(x,y+40))
    d.text((x,y),nome,fill='white',font=_f(17))
    d.text((x,y+20),f'claridade {dL:+.0f}%  saturação {dC:+.0f}%',fill=(235,235,220),font=_f(13))
    r=rampa(a,7)
    for k,q in enumerate(r): d.rectangle([x+k*36,y+175,x+k*36+34,y+200],fill=tuple(int(v) for v in q[:3]))
im.save('/mnt/project-files/cinabrio-familia/cores-gm-proximas.png')
