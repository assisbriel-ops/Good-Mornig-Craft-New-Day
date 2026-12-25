# Visor 3D ortografico para modelos do jogo (json). face(u,v) exata, com transparencia e z-buffer.
import json,os,numpy as np
from PIL import Image
AQ=os.path.dirname(os.path.abspath(__file__))+'/'
LUZ={'up':1.,'down':.55,'north':.82,'south':.82,'east':.66,'west':.66}
def cantos(f,a,b):   # canto uv(0,0), uv(1,0), uv(0,1) de cada face, como no jogo
    x0,y0,z0=a;x1,y1,z1=b
    return {'up':[(x0,y1,z0),(x1,y1,z0),(x0,y1,z1)],'down':[(x0,y0,z1),(x1,y0,z1),(x0,y0,z0)],
     'north':[(x1,y1,z0),(x0,y1,z0),(x1,y0,z0)],'south':[(x0,y1,z1),(x1,y1,z1),(x0,y0,z1)],
     'west':[(x0,y1,z0),(x0,y1,z1),(x0,y0,z0)],'east':[(x1,y1,z1),(x1,y1,z0),(x1,y0,z1)]}[f]
def elementos(modelo,tex):
    m=json.load(open(modelo)) if isinstance(modelo,str) else modelo;out=[]
    for e in m['elements']:
        for f,g in e['faces'].items(): out.append((f,np.array(cantos(f,e['from'],e['to']),float),g['uv'],tex))
    return out
def cubo(tex,topo,pos=(0,0,16)):
    p=np.array(pos,float);return [(f,np.array(cantos(f,p,p+16)),[0,0,16,16],topo if f in('up','down') else tex) for f in LUZ]
def render(faces,yaw=-35,pitch=30,esc=14,tam=(520,520),centro=(8,8,14),fundo=(168,196,214)):
    a,b=np.radians(yaw),np.radians(pitch)
    # camera olhando o lado norte (z menor) de frente quando yaw=0
    dirz=np.array([np.sin(a)*np.cos(b),-np.sin(b),np.cos(a)*np.cos(b)]);dirx=np.array([-np.cos(a),0,np.sin(a)]);diry=-np.cross(dirz,dirx)
    if diry[1]<0: diry=-diry
    W,H=tam;im=np.empty((H,W,3));im[:]=fundo;Z=np.full((H,W),1e9);yy,xx=np.mgrid[0:H,0:W]
    c=np.array(centro,float)
    for f,p,uv,t in faces:
        P=[(np.dot(q-c,dirx)*esc+W/2,-np.dot(q-c,diry)*esc+H/2,np.dot(q-c,dirz)) for q in p]
        o,u,v=[np.array(q) for q in P];u=u-o;v=v-o;det=u[0]*v[1]-u[1]*v[0]
        n={'up':(0,1,0),'down':(0,-1,0),'north':(0,0,-1),'south':(0,0,1),'east':(1,0,0),'west':(-1,0,0)}[f]
        if abs(det)<1e-6 or np.dot(n,dirz)>=0: continue
        dx,dy=xx+.5-o[0],yy+.5-o[1];s=(dx*v[1]-dy*v[0])/det;r=(dy*u[0]-dx*u[1])/det
        ok=(s>=0)&(s<1)&(r>=0)&(r<1);z=o[2]+s*u[2]+r*v[2]
        h,w=t.shape[:2];tx=np.clip(np.floor((uv[0]+s*(uv[2]-uv[0]))*w/16),0,w-1).astype(int);ty=np.clip(np.floor((uv[1]+r*(uv[3]-uv[1]))*h/16),0,h-1).astype(int)
        px=t[ty,tx];ok&=(px[...,3]>127)&(z<Z-1e-4);im[ok]=px[ok][:,:3]*LUZ[f];Z[ok]=z[ok]
    return Image.fromarray(np.uint8(np.clip(im,0,255)))
def ler(p): return np.array(Image.open(p).convert('RGBA'),float)
