# Enxofre: rampa da família + tijolos (motivo 52) rodada 1
import sys, numpy as np
REPO='/home/user/assisbriel-ops/good-mornig-craft-new-day'; sys.path.insert(0,REPO+'/tools')
import gm_tools as g
from PIL import Image, ImageDraw
OUT='/mnt/project-files/enxofre-familia/'
base=g.abrir(REPO+'/assets/minecraft/textures/block/sulfur.png')
mot=g.abrir(REPO+'/experimentos/laboratorio_tijolos/assets/minecraft/textures/block/laboratorio/18_sand_bricks.png')
# rampa (L, C, H): meio = block/sulfur GM (L .79-.86); escuros descem sem saturar nem virar âmbar; claro ganha verde
RL=np.array([.62,.69,.75,.79,.83,.86,.89]); RC=np.array([.075,.088,.105,.118,.10,.085,.072]); RH=np.array([101.5,102.5,103,103,103.5,104.5,106])
def cor(L,C,H):
    h=np.radians(H); return g.rgb(np.stack([L,C*np.cos(h),C*np.sin(h)],-1))
def pinta(L,dC=0):
    L=np.clip(L,.6,.895)
    C=np.interp(L,RL,RC)+dC; H=np.interp(L,RL,RH)
    o=np.zeros(L.shape+(4,)); o[...,:3]=cor(L,C,H); o[...,3]=255; return o
rng=np.random.default_rng(7)
def grao(L):  # grão GM de 2 px, ±1%
    n=rng.normal(0,.01,(8,8)).repeat(2,0).repeat(2,1); n+=rng.normal(0,.004,(16,16)); return L+n
def sem_iguais(a):
    a=a.copy()
    for y in range(16):
        for x in range(16):
            for dy,dx in ((0,-1),(-1,0)):
                yy,xx=y+dy,x+dx
                if yy>=0 and xx>=0 and np.array_equal(np.rint(a[y,x,:3]),np.rint(a[yy,xx,:3])):
                    a[y,x,:3]=np.clip(a[y,x,:3]+[2,2,1],0,255)
    return a
Lm,_,_=g.lch(mot); Lb,Cb,_=g.lch(base)
junta=Lm<.735
# 1: motivo direto
o1=sem_iguais(pinta(grao(Lm)))
# 2: + manchas compridas do enxofre base (concentração) dentro dos tijolos + tom por tijolo
dC=(Cb-Cb.mean())*.8; dL=-(Cb-Cb.mean())*.35
lab=np.zeros((16,16),int); 
def rotular(m):
    lab=np.zeros(m.shape,int); n=0
    for y in range(16):
        for x in range(16):
            if m[y,x] and not lab[y,x]:
                n+=1; st=[(y,x)]; lab[y,x]=n
                while st:
                    a,b=st.pop()
                    for c,d in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                        if 0<=c<16 and 0<=d<16 and m[c,d] and not lab[c,d]: lab[c,d]=n; st.append((c,d))
    return lab,n
lab,n=rotular(~junta)
tom=rng.uniform(-.025,.025,n+1)
L2=grao(Lm+np.where(junta,0,dL+tom[lab])); o2=sem_iguais(pinta(L2,np.where(junta,0,dC)))
# 3: mais rústico: quinas lascadas (pixel do canto do tijolo cai para o rejunte) e rejunte irregular
L3=L2.copy()
for i in range(1,n+1):
    ys,xs=np.where(lab==i)
    for (y,x) in [(ys.min(),xs.min()),(ys.max(),xs.max()),(ys.min(),xs.max()),(ys.max(),xs.min())]:
        if rng.random()<.5: L3[y,x]=Lm[junta].mean()+rng.normal(0,.01)
L3=np.where(junta,L3-.02+rng.normal(0,.012,(16,16)),L3)
o3=sem_iguais(pinta(L3,np.where(junta,0,dC*1.2)))
for i,o in enumerate([o1,o2,o3],1): g._img(o).save(OUT+f'tijolos_r1_{i}.png')
# rampa
ram=g.ver_rampa([cor(RL,RC,RH)],['rampa enxofre'],lado=40)
cen=lambda a: g.cena([['b','t','t'],['b','t','t']],{'b':base,'t':a},escala=4)
P=g.prancha_revisao(base,[o1,o2,o3],nomes=['motivo 52','+ manchas','+ quinas'],extra=cen,escala=10)
# troca o rótulo "atual" por "base"
d=ImageDraw.Draw(P); d.rectangle([0,0,140,50],fill=(90,110,80)); d.text((10,4),'base',fill='white',font=g._f(38))
W=Image.new('RGB',(P.width,P.height+ram.height+10),(90,110,80)); W.paste(P,(0,0)); W.paste(ram,(10,P.height+5)); W.save(OUT+'tijolos-rodada1.png')
print([g.hexs(cor(RL,RC,RH))])
