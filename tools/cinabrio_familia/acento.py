import sys;sys.path.insert(0,'tools')
from gm_tools import *
from gm_tools import _f
import numpy as np
from PIL import Image, ImageDraw
R=np.load('/mnt/project-files/cinabrio-familia/rampa-aprovada.npy'); base=R[:9]; rej=R[9]
br=de_hex(['#ED9393']); sp=de_hex(['#703E4D','#572F3A'])
props=[('brilho (efeito regeneração)',np.concatenate([base,br]),'#ED9393 do ícone de regeneração'),
       ('sombra fria (hoglin)',np.concatenate([sp[::-1],base]),'#572F3A e #703E4D da pele do hoglin'),
       ('os dois',np.concatenate([sp[:1],base,br]),'#703E4D hoglin + #ED9393 regeneração')]
L_='experimentos/laboratorio_tijolos/assets/minecraft/textures/block/laboratorio/'
t=abrir(L_+'13_cinnabar_bricks.png'); l,c,h=lch(t); face=c>.07
net=abrir(caminho('block/netherite_block'))
def amostra(r,g):
    rr=np.concatenate([r,np.full((len(r),1),255.)],1)
    x=repintar(t,rr,ganho=g,L_alvo=float(np.median(oklab(rr)[:,0])),mascara=face); x[~face,:3]=rej; return x
im=Image.new('RGB',(4*250+20,420),(90,110,80)); d=ImageDraw.Draw(im)
todas=[('atual (aprovada)',base,'')]+props
for i,(nome,r,fonte) in enumerate(todas):
    x=10+i*250
    d.text((x,4),'atual' if i==0 else str(i),fill='white',font=_f(32)); d.text((x,42),nome,fill=(235,235,220),font=_f(14))
    w=min(22,230//len(r))
    for k,cc in enumerate(r): d.rectangle([x+k*w,66,x+k*w+w-2,100],fill=tuple(int(v) for v in cc))
    d.text((x,104),fonte,fill=(235,235,220),font=_f(11))
    g=1.0 if i==0 else 1.35
    im.paste(cena([['c','c','n'],['c','c','n'],['c','c','n']],{'c':amostra(r,g),'n':net},escala=5).convert('RGB'),(x,125))
im.crop((0,0,1020,372)).save('/mnt/project-files/cinabrio-familia/cor-fora-dos-blocos.png')
