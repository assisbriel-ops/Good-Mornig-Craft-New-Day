"""Moldes da 26.1 (medidas do Java): tatu, tatuzinho, camelo e camelinho."""
import sys; sys.path.insert(0,'/mnt/project-files/filhotes/floresta'); sys.dont_write_bytecode=True
from pintor import *
Z=(0,0,0)
def T(n,pos,rot,cx,pai=None): return (n,pai,pos,rot,cx)
def arr(ps,inf={},esp=()):
    m=arvore(ps)
    for c in m:
        if c['n'] in inf: c['inf']=inf[c['n']]
        if c['n'] in esp: c['esp']=1
    return m
def par(uv,x,y,z,o,s,n='p'): return T(n,(x,y,z),Z,[(uv,o,s)])
_a=((-1,0,-1),(2,3,2)); _b=((-1,0,-1),(2,2,2))
TATU=arr([T('casco',(0,21,4),Z,[((0,20),(-4,-7,-10),(8,8,12))]),T('corpo',(0,21,4),Z,[((0,40),(-4,-7,-10),(8,8,12))]),T('rabo',(0,-3,1),(.5061,0,0),[((44,53),(-.5,-.0865,.0933),(1,6,1))],'corpo'),
 T('c',(0,-2,-11),Z,[],'corpo'),T('cabeca',Z,(-.3927,0,0),[((43,15),(-1.5,-1,-1),(3,5,2))],'c'),T('o1',(-1,-1,0),Z,[],'c'),T('orelha1',(-.5,0,-.6),(.1886,-.3864,-.0718),[((43,10),(-2,-3,0),(2,5,0))],'o1'),
 T('o2',(1,-2,0),Z,[],'c'),T('orelha2',(.5,1,-.6),(.1886,.3864,.0718),[((47,10),(0,-3,0),(2,5,0))],'o2'),
 par((51,31),-2,21,4,*_a),par((42,31),2,21,4,*_a),par((51,43),-2,21,-4,*_a),par((42,43),2,21,-4,*_a)],dict(casco=.3))
TATU_BOLA=arr([par((0,0),0,24,0,(-5,-10,-6),(10,10,10))])
TATUZINHO=arr([T('casco',(0,20,.5),Z,[((0,0),(-2.5,-2,-3.5),(5,4,7))]),T('corpo',(0,20,.5),Z,[((0,11),(-2.5,-2,-3),(5,4,6))]),T('r',(0,0,3.4),Z,[],'corpo'),
 T('rabo',(0,1.5,1),(-1.0472,0,0),[((22,11),(-.5,-.5,-2),(1,1,4))],'r'),T('c',(0,0,-3.2),Z,[],'corpo'),T('cabeca',Z,(.7417649,0,0),[((20,17),(-1,-2,-4),(2,2,4))],'c'),
 T('orelha2',(-1,-2,-.3),(-.4363,-.1134,.0524),[((28,8),(-1.8,-2,0),(2,3,0))],'cabeca'),T('orelha1',(1,-2,-.3),(-.4363,.1134,-.0524),[((28,8),(-.2,-2,0),(2,3,0))],'cabeca'),
 par((20,27),-1.5,22,2.5,*_b,'perna2'),par((20,27),1.5,22,2.5,*_b,'perna1'),par((20,23),1.5,22,-1.5,*_b,'perna3'),par((24,0),-1.5,22,-1.5,*_b,'perna4')],dict(casco=.3),('orelha2','perna2','perna4'))
BOLINHA=arr([par((0,25),0,20.7,.5,(-3,-3,-3),(6,6,6),'bola')],dict(bola=.3))
_c=((-2.5,2,-2.5),(5,21,5)); _d=((-1.5,-.5,-1.5),(3,13,3))
CAMELO=arr([T('corpo',(0,4,9.5),Z,[((0,25),(-7.5,-12,-23.5),(15,12,27))]),T('corcova',(0,-12,-10),Z,[((74,0),(-4.5,-5,-5.5),(9,5,11))],'corpo'),T('rabo',(0,-9,3.5),Z,[((122,0),(-1.5,0,0),(3,14,0))],'corpo'),
 T('cab',(0,-3,-19.5),Z,[((60,24),(-3.5,-7,-15),(7,8,19)),((21,0),(-3.5,-21,-15),(7,14,7)),((50,0),(-2.5,-21,-21),(5,5,6))],'corpo'),T('o1',(2.5,-21,-9.5),Z,[((45,0),(-.5,.5,-1),(3,1,2))],'cab'),T('o2',(-2.5,-21,-9.5),Z,[((67,0),(-2.5,.5,-1),(3,1,2))],'cab'),
 par((58,16),4.9,1,9.5,*_c),par((94,16),-4.9,1,9.5,*_c),par((0,0),4.9,1,-10.5,*_c),par((0,26),-4.9,1,-10.5,*_c)])
CAMELINHO=arr([T('corpo',(0,7,0),Z,[((0,14),(-4.5,-4,-8),(9,8,16))]),T('rabo',(0,-1.5,8.05),Z,[((50,38),(-1.5,-.5,0),(3,9,0))],'corpo'),T('c',(0,1,-7.5),Z,[],'corpo'),
 T('pescoco',Z,Z,[((20,0),(-2.5,-3,-7.5),(5,5,7))],'c'),T('cabeca',Z,Z,[((0,0),(-2.5,-12,-7.5),(5,9,5))],'c'),T('focinho',Z,Z,[((0,14),(-2.5,-12,-10.5),(5,4,3))],'c'),
 T('orelha1',(-2.5,-11,-4),Z,[((37,0),(-3,-.5,-1),(3,1,2))],'c'),T('orelha2',(2.5,-11,-4),Z,[((47,0),(0,-.5,-1),(3,1,2))],'c'),
 par((36,14),-3,11.5,-5.5,*_d,'perna1'),par((48,14),3,11.5,-5.5,*_d,'perna2'),par((12,38),3,11.5,5.5,*_d,'perna3'),par((0,38),-3,11.5,5.5,*_d,'perna4')])
if __name__=='__main__':
    E='assets/minecraft/textures/entity/'; o=Image.new('RGB',(1900,1000),(130,155,110)); I=Image.open; q='/tmp/v/'+E
    for l,L in enumerate((((E+'armadillo.png',TATU,14,35),(E+'armadillo.png',TATU,11,0),(E+'armadillo.png',TATU,11,90),(E+'armadillo.png',TATU_BOLA,11,35),(q+'armadillo/armadillo_baby.png',TATUZINHO,22,35),(q+'armadillo/armadillo_baby.png',BOLINHA,16,35)),
        ((E+'camel/camel.png',CAMELO,7.5,35),(E+'camel/camel.png',CAMELO,6,0),(E+'camel/camel.png',CAMELO,6,90),(E+'camel/camel.png',CAMELO,5,215),(q+'camel/camel_baby.png',CAMELINHO,11,35),(q+'camel/camel_baby.png',CAMELINHO,9,90)))):
        for k,(p,m,e,y) in enumerate(L): r=render(I(p),m,y,18,e); o.paste(r,(10+315*k,10+440*l),r)
    o.save('/tmp/v/b.png')
