# Estalactites: base nova nascendo da coluna de contas (sem a aba da coluna GM), abrindo aos poucos e misturando no bloco
import sys, numpy as np
exec(open('/mnt/project-files/enxofre-familia/espinhos3.py').read().split('S=[serie3')[0])
from PIL import Image, ImageDraw
EXTRA=[3,2,1,1,0]          # px a mais de cada lado, a partir da junção com o bloco
MIX=[.45,.25,.1,0,0]       # quanto da cor do bloco entra no pixel novo
bl=g.abrir(OUT+'bruto_r1_1.png')
def base_nova(dirc):
    mid=g.abrir(OUT+f'espinho_r3_2_{dirc}_middle.png'); m=mid[...,3]>127; o=mid.copy()
    for d in range(len(EXTRA)):
        y=d if dirc=='down' else 15-d
        xs=np.where(m[y])[0]; x0,x1=xs.min(),xs.max(); e=EXTRA[d]
        if d==0: e+=0
        for k in range(1,e+1):
            for xn,xr in ((x0-k,x0),(x1+k,x1)):
                if 0<=xn<16:
                    c=mid[y,xr,:3]*(1-MIX[d])+bl[y,xn,:3]*MIX[d]
                    lab=g.oklab(c); lab[0]-=.02*k/ max(e,1)       # aba some suavemente pra fora
                    o[y,xn,:3]=g.rgb(lab); o[y,xn,3]=255
        # a própria coluna também pega um pouco do bloco perto da junção
        for x in range(x0,x1+1): o[y,x,:3]=mid[y,x,:3]*(1-MIX[d]*.5)+bl[y,x,:3]*MIX[d]*.5
    o=sem_iguais(o); o[...,3]=np.where(o[...,3]>127,255,0); return o
F={}
for dirc in ('up','down'):
    for n in ALL: F[(dirc,n)]=g.abrir(OUT+f'espinho_r3_2_{dirc}_{n}.png')
    F[(dirc,'base')]=base_nova(dirc); g._img(F[(dirc,'base')]).save(OUT+f'espinho_final_{dirc}_base.png')
    for n in ALL:
        if n!='base': g._img(F[(dirc,n)]).save(OUT+f'espinho_final_{dirc}_{n}.png')
def mont(s,merge=False):
    im=Image.new('RGBA',(16*2+8,16*6),(150,190,230,255)); tb=g._img(bl); im.paste(tb,(0,0)); im.paste(tb,(24,80))
    for j,dirc in enumerate(['down','up']):
        ordem=['base','middle','frustum','tip'] if dirc=='down' else ['tip','frustum','middle','base']
        for k,n in enumerate(ordem): t=g._img(s[(dirc,n)]); im.paste(t,(j*24,16+k*16),t)
    return im.resize((im.width*5,im.height*5),Image.NEAREST)
old={k:g.abrir(OUT+f'espinho_r3_2_{k[0]}_{k[1]}.png') for k in F}
A=mont(old); Bm=mont(F)
W=Image.new('RGB',(2*300+20,A.height+70),(90,110,80)); d=ImageDraw.Draw(W)
W.paste(A,(10,60)); W.paste(Bm,(310,60)); d.text((10,4),'antes',fill='white',font=g._f(34)); d.text((310,4),'base nova',fill='white',font=g._f(34))
W.save(OUT+'espinhos-base.png')
