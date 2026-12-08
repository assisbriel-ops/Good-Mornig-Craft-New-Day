# Cinzelado (31) integrado aos tijolos + polido rodada 1 (padrão do polido da calcita: aro -6,5%, linha clara +2%)
import sys, numpy as np
exec(open('/mnt/project-files/enxofre-familia/cinzelado1.py').read().split('c1=faz')[0])
from PIL import Image, ImageDraw
# --- cinzelado integrado: furos no tom do rejunte do tijolo, faces na faixa da face do tijolo, manchas do enxofre como no tijolo
Lb0,Cb0,_=g.lch(base); dC=(Cb0-Cb0.mean())*.8; dL=-(Cb0-Cb0.mean())*.35
Lm,_,_=g.lch(M31)
Lc=np.interp(Lm,[.27,.33,.45,.52,.56,.69],[.665,.695,.715,.735,.79,.875])
face=Lm>.55; buraco=Lm<.4
Lc=Lc+np.where(face,dL*0.9,0)
cz=bege(sem_iguais(pinta(grao(Lc),np.where(face,dC,0))),cla)
g._img(cz).save(OUT+'cinzelado_final.png')
# --- polido
Lb,Cb,_=g.lch(base); mu=Lb.mean()
def polido(k_manchas=.5, aro_var=0.0, seed=3):
    r=np.random.default_rng(seed)
    L=.84+(Lb-mu)*k_manchas
    L=grao(L)*1.0
    aro=np.zeros((16,16),bool); aro[[0,15],:]=True; aro[:,[0,15]]=True
    lin=np.zeros((16,16),bool); lin[[1,14],1:15]=True; lin[1:15,[1,14]]=True
    L=np.where(lin,L+.02,L); L=np.where(aro,.84*(1-.065)+r.normal(0,.004+aro_var,(16,16)),L)
    return bege(sem_iguais(pinta(L,(Cb-Cb.mean())*k_manchas)),cla)
p1=polido(.5); p2=polido(.25); p3=polido(.6,aro_var=.012)
ops=[p1,p2,p3]
for i,o in enumerate(ops,1): g._img(o).save(OUT+f'polido_r1_{i}.png')
tij=g.abrir(OUT+'tijolos_bege_2.png')
cen=lambda a: g.cena([['b','p','p','t'],['b','p','p','t'],['c','p','p','t']],{'b':base,'p':a,'t':tij,'c':cz},escala=4)
P=g.prancha_revisao(cz,ops,nomes=['manchas 50%','manchas 25%','aro irregular'],extra=cen,escala=10)
d=ImageDraw.Draw(P); d.rectangle([0,0,200,50],fill=(90,110,80)); d.text((10,4),'cinzelado',fill='white',font=g._f(34))
# cena do cinzelado ajustado entre tijolos, no espaço do "atual"
c2=g.cena([['t','c','t'],['t','c','t']],{'t':tij,'c':cz},escala=4); P.paste(c2,(10,54+170))
P.save(OUT+'polido-rodada1.png')
