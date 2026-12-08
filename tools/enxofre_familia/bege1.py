# Toque de bege (arenito GM block/sandstone, mediana #D5C49C) sobre a rampa do enxofre
import sys, numpy as np
exec(open('/mnt/project-files/enxofre-familia/tijolos1.py').read().split('# 1: motivo direto')[0])
from PIL import Image, ImageDraw
sand=g.abrir(REPO+'/assets/minecraft/textures/block/sandstone.png')
B=np.median(g.oklab(sand[...,:3]).reshape(-1,3),0)   # bege
o1=g.abrir(OUT+'tijolos_r1_1.png')
def bege(a, peso):   # peso(L) = dose de bege por claridade; mistura só a e b (claridade fica)
    lab=g.oklab(a[...,:3]); L=lab[...,0]; w=peso(L)[...,None]
    lab[...,1:]=lab[...,1:]*(1-w)+B[1:]*w
    o=a.copy(); o[...,:3]=g.rgb(lab); return o
D=.35
esc=lambda L: D*np.clip((.86-L)/(.86-.66),0,1)      # forte no escuro, some no claro
cla=lambda L: D*np.clip((L-.72)/(.88-.72),0,1)      # forte no claro, some no escuro
tud=lambda L: np.full_like(L,D*.6)                  # leve em tudo
ops=[bege(o1,f) for f in (esc,cla,tud)]
rr=cor(RL,RC,RH); r4=np.zeros((1,7,4)); r4[...,:3]=rr; r4[...,3]=255
rams=[rr]+[bege(r4,f)[0,:,:3] for f in (esc,cla,tud)]
ram=g.ver_rampa(rams,['rampa atual','1 bege no escuro','2 bege no claro','3 bege em tudo'],lado=40)
cen=lambda a: g.cena([['b','t','t'],['b','t','t']],{'b':base,'t':a},escala=4)
P=g.prancha_revisao(o1,ops,nomes=['no escuro','no claro','em tudo'],extra=cen,escala=10)
d=ImageDraw.Draw(P); d.rectangle([0,0,140,50],fill=(90,110,80)); d.text((10,4),'tijolo',fill='white',font=g._f(38))
W=Image.new('RGB',(P.width,P.height+ram.height+10),(90,110,80)); W.paste(P,(0,0)); W.paste(ram,(10,P.height+5)); W.save(OUT+'bege-rodada1.png')
for i,o in enumerate(ops,1): g._img(o).save(OUT+f'tijolos_bege_{i}.png')
for r in rams: print(g.hexs(r))
