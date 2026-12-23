"""Salva as raposinhas aprovadas (1 e 4) e as versoes dormindo (olho fechado nas cores do adulto dormindo)."""
import sys; sys.path[:0]=['tools/filhotes','/mnt/project-files/filhotes/floresta','/mnt/project-files/filhotes/floresta/raposa']; sys.dont_write_bytecode=True
from raposa1 import *
D='proximas/26.1/assets/minecraft/textures/entity/fox/'; im=[]
for n,r,nome in((1,'fox','fox'),(4,'snow_fox','fox_snow')):
    t=abrir(f'{OUT}{r}-{n}.png'); salvar(t,f'{D}{nome}_baby.png'); s=t.copy(); a=abrir(f'{A}{r}_sleep.png')
    for (x,y),(u,v) in {(5,7):(7,13),(6,7):(8,13),(9,7):(13,13),(10,7):(14,13)}.items(): s[y,x]=a[v,u]
    if n==4: s[6,6]=a[12,8]; s[6,9]=a[12,13]
    salvar(s,f'{D}{nome}_sleep_baby.png'); im+=[render(Image.open(f'{D}{nome}{q}_baby.png'),RAPOSINHA,30,18,20) for q in('','_sleep')]
o=Image.new('RGB',(1200,340),(136,158,104))
for i,m in enumerate(im): o.paste(m,(150+300*i-m.width//2,320-m.height),m)
o.save(OUT+'raposa-final.png')
