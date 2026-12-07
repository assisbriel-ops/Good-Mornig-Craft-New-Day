import sys, numpy as np
sys.path.insert(0,'/home/user/assisbriel-ops/good-mornig-craft-new-day/tools')
import gm_tools as g; from gm_tools import *
from PIL import Image, ImageDraw
o=np.load('/tmp/w/g/golem_ferro2.npy')
f=o[10:15,10:18]; pele=de_hex(['#888879'])[0]
olho=(f[...,0]-f[...,2])>40; f[olho,:3]=pele
A,B=de_hex(['#D5AB5E','#C29C56'])
for (y,x) in ((1,1),(2,5)):
    f[y,x:x+2,:3]=A; f[y+1,x:x+2,:3]=B
olhos=np.zeros(o.shape[:2],bool); olhos[10:15,10:18]=(f[...,0]-f[...,2])>40
base=de_hex(['#D07257','#DB9888','#E3A494'])
H=lch(base[None,:1].repeat(1,0).astype(float).reshape(1,1,3).repeat(1,1))[2] if False else None
b0=np.concatenate([base[0],[255]])[None,None]
esc=[ajustar(b0,dL=d,kC=k)[0,0,:3] for d,k in ((-0.14,0.75),(-0.09,0.82),(-0.045,0.9))]
rmp=np.array(esc+list(base))
corpo=opaco(o)&~olhos
def faz(ganho,alvo):
    return repintar(o,rmp,mascara=corpo,L_alvo=alvo,ganho=ganho)
ops=[faz(0.8,0.70),faz(0.65,0.73)]
exec(open('/tmp/w/s/golem_vista.py').read())
ant=np.load('/tmp/w/g/golem_cobre_ops.npy')[0]
vista([('atual',ant),('1 claro',ops[0]),('2 mais claro',ops[1])],'/tmp/w/golem4.png',E=10)
np.save('/tmp/w/g/golem_cobre2.npy',np.stack(ops))
print(hexs(rmp))
