import sys, numpy as np
sys.path.insert(0,'/home/user/assisbriel-ops/good-mornig-craft-new-day/tools')
import gm_tools as g; from gm_tools import *
from PIL import Image, ImageDraw
o=np.load('/tmp/w/g/golem_ferro.npy')
f=o[10:15,10:18]; pele=de_hex(['#888879'])[0]
olho=(f[...,0]-f[...,2])>40
f[olho,:3]=pele
A,B=de_hex(['#D5AB5E','#C29C56'])
for (y,x) in ((1,0),(2,6)):
    f[y,x:x+2,:3]=A; f[y+1,x:x+2,:3]=B
olhos=np.zeros(o.shape[:2],bool); olhos[10:15,10:18]=(f[...,0]-f[...,2])>40
np.save('/tmp/w/g/golem_ferro2.npy',o)
cb=abrir(caminho('block/copper_block')); gr=abrir(caminho('block/copper_grate'))
rmp=np.concatenate([rampa(cb,7),rampa(gr,7)])
corpo=opaco(o)&~olhos
cu=repintar(o,rmp,mascara=corpo,L_alvo=0.60)
np.save('/tmp/w/g/golem_cobre.npy',cu)
FC=None
exec(open('/tmp/w/s/golem_vista.py').read())
vista([('ferro',o),('cobre',cu)],'/tmp/w/golem2.png')
ox=abrir(caminho('block/oxidized_copper')); ro=rampa(ox,7)
c2=cu.copy(); yy,xx=np.where(olhos)
for y,x in zip(yy,xx):
    c2[y,x,:3]=ro[6] if o[y,x,0]>205 else ro[4]
c3=cu.copy()
for y,x in zip(yy,xx):
    c3[y,x,:3]=de_hex(['#6E3F32'])[0] if o[y,x,0]>205 else de_hex(['#5A3329'])[0]
np.save('/tmp/w/g/golem_cobre_ops.npy',np.stack([cu,c2,c3]))
vista([('1 olho âmbar',cu),('2 olho pátina',c2),('3 olho escuro',c3)],'/tmp/w/golem3.png',E=10)
print(hexs(ro))
