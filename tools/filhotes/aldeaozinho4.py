"""Aldeaozinhos da 26.1, rodada 4: selva com o cabelo de tigela (7), savana com os dois risquinhos no alto como o pai, pantano com o penteado do pai.
O penteado vem das mesmas fileiras do adulto, reduzidas de 10 para 8. Rodar na raiz do repositorio."""
import sys; sys.path.insert(0,'/mnt/project-files/bebes/aldeao'); sys.dont_write_bytecode=True
import aldeaozinho3 as t3; from aldeaozinho3 import *
def cabeca4(r):
    if r=='jungle': return cabeca(2)
    cb,ch=cabeca(1); f=cb['frente'][0]; f[0]=f[1]=P8
    if r=='savanna': cb['cima']=[P8,'pppHHHpp',P8,'ppHHHppp',P8,P8,P8]
    if r=='swamp':
        cb['cima']=['HHHHHHHH']*7; f[0]='HHHHHHHH'; f[1]='HHHppppp'; f[2]='Hppppppp'
        cb['dir']=(['HHHHHHH','HHHHHHH','pppHHHH']+[P7]*5,lz); cb['tras']=(['HHHHHHHH']*4+[P8]*4,lz)
    return cb,ch
def bebe4(r,seed=7):
    velho=t3.cabeca; t3.cabeca=lambda op:cabeca4(r)
    try: return t3.bebe(r,seed)
    finally: t3.cabeca=velho
ORD4=(('jungle',18,'selva'),('savanna',19,'savana'),('swamp',20,'pântano'))
if __name__=='__main__':
    f=lambda s:ImageFont.truetype(FONTE,s); W,H=1500,900; o=Image.new('RGB',(W,H),(134,158,104)); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for i,(r,n,nm) in enumerate(ORD4):
        x=i*500
        if i%2: d.rectangle((x,0,x+499,H),fill=(122,142,92))
        p=f'{OUT}{r}-{n}.png'; salvar(bebe4(r),p); m=Image.open(p); a=Image.open(A+f'type/{r}.png')
        d.text((x+14,6),str(n),font=f(42),fill='white'); d.text((x+80,22),nm,font=f(24),fill='white')
        for cx,yw,pt in((100,30,22),(250,90,14),(400,210,22)): cola(render(a,ADULTO,yw,pt,7),x+cx,330)
        cola(render(m,BEBE,30,18,18),x+250,690)
        for cx,yw,pt in((90,0,6),(250,90,8),(410,210,24)): cola(render(m,BEBE,yw,pt,9),x+cx,885)
    o.save(OUT+'aldeaozinhos-rodada4.png')
