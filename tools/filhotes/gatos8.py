from gatos6 import *
from gatos6 import _w,_rosa,_olho,_f
pt=np.vstack([_f('black')['O'],px('horse/horse_black',(.28,.46),(0,.004))]); noite=px('bat',(.24,.52),(.015,.09),(-110,-50))
nova('preto29',O=(pt,.345),D=(pt,.30)); nova('preto30',O=(noite,.355),D=(noite,.31))
for r in('preto29','preto30'): FAM[r].update(E=ambar,A=ambar,M=np.array([z for z in(pt if r=='preto29' else noite) if .36<oklab(z[None])[0,0]<.42]),X=_olho); BT[r]['M']=.42
GRAO.update(preto29=.8,preto30=.8)
def preto(canto):
    def m(k,p,f,i,j,y,x):
        if k=='cabeca' and f==0 and j==1:
            if i in(1,3): return 'X' if canto else 'E'
            if canto and i in(0,4): return 'A'
        a=rosto(k,f,i,j)
        if a: return a
        if k=='focinho': return 'M' if f==0 else 'O'
        if k=='orelha': return 'M' if f==0 else 'O'
        return 'D' if k=='rabo2' and j>4 or k in('tras','frente') and f<4 and j>=(8 if k=='frente' else 4) else 'O'
    return m
def bp(canto): return [(x,y,[s.replace('W','M') for s in g],z) for x,y,g,z in gato(liso(5,4),(liso(4,4),liso(4,4)),['OOOOO','AXOXA' if canto else 'OEOEO','OOOOO','OOOOO'],dict(queixo=liso(5,4,'D'),nuca=liso(5,4)),
 liso(4,7),(liso(7,3),liso(7,3)),liso(4,3),liso(4,3),liso(4,7,'D'),'DDOOO',[['OOOOOO','DDDDDD']]*4,['OOO','MPM','MMM','DDD'],'OM')]
ops8={29:('preto29',preto(False),bp(0),'preto, olhos âmbar'),30:('preto30',preto(True),bp(1),'preto azulado, canto do olho âmbar')}
if __name__=='__main__':
    casal(ops8,((29,30),),'gatos-rodada8.png')
    im=np.asarray(Image.open(OUT+'gatos-rodada8.png')).copy(); im[(im==[136,158,104]).all(-1)]=[196,212,168]; o=Image.fromarray(im); d=ImageDraw.Draw(o)
    F=lambda t:ImageFont.truetype(FONTE,t); d.rectangle((0,0,1500,80),fill=(196,212,168))
    for n,x in((29,0),(30,750)): d.text((x+20,12),str(n),font=F(44),fill=(50,60,40)); d.text((x+95,28),ops8[n][3],font=F(24),fill=(50,60,40))
    o.save(OUT+'gatos-rodada8.png')
