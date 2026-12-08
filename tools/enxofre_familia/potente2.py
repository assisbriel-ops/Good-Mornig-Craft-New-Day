# Tijolo: linha da base (fileira 15) a partir dos vizinhos (14 e 0, que encosta no bloco de baixo) + enxofre potente poroso/cascalho
import sys, numpy as np
exec(open('/mnt/project-files/enxofre-familia/tijolos2.py').read().split('t_full,d=ajusta(1.0)')[0])
from PIL import Image, ImageDraw
def tij(desc15):
    L=Lg.copy(); dd=L[face&meio].mean()-L[outros].mean(); L[meio&face]-=dd
    L[4]=(L[3]+L[5])/2-.05+rng.normal(0,.006,16)
    if desc15 is not None: L[15]=(L[14]+L[0])/2-desc15+rng.normal(0,.006,16)
    return bege(sem_iguais(pinta(L)),cla)
rng=np.random.default_rng(7); Lg=grao(Lm)
rng2=np.random.default_rng(21)
t1=tij(.05); 
rng=np.random.default_rng(7); Lg=grao(Lm); t2=tij(.07)
g._img(t1).save(OUT+'tijolos_r4_1.png'); g._img(t2).save(OUT+'tijolos_r4_2.png')
# ---- potente
bruto=g.abrir(OUT+'bruto_r1_1.png'); Lb,Cb,Hb=g.lch(bruto)
def pintaLCH(L,C,H):
    h=np.radians(H); o=bruto.copy(); o[...,:3]=g.rgb(np.stack([L,C*np.cos(h),C*np.sin(h)],-1)); return sem_iguais(o)
r=np.random.default_rng(4)
def poros(n, grande=False, conc=0.0, dist=4):
    L=Lb.copy()-.02; C=Cb.copy()+.012
    pts=[]
    while len(pts)<n:
        y,x=r.integers(0,16,2)
        if all(min(abs(y-a),16-abs(y-a))+min(abs(x-b),16-abs(x-b))>dist for a,b in pts): pts.append((y,x))
    for y,x in pts:
        cel=[(0,0)]+([(0,1),(1,0),(1,1)] if grande and r.random()<.6 else ([(0,1)] if r.random()<.5 else []))
        for dy,dx in cel: L[(y+dy)%16,(x+dx)%16]-=.15
        ys=max(dy for dy,_ in cel); xs=[dx for _,dx in cel]
        for dx in set(xs):
            L[(y-1)%16,(x+dx)%16]-=.05                 # borda de cima na sombra
            L[(y+ys+1)%16,(x+dx)%16]+=.035              # lábio de baixo pega luz
        if conc:                                        # anel mais concentrado (gás passando)
            for dy in range(-2,3+ys):
                for dx in range(-2,3+max(xs)):
                    yy,xx=(y+dy)%16,(x+dx)%16; C[yy,xx]+=conc*(1-0.25*max(abs(dy),abs(dx)))
    return pintaLCH(L,np.clip(C,0,.16),Hb)
def cascalho(n=10):
    s=r.uniform(0,16,(n,2)); yy,xx=np.mgrid[0:16,0:16]+.5
    D=[]
    for sy,sx in s:
        dy=np.abs(yy-sy); dy=np.minimum(dy,16-dy); dx=np.abs(xx-sx); dx=np.minimum(dx,16-dx); D.append(np.hypot(dy,dx*0.8))
    D=np.array(D); o=np.argsort(D,0); d1=np.take_along_axis(D,o[:1],0)[0]; d2=np.take_along_axis(D,o[1:2],0)[0]; cell=o[0]
    tom=r.uniform(-.035,.035,n); L=.82+tom[cell]+(Lb-Lb.mean())*.5
    # forma arredondada: claro em cima-esquerda da pedra, escuro na borda e nas juntas
    sy=s[cell,0]; sx=s[cell,1]; vy=((yy-sy+8)%16-8); vx=((xx-sx+8)%16-8)
    L+=-.012*(vy+vx)/2; gap=d2-d1; L-=np.where(gap<1.0,.09,np.where(gap<1.8,.03,0))
    C=Cb+.012
    return pintaLCH(L,np.clip(C,0,.16),Hb)
p1=poros(9); p2=poros(13,grande=True,dist=3); p3=cascalho(10)
for i,o in enumerate([p1,p2,p3],1): g._img(o).save(OUT+f'potente_r2_{i}.png')
cenT=lambda a: g.cena([['a','a','a'],['a','a','a']],{'a':a},escala=4)
A=g.prancha_revisao(t1,[t2],nomes=['base -7%'],extra=cenT,escala=10)
d=ImageDraw.Draw(A); cw=(A.width-10)//2; d.rectangle([0,0,cw,50],fill=(90,110,80)); d.text((10,4),'1',fill='white',font=g._f(38)); d.text((62,18),'base -5%',fill=(235,235,220),font=g._f(18))
d.rectangle([10+cw,0,10+cw+40,50],fill=(90,110,80)); d.text((10+cw,4),'2',fill='white',font=g._f(38))
cenP=lambda a: g.cena([['b','b','a','a'],['b','b','a','a']],{'a':a,'b':bruto},escala=4)
B=g.prancha_revisao(bruto,[p1,p2,p3],nomes=['poros pequenos','bem poroso','cascalho'],extra=cenP,escala=10)
d=ImageDraw.Draw(B); d.rectangle([0,0,200,50],fill=(90,110,80)); d.text((10,4),'bruto',fill='white',font=g._f(38))
W=Image.new('RGB',(max(A.width,B.width),A.height+B.height+20),(90,110,80)); W.paste(A,(0,0))
dd=ImageDraw.Draw(W); dd.line([0,A.height+8,W.width,A.height+8],fill=(200,200,180),width=3); W.paste(B,(0,A.height+20))
W.save(OUT+'tijolos4-potente2.png')
# refeito: parte da versão aprovada (tijolos_r3_2) e mexe só na fileira 15
ap=g.abrir(OUT+'tijolos_r3_2.png'); La,Ca,Ha=g.lch(ap)
def base15(desc,seed=9):
    rr=np.random.default_rng(seed); L=La.copy(); C=Ca.copy(); H=Ha.copy()
    L[15]=(La[14]+La[0])/2-desc+rr.normal(0,.006,16); C[15]=(Ca[14]+Ca[0])/2; H[15]=(Ha[14]+Ha[0])/2
    h=np.radians(H); o=ap.copy(); o[...,:3]=g.rgb(np.stack([L,C*np.cos(h),C*np.sin(h)],-1)); return sem_iguais(o)
t1=base15(.05); t2=base15(.07)
g._img(t1).save(OUT+'tijolos_r4_1.png'); g._img(t2).save(OUT+'tijolos_r4_2.png')
A=g.prancha_revisao(t1,[t2],nomes=['base -7%'],extra=cenT,escala=10)
d=ImageDraw.Draw(A); cw=(A.width-10)//2; d.rectangle([0,0,cw,50],fill=(90,110,80)); d.text((10,4),'1',fill='white',font=g._f(38)); d.text((62,18),'base -5%',fill=(235,235,220),font=g._f(18))
d.rectangle([10+cw,0,10+cw+40,50],fill=(90,110,80)); d.text((10+cw,4),'2',fill='white',font=g._f(38))
W=Image.new('RGB',(max(A.width,B.width),A.height+B.height+20),(90,110,80)); W.paste(A,(0,0))
dd=ImageDraw.Draw(W); dd.line([0,A.height+8,W.width,A.height+8],fill=(200,200,180),width=3); W.paste(B,(0,A.height+20))
W.save(OUT+'tijolos4-potente2.png')
