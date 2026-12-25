import sys; sys.path.insert(0,'tools/pinturas')
from base27 import *
def abre(c,a=.15,k=1.,dl=0,n=7):
    """rampa em volta da cor media de uma textura GM (ou de um pixel hex da GM)"""
    m=(H(c) if c[0]=='#' else ramp('block/'+c).mean(0)).copy(); m[1:]*=k; o=np.repeat(m[None],n,0); s=np.linspace(-1,1,n); o[:,0]+=a*s+dl; o[:,2]+=.012*s; return o
def mix(a,b,f): return a*(1-f)+b*f
class T(Tela):
    def __init__(s,w,h,seed=1):
        super().__init__(w,h,seed); s.X,s.Y=s.xx,s.yy; s.r=np.random.default_rng(seed)
    def R(s,x0,y0,x1,y1): return (s.X>=x0)&(s.X<x1)&(s.Y>=y0)&(s.Y<y1)
    def F(s,pts,fecha=True,reto=False,cob=.5):
        """forma por curva suave, em 6x, reduzida por cobertura"""
        p=np.array(pts,float); n=len(p); out=[]
        if reto: out=[tuple(q) for q in p]
        else:
            for i in range(n):
                a,b,c,d=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
                for u in np.linspace(0,1,10,endpoint=False): out.append(tuple(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3)))
        im=Image.new('L',(s.w*6,s.h*6),0); ImageDraw.Draw(im).polygon([(x*6,y*6) for x,y in out],fill=255)
        return np.array(im.resize((s.w,s.h),Image.BOX))/255.>=cob
    def tubo(s,pts,w0,w1=None):
        """traco grosso ao longo de uma curva, com largura variavel"""
        w1=w0 if w1 is None else w1; p=np.array(pts,float); q=[]
        p2=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]])
        for i in range(1,len(p2)-2):
            a,b,c,d=p2[i-1:i+3]
            for u in np.linspace(0,1,24,endpoint=False): q.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
        q=np.array(q+[p[-1]]); f=np.linspace(0,1,len(q)); d=np.hypot(s.X[...,None]+.5-q[:,0],s.Y[...,None]+.5-q[:,1]); w=w0+(w1-w0)*f
        k=np.argmin(d-w,-1); m=np.take_along_axis(d,k[...,None],-1)[...,0]<=w[k]; s.pos=f[k]; return m
    def vol(s,m,rp,base=.55,amp=.4,raio=2.,lx=-.55,ly=-.85,tex=0.):
        g=s.suave(m,raio); gy,gx=np.gradient(g); q=(gx*-lx+gy*-ly); q=q/(np.abs(q[m]).max()+1e-6)
        v=base+amp*q
        if tex: v=v+s.r.normal(0,tex,v.shape)
        s.pintar(m,P(rp,v)); return v
    def sombra(s,cx,cy,rx,ry,cor,a=.5,b=.7): s.pintar(s.suave(s.elip(cx,cy,rx,ry),b),cor,a)
    def px(s,x,y,cor,a=1.): s.pintar(s.R(x,y,x+1,y+1),cor,a)
    def mapa(s,x0,y0,linhas,cores):
        for j,l in enumerate(linhas):
            for i,c in enumerate(l):
                if c in cores: s.px(x0+i,y0+j,cores[c])
    def ruido(s,e,sd):
        a=np.random.default_rng(sd).uniform(0,1,(s.h//e+4,s.w//e+4)); im=Image.fromarray((a*255).astype(np.uint8)).resize(((s.w//e+4)*e,(s.h//e+4)*e),Image.BICUBIC); return np.array(im)[:s.h,:s.w]/255.-.5
