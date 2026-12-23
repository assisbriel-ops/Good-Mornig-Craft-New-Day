"""Salva os cinco pandinhas de acessorio. 32 e 33 = 28 e 29 com olhos de pontinho, como o 24."""
import sys; sys.path[:0]=['tools/filhotes','/mnt/project-files/filhotes/floresta/panda']
from panda2 import *
B='proximas/26.1/assets/minecraft/textures/entity/panda/'
for a in(soneca,gravata): a['cabeca']['frente'][0][2]=clara['cabeca']['frente'][0][2]
o=Image.new('RGB',(1500,560),(136,158,104)); d=ImageDraw.Draw(o)
for i,(n,k) in enumerate(((27,27),(32,28),(33,29),(30,30),(31,31))):
    r,a,_=OPS[k]; t=pintar(PANDINHA,a,{**fam(r),**EXTRA[r]},(64,64),ruido=.022 if k in(27,29) else .009)
    salvar(t,f'{OUT}{r}-{n}.png'); salvar(t,f'{B}{r}_baby.png'); im=Image.open(f'{B}{r}_baby.png')
    d.text((i*300+15,10),str(n),font=ImageFont.truetype(FONTE,40),fill='white')
    for q,y in((render(im,PANDINHA,38,18,14.5),330),(render(im,PANDINHA,0,8,14),545)): o.paste(q,(int(i*300+150-q.width/2),y-q.height),q)
o.save(OUT+'panda-final.png')
