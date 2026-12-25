"""Grava as 4 abelhinhas ajustadas nesta pasta (nao no repositorio) e monta o antes e depois."""
import sys; sys.path[:0]=['tools/filhotes']; sys.dont_write_bytecode=True
from abelha_antenas1 import *
le=lambda p:Image.open(p).convert('RGBA'); antes={n:le(D+n+'.png') for n in N}; dep={}
for n in N:
    x=np.array(antes[n],float); y=ajusta(x,FORMAS['a']); m=np.ones((32,32),bool); m[12:16,0:12]=0
    assert (x[m]==y[m]).all(); dep[n]=Image.fromarray(y.astype('uint8'),'RGBA'); dep[n].save(O+n+'.png')
F=lambda t:ImageFont.truetype(FONTE,t); W=1500; o=Image.new('RGB',(W,1010),(122,143,92)); d=ImageDraw.Draw(o); d.rectangle((0,680,W,1010),fill=(136,158,104))
def cola(im,m,cx,b,*v): q=render(im,m,*v); o.paste(q,(cx-q.width//2,b-q.height),q)
for cx,tx,im,m,k in((250,'a adulta',le(A+'bee.png'),ABELHA,.6),(750,'antes',antes[N[0]],ABELHINHA,1),(1250,'depois',dep[N[0]],ABELHINHA,1)):
    d.text((cx,40),tx,font=F(38),fill='white',anchor='mm'); cola(im,m,cx,420,35,20,42*k)
    for dx,y,p in((-150,0,8),(0,90,8),(150,215,28)): cola(im,m,cx+dx,640,y,p,20*k)
for cx,tx,n in zip((190,565,940,1315),('normal','brava','com pólen','brava com pólen'),N):
    d.text((cx,715),tx,font=F(28),fill='white',anchor='mm'); cola(dep[n],ABELHINHA,cx,980,35,20,30)
o.save(O+'antenas-antes-depois.png')
