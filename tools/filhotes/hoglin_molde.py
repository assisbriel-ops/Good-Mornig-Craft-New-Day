"""Molde do hoglin (igual na 1.21.1 e na 26.1; medidas do Java)."""
import sys; sys.path.insert(0,'/mnt/project-files/filhotes/floresta'); sys.dont_write_bytecode=True
from pintor import *
Z=(0,0,0)
def T(n,pos,rot,cx,pai=None): return (n,pai,pos,rot,[cx])
HOGLIN=arvore([T('corpo',(0,7,0),Z,((1,1),(-8,-7,-13),(16,14,26))),T('crina',(0,-14,-7),Z,((90,33),(0,0,-9),(0,10,19)),'corpo'),
 T('cabeca',(0,2,-12),(.87266463,0,0),((61,1),(-7,-3,-19),(14,6,19))),T('orelha1',(-6,-2,-3),(0,0,-.6981317),((1,1),(-6,-1,-2),(6,1,4)),'cabeca'),T('orelha2',(6,-2,-3),(0,0,.6981317),((1,6),(0,-1,-2),(6,1,4)),'cabeca'),
 T('presa1',(-7,2,-12),Z,((10,13),(-1,-11,-1),(2,11,2)),'cabeca'),T('presa2',(7,2,-12),Z,((1,13),(-1,-11,-1),(2,11,2)),'cabeca'),
 T('pf1',(-4,10,-8.5),Z,((66,42),(-3,0,-3),(6,14,6))),T('pf2',(4,10,-8.5),Z,((41,42),(-3,0,-3),(6,14,6))),T('pt1',(-5,13,10),Z,((21,45),(-2.5,0,-2.5),(5,11,5))),T('pt2',(5,13,10),Z,((0,45),(-2.5,0,-2.5),(5,11,5)))])
if __name__=='__main__':
    E='assets/minecraft/textures/entity/'; o=Image.new('RGB',(1500,1700),(150,130,120))
    for l,p in enumerate((E+'hoglin/hoglin.png','/tmp/v/'+E+'hoglin/hoglin.png',E+'hoglin/zoglin.png')):
        for k,(y,e) in enumerate(((35,10),(0,8),(90,8),(215,8))): r=render(Image.open(p),HOGLIN,y,18,e); o.paste(r,(10+370*k,10+390*l),r)
    m=Image.open(E+'hoglin/hoglin.png').convert('RGBA').resize((896,448),0); o.paste(m,(10,1200),m); o.save('/tmp/v/h.png')
