# Estalactites rodada 3: anéis da opção 2 também na silhueta + bloco de enxofre encostado
import sys, numpy as np
SRC4=open('/mnt/project-files/enxofre-familia/espinhos2.py').read()
exec(SRC4.split('S=[serie(')[0].replace("for dirc in ('up','down'):\n    for n in ALL: g._img(repinta","for dirc in ():\n    for n in ALL: g._img(repinta"))
from PIL import Image, ImageDraw
LIN=[1,6,9,13]
bruto=g.abrir(OUT+'bruto_r1_1.png')
def silh(a, modo):
    a=a.copy(); m=a[...,3]>127; L,C,H=g.lch(a); L=L.copy(); C=C.copy(); H=H.copy()
    for y in LIN:
        xs=np.where(m[y])[0]
        if len(xs)==0: continue
        x0,x1=xs.min(),xs.max()
        if modo in (1,3):                       # anel saliente: 1 px pra fora de cada lado
            alt=[y] if modo==1 else [y,(y+1)%16]
            for yy in alt:
                xs2=np.where(m[yy])[0]
                if len(xs2)==0: continue
                a0,a1=xs2.min(),xs2.max()
                for xn,xr in ((a0-1,a0),(a1+1,a1)):
                    if 0<=xn<16: m[yy,xn]=True; L[yy,xn]=L[yy,xr]-.03; C[yy,xn]=C[yy,xr]; H[yy,xn]=H[yy,xr]
        if modo==2 and x1-x0>=3:                 # cintura: anel afina 1 px de cada lado (contas)
            m[y,x0]=False; m[y,x1]=False
    h=np.radians(H); o=a.copy(); o[...,:3]=g.rgb(np.stack([L,C*np.cos(h),C*np.sin(h)],-1)); o=sem_iguais(o); o[...,3]=np.where(m,255,0); return o
def serie3(modo):
    out={}
    for dirc in ('up','down'):
        for n in ALL:
            a=repinta(g.abrir(g.caminho(f'block/pointed_dripstone_{dirc}_{n}')),.8)
            a=aneis(a,LIN,.05,.015); out[(dirc,n)]=silh(a,modo); g._img(out[(dirc,n)]).save(OUT+f'espinho_r3_{modo}_{dirc}_{n}.png')
    return out
S=[serie3(k) for k in (1,2,3)]
def mont(s):
    im=Image.new('RGBA',(16*2+8,16*6),(150,190,230,255))
    tb=g._img(bruto)
    im.paste(tb,(0,0)); im.paste(tb,(24,80))          # teto em cima da que desce; chão embaixo da que sobe
    for j,dirc in enumerate(['down','up']):
        ordem=['base','middle','frustum','tip'] if dirc=='down' else ['tip','frustum','middle','base']
        y0=16 if dirc=='down' else 16
        for k,n in enumerate(ordem): t=g._img(s[(dirc,n)]); im.paste(t,(j*24,y0+k*16),t)
    return im.resize((im.width*5,im.height*5),Image.NEAREST)
cols=[mont(s) for s in S]
B=Image.new('RGB',(3*300+20,cols[0].height+70),(90,110,80)); d=ImageDraw.Draw(B)
for i,(c,nm) in enumerate(zip(cols,['anel saliente 1 px','cintura (contas)','anel saliente 2 px'])):
    B.paste(c,(10+i*300,60)); d.text((10+i*300,4),str(i+1),fill='white',font=g._f(38)); d.text((50+i*300,18),nm,fill=(235,235,220),font=g._f(18))
B.save(OUT+'espinhos-rodada3.png')
