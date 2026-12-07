import sys, numpy as np
sys.path.insert(0,'/home/user/assisbriel-ops/good-mornig-craft-new-day/tools')
import gm_tools as g; from gm_tools import *
from PIL import Image
rng=np.random.default_rng(3)
R6=["..XX..",".X..X.","X....X","X....X",".X..X.","..XX.."]
R14=[".....XXXX.....","...XX....XX...","..X........X..",".X..........X.",".X..........X.","X............X","X............X","X............X","X............X","X............X",".X..........X.","..X........X..","...XX....XX...",".....XXXX....."]
OV=["..XX..",".X..X.",".X..X.","X....X","X....X","X....X","X....X","X....X","X....X",".X..X.",".X..X.","..XX.."]
def novo(): return np.zeros((16,16),bool), np.full((16,16),0.0)
def barra(m,v,x0,w=2):
    for i in range(w):
        x=(x0+i)%16; m[:,x]=True; v[:,x]= (0.06 if i==0 else -0.07) if w==2 else 0.0
def anel(m,v,pat,ox,oy):
    h=len(pat); w=len(pat[0]); cx=ox+w/2; cy=oy+h/2
    for j,row in enumerate(pat):
        for i,c in enumerate(row):
            if c!='X': continue
            x=(ox+i)%16; y=(oy+j)%16
            nx=(ox+i+.5-cx)/(w/2); ny=(oy+j+.5-cy)/(h/2); n=np.hypot(nx,ny)+1e-6
            m[y,x]=True; v[y,x]=-0.05*(nx+ny)/n/1.2
OVA=["..XX..",".X..X.","X....X","X....X","X....X","X....X","X....X","X....X",".X..X.","..XX.."]
RED=["..XX..",".X..X.","X....X","X....X","X....X","X....X",".X..X.","..XX.."]
def faz(inv=False):
    m,v=novo(); barra(m,v,0,1); barra(m,v,15,1); barra(m,v,7)
    for ox,oy in ((1,0),(9,8)):
        anel(m,v,OVA,ox,oy); anel(m,v,RED,ox,oy+9)
    return m,v
m1,v1=faz()
ref=np.concatenate([abrir(caminho('block/copper_grate'))[opaco(abrir(caminho('block/copper_grate')))], abrir(caminho('block/copper_block')).reshape(-1,4)])
lab=oklab(ref[:,:3]); lab=lab[np.argsort(lab[:,0])]
def pintar(m,v):
    L=0.60+v+np.repeat(rng.normal(0,0.010,(8,16)),2,0)
    Lc=np.clip(L,lab[0,0],lab[-1,0])
    out=np.zeros((16,16,4)); out[...,:3]=rgb(np.stack([Lc,np.interp(Lc,lab[:,0],lab[:,1]),np.interp(Lc,lab[:,0],lab[:,2])],-1)); out[...,3]=m*255
    return out
ops=[pintar(m1,v1)]
atual=vanilla('block/copper_bars','1.21.9')
def extra(a):
    t=g._img(a); W=Image.new('RGBA',(16*5,16*3+8),(150,190,230,255))
    stone=g._img(abrir(caminho('block/stone_bricks')))
    for c in range(5): W.paste(stone,(c*16,32))
    for c in range(1,4): W.paste(t,(c*16,0),t); W.paste(t,(c*16,16),t)
    post=t.crop((7,0,9,16)); W.paste(post,(72,0),post); W.paste(post,(72,16),post)
    top=post.rotate(90,expand=True)
    for c in range(1,4): W.paste(top,(c*16,50),top)
    return W.resize((W.width*3,W.height*3),Image.NEAREST)
prancha_revisao(atual,ops,['argolas variadas'],extra=extra).save('/tmp/w/grade5.png')
np.save('/tmp/w/ops.npy',np.stack(ops))
