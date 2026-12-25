"""Motorzinho isometrico: bonecos e blocos da GM desenhados em pixel art pequena."""
import numpy as np, sys, os
from PIL import Image
R='/home/user/good-mornig-craft-new-day/'
sys.path.insert(0,R+'tools')
from gm_tools import colormap
T=R+'assets/minecraft/textures/'
UI=R+'bedrock/pacote/textures/ui/'
SPR=T+'gui/sprites/'
def ab(p): return np.asarray(Image.open(p).convert('RGBA')).astype(float)
def tex(n):
    a=ab(T+n+'.png')
    return a[:a.shape[1]] if a.shape[0]>a.shape[1] else a
def tint(a,c): b=a.copy(); b[...,:3]*=np.asarray(c)/255; return b
def sobre(a,b):
    al=b[...,3:]/255; o=a.copy(); o[...,:3]=a[...,:3]*(1-al)+b[...,:3]*al; o[...,3]=np.maximum(a[...,3],b[...,3]); return o
G=colormap('grass','floresta'); GF=colormap('foliage','floresta')
_c={}
def bloco(n):
    """(topo, lado esquerdo, lado direito)"""
    if n in _c: return _c[n]
    if n=='grama':
        l=sobre(tex('block/grass_block_side'),tint(tex('block/grass_block_side_overlay'),G)); r=(tint(tex('block/grass_block_top'),G),l,l)
    elif n=='bancada': r=(tex('block/crafting_table_top'),tex('block/crafting_table_front'),tex('block/crafting_table_side'))
    elif n=='tnt': r=(tex('block/tnt_top'),tex('block/tnt_side'),tex('block/tnt_side'))
    elif os.path.exists(T+f'block/{n}_top.png'): r=(tex(f'block/{n}_top'),tex(f'block/{n}') if os.path.exists(T+f'block/{n}.png') else tex(f'block/{n}_side'),)*1; r=(r[0],r[1],r[1])
    else: r=(tex('block/'+n),)*3
    _c[n]=r; return r
def Rx(d): a=np.radians(d);c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(d): a=np.radians(d);c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(d): a=np.radians(d);c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
class Cena:
    def __init__(s,w,h,ox,oy,esc=1.08,S=4,yaw=45,pitch=30):
        """ox,oy: onde cai a origem do mundo, em pixels"""
        s.w,s.h,s.S=w,h,S; s.o=(ox*S,oy*S); s.e=esc*S
        a,p=np.radians(yaw),np.radians(pitch)
        s.X=np.array([np.cos(a),0,np.sin(a)]); D=np.array([-np.sin(a),0,np.cos(a)])
        s.Y=np.array([0,np.cos(p),0])-D*np.sin(p); s.Z=D*np.cos(p)+np.array([0,np.sin(p),0])
        s.c=np.zeros((h*S,w*S,4)); s.z=np.full((h*S,w*S),-1e9)
    def quad(s,P,U,V,t,luz=None,dz=0):
        """P canto superior esquerdo da textura; U,V arestas (largura, altura)"""
        P,U,V=map(np.asarray,(P,U,V)); n=np.cross(V,U).astype(float)
        if n@s.Z<=1e-6: return
        n/=np.linalg.norm(n)
        if luz is None: luz=.98+.24*max(n[1],0)-.20*max(n@np.array([.0,0,1.]),0)+.12*max(-n[0],0)-.12*max(-n[1],0)
        f=lambda q:np.array([q@s.X*s.e,-(q@s.Y)*s.e])
        p=f(P)+s.o;u=f(U);v=f(V); m=np.array([[u[0],v[0]],[u[1],v[1]]])
        if abs(np.linalg.det(m))<1e-6:return
        im=np.linalg.inv(m); cs=np.array([p,p+u,p+v,p+u+v]); a=np.floor(cs.min(0)).astype(int);b=np.ceil(cs.max(0)).astype(int)+1
        x0,y0=max(a[0],0),max(a[1],0);x1,y1=min(b[0],s.w*s.S),min(b[1],s.h*s.S)
        if x1<=x0 or y1<=y0:return
        yy,xx=np.mgrid[y0:y1,x0:x1]; q=np.stack([xx+.5-p[0],yy+.5-p[1]],-1)@im.T
        k=(q>=-1e-4).all(-1)&(q<1+1e-4).all(-1); h,w=t.shape[:2]
        tx=np.clip((q[...,0]*w).astype(int),0,w-1);ty=np.clip((q[...,1]*h).astype(int),0,h-1)
        co=t[ty,tx]; z=P@s.Z+q[...,0]*(U@s.Z)+q[...,1]*(V@s.Z)+dz
        k&=(co[...,3]>127)&(z>s.z[y0:y1,x0:x1])
        co=co.copy(); co[...,:3]=np.clip(co[...,:3]*luz,0,255); co[...,3]=255
        s.c[y0:y1,x0:x1][k]=co[k]; s.z[y0:y1,x0:x1][k]=z[k]
    def caixa(s,lo,hi,faces,M=None,t0=(0,0,0),dz=0):
        """faces: dict topo,base,dir(-x),frente(+z),esq(+x),tras"""
        M=np.eye(3) if M is None else M; t0=np.asarray(t0,float); (a,b,c),(d,e,f)=lo,hi; w,h,l=d-a,e-b,f-c
        F={'topo':((a,e,c),(w,0,0),(0,0,l)),'base':((a,b,f),(w,0,0),(0,0,-l)),'dir':((a,e,c),(0,0,l),(0,-h,0)),
           'frente':((a,e,f),(w,0,0),(0,-h,0)),'esq':((d,e,f),(0,0,-l),(0,-h,0)),'tras':((d,e,c),(-w,0,0),(0,-h,0))}
        for k,(P,U,V) in F.items():
            if faces.get(k) is None: continue
            s.quad(M@np.array(P,float)+t0,M@np.array(U,float),M@np.array(V,float),faces[k],dz=dz)
    def cubo(s,pos,n,lado=16,quebra=None,M=None):
        t,l,r=bloco(n)
        if quebra is not None:
            q=tex(f'block/destroy_stage_{quebra}'); al=q[...,3:]/255; m=lambda x:np.concatenate([x[...,:3]*(1-al)+np.minimum(x[...,:3]*q[...,:3]/110,255)*al,x[...,3:]],-1); t,l,r=map(m,(t,l,r))
        s.caixa((0,0,0),(lado,)*3,dict(topo=t,dir=l,frente=r,esq=r,tras=l,base=l),M,pos)
    def chao(s,pos,lado,cor,oval=False):
        n=32; a=np.zeros((n,n,4)); a[...,:3]=cor; yy,xx=np.mgrid[:n,:n]-15.5
        if oval: a[...,3]=255*((yy**2+xx**2)<15.5**2)
        else: a[...,3]=255*(np.maximum(abs(yy),abs(xx))>13.4)
        s.quad(np.array(pos,float),(lado,0,0),(0,0,lado),a,luz=1)
    def sai(s,lim=.5):
        S=s.S; a=s.c.reshape(s.h,S,s.w,S,4); al=(a[...,3:]>0).astype(float); n=al.sum((1,3))
        c=(a[...,:3]*al).sum((1,3))/np.maximum(n,1); o=np.zeros((s.h,s.w,4)); o[...,:3]=c; o[...,3]=255*(n[...,0]>=S*S*lim)
        o[o[...,3]==0]=0; return Image.fromarray(np.rint(o).clip(0,255).astype(np.uint8),'RGBA')
def pele(nome='slim/alex'):
    a=ab(T+f'entity/player/{nome}.png')
    a[...,:3]=255*(a[...,:3]/255)**.82   # clareia: a dica fica sobre painel escuro
    return a
def _uv(sk,u,v,w,h,d):
    c=lambda x,y,W,H:sk[y:y+H,x:x+W]
    return dict(topo=c(u+d,v,w,d),base=c(u+d+w,v,w,d),dir=c(u,v+d,d,h),frente=c(u+d,v+d,w,h),esq=c(u+d+w,v+d,d,h),tras=c(u+2*d+w,v+d,w,h))
def boneco(cn,sk,pos=(0,0,0),yaw=-14,lean=0,head=(0,0),ra=(0,0),la=(0,0),rl=(0,0),ll=(0,0),e=1.25,segura=None,slim=True,agacha=0,piv=0,rolo=0,cab=1.18):
    """angulos em graus; + = para a frente. segura: (bloco,lado) na mao direita"""
    A=3 if slim else 4; B=Ry(yaw)*e; pos=np.array(pos,float)
    Q=Rx(-0)@np.eye(3); corpo=Rx(lean)@Rz(rolo); base=np.array([0,12-agacha,0.])
    # corpo inclina a partir do quadril; com piv=1 as pernas inclinam junto
    def peca(u,v,w,h,d,piv_l,off,M,inf=0,ov=None,extra=None,k=1):
        p=base+corpo@(np.array(piv_l,float)); N=corpo@M*k
        lo=np.array(off,float);hi=lo+[w,h,d]
        cn.caixa(lo,hi,_uv(sk,u,v,w,h,d),B@N,pos+B@p)
        if ov: cn.caixa(lo-.3,hi+.3,_uv(sk,ov[0],ov[1],w,h,d),B@N,pos+B@p)
        if extra: extra(B@N,pos+B@p)
    pern=corpo if piv else np.eye(3)
    for (u,v,ov,x,g) in((0,16,(0,32),-2,rl),(16,48,(0,48),2,ll)):
        N=pern@Rx(-g[0])@Rz(g[1]); lo=np.array([-2,-12+agacha*.6,-2.]);hi=np.array([2,0,2.]); p=base+pern@np.array([x,0,-lean*.0])
        for o,i in(((u,v),0),(ov,.25)):
            cn.caixa(lo-i,hi+i*np.array([1,0,1]),_uv(sk,*o,4,12,4),B@N,pos+B@p)
    peca(16,16,8,12,4,(0,0,0),(-4,0,-2),np.eye(3),ov=(16,32))
    peca(0,0,8,8,8,(0,12,0),(-4,0,-4),Ry(head[1])@Rx(head[0])@Rx(-lean*.6),ov=(32,0),k=cab)
    def seg(M,t):
        b,l=segura; tt,l1,r1=bloco(b); cn.caixa((-l/2-A/2,-10-l*.7,-l/2+1),(l/2-A/2,-10+l*.3,l/2+1),dict(topo=tt,dir=l1,frente=r1,esq=r1,tras=l1,base=l1),M,t)
    peca(40,16,A,12,4,(-4,10,0),(-A,-10,-2),Rx(-ra[0])@Rz(-ra[1]),ov=(40,32),extra=seg if segura else None)
    peca(32,48,A,12,4,(4,10,0),(0,-10,-2),Rx(-la[0])@Rz(la[1]),ov=(48,48))
