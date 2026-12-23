"""Salva os cinco axolotinhos, iguais ao adulto de cada cor (34 rosa, 36 azul, mesmo desenho nos outros)."""
import sys; sys.path.insert(0,'/mnt/project-files/filhotes/agua/axolote')
from axolote1 import *
D='proximas/26.1/assets/minecraft/textures/entity/axolotl/'; o=Image.new('RGB',(1500,520),(92,140,150)); d=ImageDraw.Draw(o)
for i,(n,r,nome) in enumerate(((34,'lucy','rosa'),(36,'blue','azul'),(38,'gold','dourado'),(39,'cyan','ciano'),(40,'wild','marrom'))):
    salvar(faz(r,'a'),f'{D}axolotl_{r}_baby.png'); m=Image.open(f'{D}axolotl_{r}_baby.png')
    d.text((i*300+15,10),str(n),font=ImageFont.truetype(FONTE,40),fill='white'); d.text((i*300+75,26),nome,font=ImageFont.truetype(FONTE,22),fill='white')
    for q,y in((render(m,FILHO,38,20,16.5),300),(render(m,FILHO,215,28,13),500)): o.paste(q,(int(i*300+150-q.width/2),y-q.height),q)
o.save(OUT+'axolote-final.png')
