# Bruto (block/sulfur) rodada 1: base GM com o bege no claro + versões mais rústicas
import sys, numpy as np
exec(open('/mnt/project-files/enxofre-familia/cinzelado1.py').read().split('c1=faz')[0])
from PIL import Image, ImageDraw
OUT='/mnt/project-files/enxofre-familia/'
tij=g.abrir(OUT+'tijolos_bege_2.png'); cz=g.abrir(OUT+'cinzelado_final.png'); po=g.abrir(OUT+'polido_r1_2.png')
b1=bege(base,cla)                                  # 1: só a cor
lab=g.oklab(base[...,:3]); mu=lab[...,0].mean()
def rustico(k, poros=0, seed=11):
    r=np.random.default_rng(seed); l=lab.copy(); l[...,0]=mu+(l[...,0]-mu)*k
    o=base.copy(); o[...,:3]=g.rgb(l)
    if poros:
        L,_,_=g.lch(o)
        for _ in range(poros):
            y,x=r.integers(1,15,2); L[y,x]-=.07; L[y,min(15,x+1)]-=.05; L[y,max(0,x-1)]-=.03   # poro de 2 px, deitado como as manchas
        o=pinta(L) * 0 + o; Lo,Co,Ho=g.lch(o); h=np.radians(Ho)
        o[...,:3]=g.rgb(np.stack([L,Co*np.cos(h),Co*np.sin(h)],-1))
    return bege(sem_iguais(o),cla)
b2=rustico(2.0); b3=rustico(2.0,poros=6)
ops=[b1,b2,b3]
for i,o in enumerate(ops,1): g._img(o).save(OUT+f'bruto_r1_{i}.png')
cen=lambda a: g.cena([['a','a','t','t'],['a','a','p','c'],['a','a','p','c']],{'a':a,'t':tij,'p':po,'c':cz},escala=4)
P=g.prancha_revisao(b1,ops[1:],nomes=['contraste 2x','2x e poros'],extra=cen,escala=10)
d=ImageDraw.Draw(P); d.rectangle([0,0,200,50],fill=(90,110,80)); d.text((10,4),'1',fill='white',font=g._f(38)); d.text((62,18),'base + bege no claro',fill=(235,235,220),font=g._f(18))
cw=(P.width-10)//3
for i in (1,2): d.rectangle([10+i*cw,0,10+i*cw+40,50],fill=(90,110,80)); d.text((10+i*cw,4),str(i+1),fill='white',font=g._f(38))
P.save(OUT+'bruto-rodada1.png')
