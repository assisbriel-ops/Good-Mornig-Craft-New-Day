# Tijolos rodada 3: linha da fileira 4 (sob os tijolos de cima) feita a partir dos tijolos de cima e de baixo, como a linha 9
import sys, numpy as np
src=open('/mnt/project-files/enxofre-familia/tijolos2.py').read().split('t_full,d=ajusta(1.0)')[0]
exec(src)
from PIL import Image, ImageDraw
def ajusta4(desc):
    L=Lg.copy(); dd=L[face&meio].mean()-L[outros].mean(); L[meio&face]-=dd
    L[4]=(L[3]+L[5])/2-desc+rng.normal(0,.006,16)
    return bege(sem_iguais(pinta(L)),cla)
r1=ajusta4(.07); r2=ajusta4(.05)
g._img(r1).save(OUT+'tijolos_r3_1.png'); g._img(r2).save(OUT+'tijolos_r3_2.png')
# enxofre potente: mesmo desenho do bruto aprovado, puxado para o enxofre puro (lã amarela 55% + limão 45%, L .77 C .15)
bruto=g.abrir(OUT+'bruto_r1_1.png'); lab=g.oklab(bruto[...,:3]); L,C,H=g.lch(bruto)
def potente(k, brilhos=0, seed=5):
    r=np.random.default_rng(seed); Cn=C+(0.15-C.mean())*k; Ln=L-(L.mean()-.80)*k*.5
    Ln=.80+(Ln-.80)*(1+k)
    if brilhos:
        for _ in range(brilhos):
            y,x=r.integers(1,15,2); Ln[y,x]=.93; Cn[y,x]=.09; Ln[y,x-1]+=.03; Ln[y,x+1]+=.03
    h=np.radians(H); o=bruto.copy(); o[...,:3]=g.rgb(np.stack([Ln,Cn*np.cos(h),Cn*np.sin(h)],-1)); return sem_iguais(o)
p1=potente(.3); p2=potente(.5); p3=potente(.4,brilhos=5)
for i,o in enumerate([p1,p2,p3],1): g._img(o).save(OUT+f'potente_r1_{i}.png')
cz=g.abrir(OUT+'cinzelado_final.png'); po=g.abrir(OUT+'polido_r1_2.png')
cenT=lambda a: g.cena([['a','a','a'],['a','a','a']],{'a':a},escala=4)
A=g.prancha_revisao(r1,[r2],nomes=['linha -5%'],extra=cenT,escala=10)
d=ImageDraw.Draw(A); cw=(A.width-10)//2; d.rectangle([0,0,cw,50],fill=(90,110,80)); d.text((10,4),'1',fill='white',font=g._f(38)); d.text((62,18),'linha -7%',fill=(235,235,220),font=g._f(18))
d.rectangle([10+cw,0,10+cw+40,50],fill=(90,110,80)); d.text((10+cw,4),'2',fill='white',font=g._f(38))
cenP=lambda a: g.cena([['b','b','a','a'],['b','b','a','a']],{'a':a,'b':bruto},escala=4)
B=g.prancha_revisao(bruto,[p1,p2,p3],nomes=['30% mais puro','50% mais puro','40% + brilhos'],extra=cenP,escala=10)
d=ImageDraw.Draw(B); d.rectangle([0,0,200,50],fill=(90,110,80)); d.text((10,4),'bruto',fill='white',font=g._f(38))
W=Image.new('RGB',(max(A.width,B.width),A.height+B.height+20),(90,110,80)); W.paste(A,(0,0)); 
dd=ImageDraw.Draw(W); dd.line([0,A.height+8,W.width,A.height+8],fill=(200,200,180),width=3); W.paste(B,(0,A.height+20))
W.save(OUT+'tijolos3-potente1.png')
