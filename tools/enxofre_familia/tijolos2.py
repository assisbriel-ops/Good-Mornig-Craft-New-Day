# Tijolos rodada 2: fileira do meio no tom dos outros tijolos (sem rejunte) + comparação com tijolos de barro GM
import sys, numpy as np
exec(open('/mnt/project-files/enxofre-familia/tijolos1.py').read().split('# 1: motivo direto')[0])
exec(open('/mnt/project-files/enxofre-familia/bege1.py').read().split('sand=')[1].split('o1=')[0].join(['sand=','']) if False else '')
from PIL import Image, ImageDraw
sand=g.abrir(REPO+'/assets/minecraft/textures/block/sandstone.png'); B=np.median(g.oklab(sand[...,:3]).reshape(-1,3),0)
def bege(a, peso):
    lab=g.oklab(a[...,:3]); L=lab[...,0]; w=peso(L)[...,None]; lab[...,1:]=lab[...,1:]*(1-w)+B[1:]*w
    o=a.copy(); o[...,:3]=g.rgb(lab); return o
cla=lambda L: .35*np.clip((L-.72)/(.88-.72),0,1)
Lg=grao(Lm)                       # mesmo sorteio da opção 1 aprovada
face=~junta
meio=np.zeros((16,16),bool); meio[5:9]=True
outros=face&~meio
def ajusta(f):
    L=Lg.copy(); d=L[face&meio].mean()-L[outros].mean()
    L[meio&face]-=d*f; return bege(sem_iguais(pinta(L)),cla), d
t_full,d=ajusta(1.0); t_meio,_=ajusta(.6)
print('diferença do meio', round(d,3))
g._img(t_full).save(OUT+'tijolos_r2_1.png'); g._img(t_meio).save(OUT+'tijolos_r2_2.png')
T=REPO+'/assets/minecraft/textures/block/'
mud=g.abrir(T+'mud_bricks.png'); pm=g.abrir(T+'packed_mud.png')
cen=lambda a: g.cena([['a','a','m','m'],['a','a','m','m']],{'a':a,'m':mud},escala=4)
P=g.prancha_revisao(t_full,[t_meio,mud,pm],nomes=['meio 60%','tijolo de barro GM','barro compactado GM'],extra=cen,escala=10)
d_=ImageDraw.Draw(P); cw=(P.width-10)//4
d_.rectangle([0,0,cw,50],fill=(90,110,80)); d_.text((10,4),'1',fill='white',font=g._f(38)); d_.text((62,18),'meio igual aos outros',fill=(235,235,220),font=g._f(18))
d_.rectangle([10+cw,0,10+cw+40,50],fill=(90,110,80)); d_.text((10+cw,4),'2',fill='white',font=g._f(38))
for i in (2,3): d_.rectangle([10+i*cw,0,10+i*cw+40,50],fill=(90,110,80))
P.save(OUT+'tijolos-rodada2.png')
