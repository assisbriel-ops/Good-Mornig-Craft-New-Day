"""Pecas de coral do nautilo zumbi (ZombieNautilusCoralModel, jogo 26.4.1), no mesmo eixo do molde.py."""
from molde import *
def _M(*passos):                                           # cada passo: (dx,dy,dz[,ry,rz]) como no jogo (y para baixo)
    M=np.eye(4)
    for p in passos:
        dx,dy,dz,ry,rz=(*p,0,0)[:5];cy,sy,cz,sz=np.cos(ry),np.sin(ry),np.cos(rz),np.sin(rz)
        T=np.eye(4);T[:3,3]=dx,dy,dz;T[:3,:3]=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]]);M=M@T
    F=np.diag([1,-1,1,1.]);R=F@M@F;R[:3,3]+=(0,8,-1);return R
_C=(8,4.5,-8);Q=.7854
def _p(n,uv,o,s,*passos): return dict(n=n,uv=uv,o=(o[0],-(o[1]+s[1]),o[2]),s=s,M=_M(_C,*passos))
PECAS=[_p('amarelo',(0,85),(-4.5,-3.5,0),(6,8,0),(0,-11,11),(0,0,2,-Q)),_p('amarelo',(0,85),(-4.5,-3.5,0),(6,8,0),(0,-11,11),(0,0,0,Q)),
 _p('rosa',(-8,94),(-4.5,4.5,0),(6,0,8),(-12.5,-18,11)),_p('rosa',(-8,94),(-3,0,-4),(6,0,8),(-12.5,-18,11),(-1.5,4.5,4,0,2*Q)),
 _p('azul',(0,102),(-3.5,-5.5,0),(5,10,0),(-14,0,5.5),(0,0,-2,Q)),_p('azul',(0,102),(-3.5,-5.5,0),(5,10,0),(-14,0,5.5),(0,0,0,-Q)),
 _p('vermelho',(0,112),(-2.5,-5.5,0),(4,10,0),(0,0,0),(-.5,-1,1.5,-.829)),_p('vermelho',(0,112),(-4.5,-5.5,0),(6,10,0),(0,0,0),(0,0,0,Q))]
CORAL=NAUTILO+PECAS
