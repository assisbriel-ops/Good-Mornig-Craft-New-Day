"""Moldes dos piglins e zumbis, adultos e bebes (medidas do Java 26.1, textura 64x64)."""
import sys; sys.path.insert(0,'/mnt/project-files/filhotes/floresta'); sys.dont_write_bytecode=True
from pintor import *
import re
Z=(0,0,0)
def T(n,pos,rot,cx,pai=None): return (n,pai,pos,rot,[cx] if isinstance(cx[0][0],(int,float)) else cx)
def _hum(bE,pE,esp,br=0,inf=0,chapeu=True):
    c=arvore([T('cabeca',(0,0,0),Z,((0,0),(-4,-8,-4),(8,8,8))),*([T('chapeu',(0,0,0),Z,((32,0),(-4,-8,-4),(8,8,8)))] if chapeu else []),T('corpo',(0,0,0),Z,((16,16),(-4,0,-2),(8,12,4))),
     T('bracoD',(-5,2,0),(br,0,0),((40,16),(-3,-2,-2),(4,12,4))),T('bracoE',(5,2,0),(br,0,0),(bE,(-1,-2,-2),(4,12,4))),
     T('pernaD',(-1.9,12,0),Z,((0,16),(-2,0,-2),(4,12,4))),T('pernaE',(1.9,12,0),Z,(pE,(-2,0,-2),(4,12,4)))])
    for k in c:
        if esp and k['n'] in('bracoE','pernaE'): k['esp']=1
        if k['n']=='chapeu': k['inf']=.5+inf
        elif inf: k['inf']=inf
    return c
def ZUMBI(br=0): return _hum((40,16),(0,16),1,br)
def AFOGADO(br=0,inf=0): return _hum((32,48),(16,48),0,br,inf)
_o=.5236
PIGLIN=[k for k in _hum((32,48),(16,48),0,0) if k['n'] not in('cabeca','chapeu')]+arvore([T('cabeca',(0,0,0),Z,[((0,0),(-5,-8,-4),(10,8,8)),((31,1),(-2,-4,-5),(4,4,1)),((2,4),(2,-2,-5),(1,2,1)),((2,0),(-3,-2,-5),(1,2,1))]),
 T('orelhaE',(4.5,-6,0),(0,0,-_o),((51,6),(0,0,-2),(1,5,4)),'cabeca'),T('orelhaD',(-4.5,-6,0),(0,0,_o),((39,6),(-1,0,-2),(1,5,4)),'cabeca')])
_b=.6109+.0873
PIGLINHO=arvore([T('corpo',(0,18,-.5),Z,((0,13),(-3,-3,-1),(6,5,3))),T('cabeca',(0,15,0),Z,((0,0),(-4.5,-6,-3.5),(9,6,7))),T('focinho',(0,15,0),Z,((21,30),(-1.5,-3,-4.5),(3,3,1))),
 T('orelhaE',(5.2,12.75,0),(0,0,-_b),((0,21),(-.5,-3,-2),(1,6,4))),T('orelhaD',(-5.2,12.75,0),(0,0,_b),((18,13),(-.5,-3,-2),(1,6,4))),
 T('bracoE',(4,15,0),Z,((28,13),(-1,0,-1.5),(2,5,3))),T('bracoD',(-4,15,0),Z,((10,30),(-1,0,-1.5),(2,5,3))),
 T('pernaD',(-1.5,20,0),Z,((22,23),(-1.5,0,-1.5),(3,4,3))),T('pernaE',(1.5,20,0),Z,((10,23),(-1.5,0,-1.5),(3,4,3)))])
def ZUMBINHO(br=0,inf=0):
    c=arvore([T('corpo',(0,17.5,0),Z,((16,16),(-2,-2.5,-1),(4,5,2))),T('cabeca',(0,15.25,0),Z,((3,3),(-3,-6.25,-3),(6,6,6))),T('chapeu',(0,15.25,0),Z,((35,3),(-3,-6.15,-3),(6,6,6))),
     T('bracoD',(-3,15.5,0),(br,0,0),((36,16),(-1,-.5,-1),(2,5,2))),T('bracoE',(3,15.5,0),(br,0,0),((28,16),(-1,-.5,-1),(2,5,2))),
     T('pernaD',(-1,20,0),Z,((8,16),(-1,0,-1),(2,4,2))),T('pernaE',(1,20,0),Z,((0,16),(-1,0,-1),(2,4,2)))])
    for k in c:
        if k['n']=='chapeu': k['inf']=.25
        elif inf: k['inf']=inf
    return c

# previa: orelha do lado da camera passa na frente da cabeca, e a parte dela que fica dentro da cabeca some (como no jogo)
import inspect, render3d as _r
_ns=dict(vars(_r)); exec(inspect.getsource(_r.render).replace("np.mean([m[2] for m in k])","np.mean([m[2] for m in k])+c.get('bias',0)"),_ns); render=_ns['render']
def previa(im,molde,yaw):
    im=im.copy(); px=im.load(); out=[]
    cab=[c for c in molde if c['n']=='cabeca']; oculta=any(c['n']=='chapeu' and c['uv'][1]>=64 for c in molde) and px[43,67][3]>0
    for c in molde:
        c=dict(c)
        if c['n'].startswith('orelha'):
            if (c['n'][-1]=='E')==(np.sin(np.radians(yaw))<-1e-3) and abs(np.sin(np.radians(yaw)))>.01: c['bias']=-4
            k=cab[0]; (hx,hy,hz),(hw,hh,hd)=k['o'],k['s']; Mi=np.linalg.inv(k['M'])
            for (u,v),(w,h),o,di,dj,n in faces(c):
                for j in range(h):
                    for i in range(w):
                        q=(Mi@c['M']@np.r_[o+di*(i+.5)+dj*(j+.5),1])[:3]
                        if hx<q[0]<hx+hw and hy<q[1]<hy+hh and hz<q[2]<hz+hd: px[u+i,v+j]=(0,0,0,0)
        if oculta and c['n']=='cabeca':
            u,v=c['uv']
            for x in range(6):
                for y in range(6): px[u+6+x,v+y]=(0,0,0,0)
            for x in range(24): px[u+x,v+6]=(0,0,0,0)
        out.append(c)
    return im,out
