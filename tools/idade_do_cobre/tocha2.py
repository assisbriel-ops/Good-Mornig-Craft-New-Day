import sys, numpy as np
sys.path.insert(0,'/home/user/assisbriel-ops/good-mornig-craft-new-day/tools')
import gm_tools as g; from gm_tools import *
from PIL import Image, ImageDraw
P=dict(a='#94523F',b='#A85E49',c='#BB6850',d='#D07257',e='#DB9888',f='#E3A494',n='#B4B5AD',m='#9B9C94')
def claro(h): return ajustar(np.concatenate([de_hex([h])[0],[255]])[None,None],dL=0.12,kC=0.6)[0,0,:3]
CH={'pat':('#5B9F83','#77B99D'),'azul':('#528DD7','#78ABE9')}
base={
0:"................",
1:"................",
2:"......effd......",
3:".....e....c.....",
4:"....e..HH..c....",
5:"....e.HIIH.c....",
6:"....d.HIIH.c....",
7:"....d..HH..b....",
8:"....d..nm..b....",
9:".....c.nm.b.....",
10:"......cecb......",
11:".......ec.......",
12:".......ec.......",
13:".......ec.......",
14:".......ec.......",
15:".......db......."}
def tex(chama,alca=False):
    rows=dict(base)
    if alca: rows[0]=".......ed.......";rows[1]="......e..c......"; rows[1]="......e..c......"
    t=np.zeros((16,16,4)); H,Hl=CH[chama]
    for r,s in rows.items():
        for i,ch in enumerate(s):
            if ch=='.': continue
            col = de_hex([H])[0] if ch=='H' else claro(Hl) if ch=='I' else de_hex([P[ch]])[0]
            t[r,i,:3]=col; t[r,i,3]=255
    if alca: t[1,6:10]=0; 
    if alca:
        for (r,c,ch) in ((0,7,'e'),(0,8,'d'),(1,6,'e'),(1,9,'c')): t[r,c,:3]=de_hex([P[ch]])[0]; t[r,c,3]=255
    return t
ops=[tex('pat'),tex('azul'),tex('azul',True)]
atual=np.load('/tmp/w/tocha_ops.npy')[0]
def extra(a):
    t=g._img(a); W=Image.new('RGBA',(48,48),(150,190,230,255))
    st=g._img(abrir(caminho('block/stone_bricks')))
    for c in range(3): W.paste(st,(c*16,32))
    W.paste(t,(16,16),t)
    W=W.resize((48*4,48*4),Image.NEAREST); d=ImageDraw.Draw(W)
    cy=(16+4.8)*4; d.ellipse([24*4-6,cy-6,24*4+6,cy+6],outline=(255,255,255),width=2)
    return W
prancha_revisao(atual,ops,['chama pátina','chama azul','azul + alça'],extra=extra).save('/tmp/w/tocha2.png')
np.save('/tmp/w/tocha2_ops.npy',np.stack(ops))
