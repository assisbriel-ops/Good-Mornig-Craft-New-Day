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
            m[y,x]=True; v[y,x]=-0.08*(nx+ny)/n/1.2
# 1 argolas ovais encostando
R68=["..XX..",".X..X.","X....X","X....X","X....X","X....X",".X..X.","..XX.."]
m1,v1=novo(); barra(m1,v1,0,1); barra(m1,v1,15,1); barra(m1,v1,7)
for oy in (0,8):
    anel(m1,v1,R68,1,oy); anel(m1,v1,R68,9,oy)
# 2 medalhão + linha horizontal
m2,v2=novo(); anel(m2,v2,R14,1,1)
m2[7,:]=True; v2[7,:]=0.05; m2[8,:]=True; v2[8,:]=-0.06
barra(m2,v2,7)
# 3 volutas (grade colonial em S)
VU=["..XXX.","XX...X",".....X",".XX..X",".X...X","..XXX.","......"]
def volu(m,v,pat,ox,oy,rot):
    p=[r for r in pat]
    if rot: p=[r[::-1] for r in p[::-1]]
    anel(m,v,p,ox,oy)
m3,v3=novo(); barra(m3,v3,0,1); barra(m3,v3,15,1); barra(m3,v3,7)
for ox in (1,9):
    volu(m3,v3,VU,ox,1,False); volu(m3,v3,VU,ox,8,True)
ref=np.concatenate([abrir(caminho('block/copper_grate'))[opaco(abrir(caminho('block/copper_grate')))], abrir(caminho('block/copper_block')).reshape(-1,4)])
lab=oklab(ref[:,:3]); lab=lab[np.argsort(lab[:,0])]
def pintar(m,v):
    L=0.60+v+np.repeat(rng.normal(0,0.010,(8,16)),2,0)
    Lc=np.clip(L,lab[0,0],lab[-1,0])
    out=np.zeros((16,16,4)); out[...,:3]=rgb(np.stack([Lc,np.interp(Lc,lab[:,0],lab[:,1]),np.interp(Lc,lab[:,0],lab[:,2])],-1)); out[...,3]=m*255
    return out
ops=[pintar(m1,v1),pintar(m2,v2),pintar(m3,v3)]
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
prancha_revisao(atual,ops,['argolas ovais','medalhão + linha','volutas'],extra=extra).save('/tmp/w/grade4.png')
np.save('/tmp/w/ops.npy',np.stack(ops))
