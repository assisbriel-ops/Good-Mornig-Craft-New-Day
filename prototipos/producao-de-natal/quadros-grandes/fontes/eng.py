import sys,os,numpy as np
from PIL import Image,ImageDraw
R=''
sys.path.insert(0,R+'tools')
from gm_tools import oklab,rgb
_c={}
def C(n,p=50,dl=0,k=1,mask=None):
    """cor real de um pixel GM (percentil de claridade p)"""
    key=(n,p)
    if key not in _c:
        a=np.asarray(Image.open(R+('assets/minecraft/textures/%s.png'%n if not n.startswith('P/') else 'prototipos/pinturas/%s.png'%n[2:])).convert('RGBA')).astype(float)
        px=a[a[...,3]>127][:,:3];lab=oklab(px);o=np.argsort(lab[:,0]);_c[key]=lab[o[int(round(p/100*(len(o)-1)))]]
    c=_c[key].copy();c[0]+=dl;c[1:]*=k;return c
import glob
_ps=[np.asarray(Image.open(f).convert('RGBA')).reshape(-1,4) for d in('prototipos/pinturas/','assets/minecraft/textures/block/','assets/minecraft/textures/item/') for f in glob.glob(R+d+'*.png')]
_pp=np.concatenate(_ps);_pp=np.unique(_pp[_pp[:,3]==255][:,:3],axis=0);_pl=oklab(_pp.astype(float));_hc={}
def H(h):
    # pixel GM mais proximo
    if h not in _hc:
        c=oklab(np.array([int(h[i:i+2],16) for i in(0,2,4)],float));d=((_pl-c)**2).sum(1);_hc[h]=_pl[d.argmin()];
        if d.min()>.02**2: print('longe',h,d.min()**.5)
    return _hc[h].copy()
def mix(a,b,t): return np.asarray(a)*(1-t)+np.asarray(b)*t
def sh(m,dx,dy):
    o=np.zeros_like(m);h,w=m.shape
    o[max(0,dy):h+min(0,dy),max(0,dx):w+min(0,dx)]=m[max(0,-dy):h+min(0,-dy),max(0,-dx):w+min(0,-dx)];return o
class Q:
    def __init__(s,w,h,seed=1):
        s.w,s.h=w,h;s.l=np.zeros((h,w,3));s.r=np.random.default_rng(seed);s.y,s.x=np.mgrid[0:h,0:w].astype(float)
    # mascaras
    def _d(s,f):
        i=Image.new('1',(s.w,s.h));f(ImageDraw.Draw(i));return np.asarray(i).copy()
    def rect(s,x,y,w,h):
        return (s.x>=x)&(s.x<x+w)&(s.y>=y)&(s.y<y+h)
    def poly(s,*p): return s._d(lambda d:d.polygon([tuple(q) for q in p],fill=1,outline=1))
    def ell(s,cx,cy,rx,ry=None):
        ry=ry or rx;return ((s.x-cx)/rx)**2+((s.y-cy)/ry)**2<=1
    def line(s,pts,w=1): return s._d(lambda d:d.line([tuple(q) for q in pts],fill=1,width=w,joint='curve'))
    def curve(s,p0,p1,p2,w=1,n=40):
        t=np.linspace(0,1,n)[:,None];p=(1-t)**2*np.array(p0)+2*t*(1-t)*np.array(p1)+t*t*np.array(p2);return s.line(p.tolist(),w)
    def tube(s,pts,w0,w1):
        """tubo afinando por pontos (spline catmull)"""
        P=np.array(pts,float);P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);out=[]
        for i in range(1,len(P)-2):
            for t in np.linspace(0,1,24,endpoint=False):
                a,b,c,d=P[i-1:i+3];out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
        out.append(P[-2]);out=np.array(out);m=np.zeros((s.h,s.w),bool);dist=np.full((s.h,s.w),9.);side=np.zeros((s.h,s.w))
        for i,(x,y) in enumerate(out):
            r=(w0+(w1-w0)*i/(len(out)-1))/2;d=np.hypot(s.x-x,s.y-y)/max(r,.5);u=d<dist
            side[u]=((s.y-y)/max(r,.5))[u];dist=np.minimum(dist,d)
        return dist<=1,np.clip(side,-1,1),out
    # grao
    def grain(s,kind='n',a=.012):
        g=s.r.normal(0,1,(s.h,s.w))
        if kind=='h': g=(g+np.roll(g,1,1)+.6*np.roll(g,2,1))/1.5
        elif kind=='v': g=(g+np.roll(g,1,0)+.6*np.roll(g,2,0))/1.5
        elif kind=='m':
            q=s.r.normal(0,1,(s.h//3+2,s.w//3+2));q=np.kron(q,np.ones((3,3)))[1:s.h+1,1:s.w+1];g=(g+np.roll(g,1,1)+q)/1.8
        else: g=(g+np.roll(g,1,1))/1.4
        return np.clip(g,-2.2,2.2)*a
    def p(s,m,c,dl=0,g='n',a=.01,op=1):
        c=np.asarray(c,float)
        n=np.broadcast_to(c,s.l.shape).copy();n[...,0]+=dl
        if a: n[...,0]+=s.grain(g,a)
        op=np.asarray(op,float)
        o=np.broadcast_to(op,(s.h,s.w))[...,None]*m[...,None]
        s.l=s.l*(1-o)+n*o;return m
    def sph(s,m,cx,cy,rx,ry,amt=.12,lx=-.5,ly=-.6):
        return amt*(((s.x-cx)/rx)*lx+((s.y-cy)/ry)*ly)*1.0-amt*.35*(((s.x-cx)/rx)**2+((s.y-cy)/ry)**2)+amt*.2
    def ball(s,cx,cy,rx,ry,c,amt=.12,g='n',a=.01,lx=-.5,ly=-.6):
        m=s.ell(cx,cy,rx,ry);return s.p(m,c,s.sph(m,cx,cy,rx,ry,amt,lx,ly),g,a)
    def cyl(s,x,w,amt=.12,lx=-.4):
        t=(s.x-x-(w-1)/2)/(w/2);return -amt*t*t+amt*lx*t
    def sky(s,stops,m=None,g='m',a=.008,x=None):
        ys=[q[0] for q in stops];cs=np.array([q[1] for q in stops]);n=np.stack([np.interp(s.y if x is None else x,ys,cs[:,i]) for i in range(3)],-1)
        n[...,0]+=s.grain(g,a);m=np.ones((s.h,s.w),bool) if m is None else m;s.l[m]=n[m]
    def dark(s,m,d,op=None):
        s.l[...,0]-=np.where(m,d,0)
    def glow(s,cx,cy,r,c,op=.5,pw=1.6,ry=None,m=None):
        d=np.clip(1-np.hypot((s.x-cx)/r,(s.y-cy)/(ry or r)),0,1)**pw*op
        if m is not None: d=d*m
        s.l=s.l*(1-d[...,None])+np.asarray(c)*d[...,None]
    def rim(s,m,dx,dy,d):
        s.l[...,0]+=np.where(m&~sh(m,dx,dy),d,0)
    def px(s,pts,c):
        for x,y in pts:
            if 0<=x<s.w and 0<=y<s.h: s.l[int(y),int(x)]=c
    def art(s,x,y,rows,pal,flip=False):
        for j,r in enumerate(rows):
            if flip:r=r[::-1]
            for i,ch in enumerate(r):
                if ch in pal and 0<=x+i<s.w and 0<=y+j<s.h:
                    c=np.array(pal[ch],float);c[0]+=s.r.normal(0,.006);s.l[y+j,x+i]=c
    def cloud(s,cx,cy,k=1,c=None,base=None,op=1,amt=.05):
        c=C('P/4x4_casa_no_morro',99) if c is None else c
        m=np.zeros((s.h,s.w),bool)
        for dx,dy,r in((-11,1,5),(-4,-3,7),(5,-1,6),(11,2,4),(0,2,7)): m|=s.ell(cx+dx*k,cy+dy*k,r*k*1.15,r*k*.85)
        m&=s.y<=cy+4*k
        s.p(m,c,-amt*np.clip((s.y-cy+4*k)/(8*k),0,1.4),'m',.006,op);return m
    def fol(s,cx,cy,rx,ry,c,n=60,amt=.1,r=2.4,hi=None):
        """copa em tufos: escuros em baixo, claros em cima"""
        s.p(s.ell(cx,cy,rx*.9,ry*.9),c,-amt*.7,'m',.012)
        for i in range(n):
            t=s.r.uniform(0,6.283);q=np.sqrt(s.r.uniform(0,1));x=cx+np.cos(t)*q*rx;y=cy+np.sin(t)*q*ry
            v=-((x-cx)/rx*.45+(y-cy)/ry*.8)
            rr=s.r.uniform(.7,1.15)*r;m=s.ell(x,y,rr*1.15,rr*.85)
            s.p(m,c,amt*v+s.r.normal(0,.012)-.05*((s.y-y)/rr),'n',.01)
    def save(s,nome):
        f=H('8f6c47');l=s.l.copy();l[...,0]=np.clip(l[...,0],.12,.985)
        e=np.minimum.reduce([s.x,s.y,s.w-1-s.x,s.h-1-s.y])
        l[e==2,0]-=.03;l[e==1]=l[e==1]*.42+(f-[.06,0,0])*.58;l[e==0]=f
        l[:,0]=H('876743')
        im=Image.fromarray(np.rint(rgb(l)).astype(np.uint8));im.save('/tmp/q/%s.png'%nome)
        im.resize((s.w*(6 if s.w>96 or s.h<100 else 6),s.h*6),0).save('/tmp/q/v_%s.png'%nome);return im
