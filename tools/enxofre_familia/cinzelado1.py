# Cinzelado do enxofre rodada 1 (motivos 53 e 31) na rampa com bege no claro (opção 2) + cores GM parecidas
import sys, numpy as np
exec(open('/mnt/project-files/enxofre-familia/bege1.py').read().split('ops=[')[0])
from PIL import Image, ImageDraw
M53=g.abrir(REPO+'/experimentos/laboratorio_tijolos/assets/minecraft/textures/block/laboratorio/19_sand_bricks.png')
M31=g.abrir(REPO+'/experimentos/gm_gostei/09_cobogo/cobogo_ajustado_5_cruz_e_cantos.png')
tijolo=g.abrir(OUT+'tijolos_bege_2.png')
def mapear(m, lo=.62, hi=.895):
    L,_,_=g.lch(m); q0,q1=np.percentile(L,2),np.percentile(L,98)
    return lo+(np.clip(L,q0,q1)-q0)/(q1-q0)*(hi-lo)
def faz(m,lo=.62,hi=.895): return bege(sem_iguais(pinta(grao(mapear(m,lo,hi)))),cla)
c1=faz(M53,.66); c2=faz(M31); c3=faz(M31,.70)
ops=[c1,c2,c3]
for i,o in enumerate(ops,1): g._img(o).save(OUT+f'cinzelado_r1_{i}.png')
cen=lambda a: g.cena([['t','c','t'],['t','c','t']],{'t':tijolo,'c':a},escala=4)
P=g.prancha_revisao(tijolo,ops,nomes=['motivo 53','motivo 31','31 mais raso'],extra=cen,escala=10)
d=ImageDraw.Draw(P); d.rectangle([0,0,140,50],fill=(90,110,80)); d.text((10,4),'tijolo',fill='white',font=g._f(38))
P.save(OUT+'cinzelado-rodada1.png')
# cores GM parecidas
C=[('block/sulfur','enxofre (nosso)'),('block/ochre_froglight_side','sapo-luz ocre'),('block/verdant_froglight_side','sapo-luz verde'),
   ('item/pumpkin_seeds','semente de abobora'),('block/cactus_bottom','fundo do cacto'),('block/white_tulip','tulipa branca'),
   ('painting/owlemons','quadro owlemons'),('block/sand','areia'),('block/sandstone','arenito (o bege usado)'),('block/jungle_log_top','topo tronco da selva'),
   ('block/wheat_stage6','trigo'),('item/phantom_membrane','membrana do phantom'),('gui/sprites/hud/heart/absorbing_full_blinking','coracao absorcao claro'),
   ('mob_effect/glowing','efeito brilho'),('entity/parrot/parrot_green','papagaio verde'),('item/bamboo_sign','placa de bambu'),
   ('item/wheat_seeds','sementes de trigo'),('block/potatoes_stage3','batata (folha)'),('item/rotten_flesh','carne podre'),('block/lime_terracotta','terracota lima')]
lado=64; W=Image.new('RGB',(2*(lado*2+330)+20,10*(lado+12)+20),(60,60,60)); d=ImageDraw.Draw(W)
for i,(n,rot) in enumerate(C):
    a=g.abrir(g.caminho(n)); m=a[...,3]>127; L,Cc,H=g.lch(a)
    sel=m&(H>85)&(H<118)&(L>.62)&(L<.93)&(Cc>.05)
    lab=np.median(g.oklab(a[...,:3])[sel],0); hx=g.hexs([g.rgb(lab)])[0]
    col,row=i//10,i%10; x=10+col*(lado*2+330); y=10+row*(lado+12)
    d.rectangle([x,y,x+lado,y+lado],fill=tuple(int(v) for v in g.rgb(lab)))
    t=Image.fromarray(a.astype(np.uint8),'RGBA'); s=lado/max(t.size); t=t.resize((max(1,int(t.width*s)),max(1,int(t.height*s))),Image.NEAREST)
    W.paste(t,(x+lado+6,y),t)
    l,c,h=lab[0],np.hypot(lab[1],lab[2]),np.degrees(np.arctan2(lab[2],lab[1]))%360
    d.text((x+2*lado+16,y+8),f'{i+1}. {rot}',fill='white',font=g._f(18)); d.text((x+2*lado+16,y+34),f'{hx}  L{l:.2f} C{c:.2f}  {"verde" if h>104 else ("limao" if h>98 else "amarelo")}',fill=(210,210,200),font=g._f(15))
W.save(OUT+'cores-gm-parecidas.png')
