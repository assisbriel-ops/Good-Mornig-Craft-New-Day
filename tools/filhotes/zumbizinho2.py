"""Aldeaozinhos zumbis da 26.1, rodada 2: as outras 5 regioes, cada um com o cabelo do proprio bebe vivo aprovado. Rodar na raiz do repositorio."""
import sys; sys.path.insert(0,'/mnt/project-files/bebes/aldeao'); sys.dont_write_bytecode=True
import zumbizinho1 as z1; from zumbizinho1 import *
from aldeaozinho4 import cabeca4
def zumbi2(r):
    velho=z1.cabeca
    if r in('jungle','savanna','swamp'): z1.cabeca=lambda op:cabeca4(r)
    try: return z1.zumbi(r)
    finally: z1.cabeca=velho
ORD=(('desert',25,'deserto','desert-11'),('savanna',26,'savana','savanna-19'),('jungle',27,'selva','jungle-18'),('swamp',28,'pântano','swamp-20'),('taiga',29,'taiga','taiga-15'))
if __name__=='__main__':
    f=lambda s:ImageFont.truetype(FONTE,s); W,H=1700,880; o=Image.new('RGB',(W,H),(134,158,104)); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for i,(r,n,nm,vivo) in enumerate(ORD):
        x=i*340
        if i%2: d.rectangle((x,0,x+339,H),fill=(122,142,92))
        p=f'{OUT}zumbi-{r}-{n}.png'; salvar(zumbi2(r),p); m=Image.open(p)
        d.text((x+14,6),str(n),font=f(42),fill='white'); d.text((x+80,22),nm,font=f(24),fill='white')
        cola(render(Image.open(Z+r+'.png'),ADULTO_Z,30,14,7.5),x+95,340); cola(render(Image.open(f'{OUT}{vivo}.png'),BEBE,30,14,8.5),x+255,340)
        cola(render(m,ZUMBI,30,16,17),x+165,680)
        for dx,yw,pt in((62,0,6),(165,90,8),(272,210,22)): cola(render(m,ZUMBI,yw,pt,8.5),x+dx,865)
    o.save(OUT+'zumbizinhos-rodada2.png')
