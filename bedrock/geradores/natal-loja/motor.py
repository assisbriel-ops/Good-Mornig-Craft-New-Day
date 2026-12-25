"""Estudio 3D da GM: monta bichos, gente e blocos com as texturas do pacote, em pose, com perspectiva e luz macia.
Medidas do jogo Java (y para baixo, frente = -z). Caixa: (u,v, x,y,z, w,h,d, inflar, espelho). Parte: (pai, posicao, giro em graus, caixas)."""
import numpy as np
from PIL import Image
REPO='/home/user/good-mornig-craft-new-day/';TX=REPO+'assets/minecraft/textures/'
_c={}
def tex(n):
    if not isinstance(n,str):return n
    if n not in _c:
        a=np.array(Image.open(n if n.startswith('/') else TX+n+'.png').convert('RGBA'))
        if '/' in n and n.startswith('block') and a.shape[0]>a.shape[1]:a=a[:a.shape[1]]
        _c[n]=a
    return _c[n]
def R(x=0,y=0,z=0):
    x,y,z=np.radians([x,y,z]);c,s=np.cos,np.sin
    X=np.array([[1,0,0],[0,c(x),-s(x)],[0,s(x),c(x)]]);Y=np.array([[c(y),0,s(y)],[0,1,0],[-s(y),0,c(y)]]);Z=np.array([[c(z),-s(z),0],[s(z),c(z),0],[0,0,1]])
    return Z@Y@X
def caixa(b,t):
    "seis faces: (canto, lado u, lado v, textura, u, v, w, h, plana)"
    u,v,x,y,z,w,h,d=b[:8];i=b[8] if len(b)>8 else 0;m=b[9] if len(b)>9 else 0
    x0,y0,z0,x1,y1,z1=x-i,y-i,z-i,x+w+i,y+h+i,z+d+i
    if m:x0,x1=x1,x0
    P=lambda *p:np.array(p,float);pl=0 in(w,h,d)
    F=[(P(x0,y0,z0),P(x1,y0,z0),P(x0,y1,z0),u+d,v+d,w,h),(P(x0,y0,z1),P(x0,y0,z0),P(x0,y1,z1),u,v+d,d,h),(P(x1,y0,z0),P(x1,y0,z1),P(x1,y1,z0),u+d+w,v+d,d,h),
       (P(x1,y0,z1),P(x0,y0,z1),P(x1,y1,z1),u+2*d+w,v+d,w,h),(P(x0,y0,z1),P(x1,y0,z1),P(x0,y0,z0),u+d,v,w,d),(P(x0,y1,z1),P(x1,y1,z1),P(x0,y1,z0),u+d+w,v,w,d)]
    return [(A,B-A,C-A,t,a,b_,q,r,pl,m) for A,B,C,a,b_,q,r in F if q and r]
def montar(modelo,camadas,pose={},pos=(0,0,0),giro=(0,0,0),k=1,fora=(),so=None):
    """camadas: [(textura, modelo ou None)] - outra camada pode usar outro modelo com as mesmas partes"""
    o=[];G=R(*giro)*k;gp=np.array(pos,float)
    for t,mod in camadas:
        mod=mod or modelo;t=tex(t);M={}
        for n,(pai,of,rt,cx) in mod.items():
            p=pose.get(n,{});of=np.array(p.get('o',of),float)+np.array(p.get('d',(0,0,0)));rt=np.array(p.get('r',rt),float)+np.array(p.get('g',(0,0,0)))
            A,a=M[pai] if pai else (G,gp);M[n]=(A@R(*rt)*p.get('k',1),A@of+a)
            if n in fora or (so and n not in so):continue
            B,b=M[n]
            for c in cx:
                for f in caixa(c,t):o.append((B@f[0]+b,B@f[1],B@f[2])+f[3:])
    return o
def bloco(ts,x,y,z,s=16,tinta=None):
    "ts = (topo, lado[, frente]); canto de cima em x,y,z"
    o=[];top,lad=tex(ts[0]),tex(ts[1]);fr=tex(ts[2]) if len(ts)>2 else lad
    for i,f in enumerate(caixa((0,0,x,y,z,s,s,s),lad)):
        t=(fr,lad,lad,lad,top,tex(ts[3]) if len(ts)>3 else lad)[i];o.append(f[:3]+(t,0,0,t.shape[1],t.shape[0],False,0))
    return o
LUZ=np.array([-.42,-.80,-.62]);LUZ/=np.linalg.norm(LUZ)
def render(F,yaw=30,pitch=15,roll=0,dist=90,caber=None,tam=None,centro=None,foco=None,ss=3,amb=.80,dif=.27,luz=None,zoom=1,fundo=False):
    """caber=(w,h): devolve recortado no maior tamanho que cabe. tam=(w,h)+centro+foco(px por unidade a distancia dist): camera fixa."""
    L=LUZ if luz is None else np.array(luz)/np.linalg.norm(luz)
    V=R(0,0,roll)@R(pitch,0,0)@R(0,yaw,0);P=np.array([q for f in F for q in(f[0],f[0]+f[1],f[0]+f[2],f[0]+f[1]+f[2])])
    c=(P.min(0)+P.max(0))/2 if centro is None else np.array(centro,float)
    T=lambda p:V@(p-c)+[0,0,dist]
    G=[(T(f[0]),V@f[1],V@f[2])+f[3:] for f in F]
    def pinta(fo,W,H,cx,cy):
        zb=np.full((H,W),1e9);im=np.zeros((H,W,4));tr=[]
        for A,B,C,t,u,v,w,h,pl,mi in G:
            q=np.stack([A,A+B,A+C,A+B+C])
            if q[:,2].min()<1:continue
            N=np.cross(B,C);nl=np.linalg.norm(N)
            if nl<1e-9:continue
            s=q[:,:2]/q[:,2:]*fo+[cx,cy];lo=np.maximum(np.floor(s.min(0)).astype(int),0);hi=np.minimum(np.ceil(s.max(0)).astype(int)+1,[W,H])
            if (hi<=lo).any():continue
            X,Y=np.meshgrid(np.arange(lo[0],hi[0]),np.arange(lo[1],hi[1]));d=np.stack([(X+.5-cx)/fo,(Y+.5-cy)/fo,np.ones(X.shape)],-1)
            den=d@N;den=np.where(abs(den)<1e-9,1e-9,den);z=(N@A)/den;q_=d*z[...,None]-A
            cn=np.cross(C,N);bn=np.cross(N,B);r=q_@cn/(B@cn);e=q_@bn/(C@bn)
            zv=zb[lo[1]:hi[1],lo[0]:hi[0]];ok=(r>=0)&(r<1)&(e>=0)&(e<1)&(z>0)&(z<zv-1e-4)
            if not ok.any():continue
            px=t[np.clip(v+(e[ok]*h).astype(int),0,t.shape[0]-1),np.clip(u+(r[ok]*w).astype(int),0,t.shape[1]-1)].astype(float)
            n=N/nl;n=n if n@A<0 else -n;f=amb+dif*max(0,n@L)
            yy,xx=Y[ok],X[ok];zz=z[ok]
            op=px[:,3]>=250;co=np.clip(px[:,:3]*f,0,255)
            im[yy[op],xx[op],:3]=co[op];im[yy[op],xx[op],3]=255;zb[yy[op],xx[op]]=zz[op]
            tp=(px[:,3]>8)&~op
            if tp.any():tr.append((zz[tp].mean(),yy[tp],xx[tp],zz[tp],co[tp],px[tp,3]/255))
        for _,y,x,z,co,al in sorted(tr,key=lambda m:-m[0]):
            k=z<zb[y,x];y,x,co,al=y[k],x[k],co[k],al[k][:,None];b=im[y,x];ab=b[:,3:]/255;ao=al+ab*(1-al)
            im[y,x,:3]=(co*al+b[:,:3]*ab*(1-al))/ao;im[y,x,3]=ao[:,0]*255
        return im
    def reduz(im):
        H,W=im.shape[0]//ss*ss,im.shape[1]//ss*ss;im=im[:H,:W].copy();im[...,:3]*=im[...,3:]/255
        o=im.reshape(H//ss,ss,W//ss,ss,4).mean((1,3));o[...,:3]=np.where(o[...,3:]>0,o[...,:3]*255/np.maximum(o[...,3:],1e-6),0)
        return Image.fromarray(np.clip(np.rint(o),0,255).astype(np.uint8),'RGBA')
    if tam:return reduz(pinta(foco*dist*ss,tam[0]*ss,tam[1]*ss,tam[0]*ss/2,tam[1]*ss/2))
    Q=np.array([p for g in G for p in(g[0],g[0]+g[1],g[0]+g[2],g[0]+g[1]+g[2])]);s=Q[:,:2]/Q[:,2:];a,b=s.min(0),s.max(0)
    f0=300/max(b-a);i=pinta(f0,304,304,2-a[0]*f0,2-a[1]*f0)[...,3]>0;y,x=np.where(i)
    a,b=(np.array([x.min(),y.min()])-2)/f0+a,(np.array([x.max()+1,y.max()+1])-2)/f0+a
    f=min((caber[0]-1)/(b[0]-a[0]),(caber[1]-1)/(b[1]-a[1]))*zoom;W,H=[int(np.ceil(q)) for q in (b-a)*f+1]
    return reduz(pinta(f*ss,W*ss,H*ss,(.5-a[0]*f)*ss,(.5-a[1]*f)*ss))
