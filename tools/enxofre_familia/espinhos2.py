# Estalactites rodada 2: coluna GM + manchas, com anéis simples (sem escorrido). Também gera o cacho de cristais completo (alternativo).
import sys, numpy as np
SRC3=open('/mnt/project-files/enxofre-familia/potente3.py').read()
exec(SRC3.split('P1,P2,P3=')[0])
exec('ns=["base","middle","frustum","tip"]\n'+SRC3.split("ns=['base','middle','frustum','tip']")[1].split('def montar')[0])
from PIL import Image, ImageDraw
import os
ALL=['base','middle','frustum','tip','tip_merge']
# cacho de cristais completo (vanilla repintado) -> alternativo
for dirc in ('up','down'):
    for n in ALL: g._img(repinta(g.vanilla(f'block/sulfur_spike_{dirc}_{n}','26.2'))).save(OUT+f'cristais_sulfur_spike_{dirc}_{n}.png')
def aneis(a, linhas, forca=.05, claro=.02):
    m=a[...,3]>127; L,C,H=g.lch(a); L=L.copy()
    for y in linhas:
        L[y%16]-=forca
        if claro: L[(y+1)%16]+=claro; L[(y-1)%16]+=claro
    h=np.radians(H); o=a.copy(); o[...,:3]=g.rgb(np.stack([L,C*np.cos(h),C*np.sin(h)],-1)); o=sem_iguais(o); o[...,3]=np.where(m,255,0); return o
def serie(linhas,forca,claro,tag):
    out={}
    for dirc in ('up','down'):
        for n in ALL:
            a=repinta(g.abrir(g.caminho(f'block/pointed_dripstone_{dirc}_{n}')),.8)
            out[(dirc,n)]=aneis(a,linhas,forca,claro); g._img(out[(dirc,n)]).save(OUT+f'espinho_r2_{tag}_{dirc}_{n}.png')
    return out
S=[serie([2,6,10,14],.045,0,'1'), serie([1,6,9,13],.05,.015,'2'), serie([3,11],.06,.02,'3')]
def mont(s):
    im=Image.new('RGBA',(16*2+8,16*4),(0,0,0,0))
    for j,dirc in enumerate(['down','up']):
        ordem=['base','middle','frustum','tip'] if dirc=='down' else ['tip','frustum','middle','base']
        for k,n in enumerate(ordem): t=g._img(s[(dirc,n)]); im.paste(t,(j*24,k*16),t)
    f=Image.new('RGBA',im.size,(150,190,230,255)); f.alpha_composite(im); return f.resize((im.width*5,im.height*5),Image.NEAREST)
cols=[mont(s) for s in S]
B=Image.new('RGB',(3*300+20,cols[0].height+70),(90,110,80)); d=ImageDraw.Draw(B)
for i,(c,nm) in enumerate(zip(cols,['anéis a cada 4 px','anéis desencontrados','poucos anéis, mais marcados'])):
    B.paste(c,(10+i*300,60)); d.text((10+i*300,4),str(i+1),fill='white',font=g._f(38)); d.text((50+i*300,18),nm,fill=(235,235,220),font=g._f(18))
B.save(OUT+'espinhos-rodada2.png')
