# Bau de cobre (1), rodada 1: caixa de ferramentas. Uso: python3 bau1.py <repo> <saida>
import sys; sys.path.insert(0,sys.argv[1]+'/tools')
from gm_tools import *; from gm_tools import _f
from PIL import Image,ImageDraw
OUT=sys.argv[2]
def ramp(cols):
    l=oklab(np.array(cols,float)); return l[np.argsort(l[:,0])]
def pix(n,f=lambda c:True,p=None):
    a=abrir(p or caminho(n),False); c=a[a[...,3]>127][:,:3]; return np.array([x for x in c if f(x)])
P19=sys.argv[1]+'/proximas/1.21.9/assets/minecraft/textures/'
def med(c,n=8):   # rampa: medianas por faixa de claridade, todas de pixels da GM
    l=oklab(c); l=l[np.argsort(l[:,0])]; return np.array([np.median(x,0) for x in np.array_split(l,n)])
R={'c':ramp(de_hex(['#612D2C','#B14D34','#CB634C','#D07257','#DB9888','#E3A494','#F8DAD1'])),
   'f':med(np.concatenate([pix('block/iron_trapdoor'),pix('block/anvil_top')])),
   'm':med(np.concatenate([pix('',lambda c:c[0]-c[2]>25 and c[1]>c[2]+15 and c[0]-c[1]<45,P19+'item/copper_%s.png'%t) for t in('axe','hoe','shovel')]),5),
   'a':med(pix('block/copper_bulb',lambda c:c[2]>c[0]),6)}
rng=np.random.default_rng(7)
class F:   # face em orientacao visual (linha 0 = em cima)
    def __init__(s,h,w=14,L=.69,grad=.05,mat='c'):
        s.h,s.w=h,w; s.m=np.full((h,w),mat,object)
        g=rng.normal(0,.010,(h,w)); g=(g+np.roll(g,1,1)*.8+np.roll(g,2,1)*.5)   # escovado deitado
        diag=(np.add.outer(np.arange(h)*.6,np.arange(w)))/(w+h*.6)
        s.L=L+g+grad*(.5-diag)
    def r(s,x0,y0,x1,y1,L=None,d=0,m=None):
        sl=np.s_[max(y0,0):y1+1,x0:x1+1]
        if L is not None: s.L[sl]=L+(s.L[sl]-s.L[sl].mean())*.5
        s.L[sl]+=d
        if m: s.m[sl]=m
        return s
    def borda(s,cima=.05,baixo=-.09,lado=-.05):
        s.L[0]+=cima; s.L[-1]+=baixo; s.L[1:-1,0]+=lado; s.L[1:-1,-1]+=lado; return s
    def rgb(s):
        o=np.zeros((s.h,s.w,4)); o[...,3]=255
        for k,rp in R.items():
            m=s.m==k
            if m.any():
                L=np.clip(s.L[m],rp[0,0],rp[-1,0]); o[m,:3]=rgb(np.stack([L]+[np.interp(L,rp[:,0],rp[:,i]) for i in(1,2)],-1))
        return o
def desenho(f,x,y,linhas,leg):
    for j,l in enumerate(linhas):
        for i,c in enumerate(l):
            if c in leg: m,L=leg[c]; f.r(x+i,y+j,x+i,y+j,L,m=m)
LEG={'1':('f',.80),'2':('f',.68),'3':('f',.54),'w':('m',.60),'v':('m',.48),'C':('c',.82),'c':('c',.70),'d':('c',.56),'#':('c',.42)}
def dentro():
    f=F(14,L=.70).borda(.04,-.04,-.02); f.r(1,1,12,12,.43); f.r(1,1,12,1,.385); f.r(1,1,1,12,.40)
    f.r(1,8,12,8,.60); f.r(8,2,8,7,.60)                       # divisorias da bandeja
    desenho(f,2,2,['cCCCc.','dc.cd.','..w...','..w...','..v...','..v...'][:6],LEG)     # martelo
    desenho(f,9,2,['1.2','112','.2.','.1.','.2.','.3.'],LEG)               # chave de boca
    desenho(f,2,10,['vwwv1122','.vv.....'],LEG)                             # chave de fenda
    desenho(f,11,10,['C','d'],LEG)                                          # parafuso
    return f
def forro():
    f=F(14,L=.60).borda(-.03,-.05,-.04); f.r(2,2,11,11,d=-.05); f.r(2,2,11,2,d=-.05); f.r(2,11,11,11,d=.07)
    desenho(f,3,5,['vw1122121','wv..3.3.3'],LEG); return f     # serrote preso na tampa
def fundo(): return F(14,L=.58).borda(-.04,-.04,-.04)
def lado_t(): return F(5).borda(.06,-.10,-.04)
def lado_b():
    f=F(10,L=.67); f.r(0,0,13,0,d=-.10); f.r(0,9,13,9,d=-.09); f.r(0,1,0,8,d=-.05); f.r(13,1,13,8,d=-.05); return f
def painel(f,x0,y0,x1,y1):   # chapa estampada, saltada
    f.r(x0,y0,x1,y1,d=.035); f.r(x0,y0,x1,y0,d=.05); f.r(x0,y1,x1,y1,d=-.10); return f
def fecho(t,b,x):   # trinco de ferro: tampa + corpo
    t.r(x,2,x+1,2,.80,m='f'); t.r(x,3,x+1,4,.68,m='f'); b.r(x,0,x+1,0,.68,m='f'); b.r(x,1,x+1,1,.74,m='f'); b.r(x,2,x+1,2,.56,m='f'); b.r(x,3,x+1,3,d=-.10)
def alca(t,y,x0,x1,mat='m'):   # alca vista de cima
    t.r(x0,y+2,x1,y+2,d=-.13)
    if mat=='m': t.r(x0,y,x1,y,.64,m='m'); t.r(x0,y+1,x1,y+1,.52,m='m')
    else: t.r(x0,y,x1,y,.80,m='f'); t.r(x0,y+1,x1,y+1,.62,m='f')
    for x in(x0-1,x1+1): t.r(x,y-1,x,y-1,.80,m='f'); t.r(x,y,x,y+1,.64,m='f'); t.r(x,y+2,x,y+2,.52,m='f')
def monta(topo,tf,tl,tt,bf,bl,bt,den,forr,fnd,lock):
    a=np.zeros((64,64,4)); r180=lambda q:q[::-1,::-1]
    def par(t,b): b=b.rgb(); t=t.rgb(); b[0]=t[-1]; return t,b
    a[0:14,14:28]=forr.rgb(); a[0:14,28:42]=topo.rgb()[::-1]; a[19:33,14:28]=fnd.rgb(); a[19:33,28:42]=den.rgb()[::-1]
    for x,(t,b) in zip((0,28,42,14),((tl,bl),(tl,bl),(tf,bf),(tt,bt))):
        t,b=par(t,b); a[14:19,x:x+14]=r180(t); a[33:43,x:x+14]=r180(b)
    k=F(4,2,mat='f',grad=0)
    for j,l in enumerate(lock): k.L[j]=l
    k=k.rgb(); e=k.copy(); e[...,:3]*=.86
    a[1:5,4:6]=r180(k); a[1:5,1:3]=k[::-1]; a[1:5,0]=e[::-1,0]; a[1:5,3]=e[::-1,1]; a[0,1:3]=k[3]; a[0,3:5]=k[0]
    return np.rint(a)
def v1():   # maleta classica
    t=F(14,L=.71).borda(.03,-.05,-.03); painel(t,2,2,11,11); alca(t,6,3,10)
    tf,tl,tt=lado_t(),lado_t(),lado_t(); bf,bl,bt=lado_b(),lado_b(),lado_b()
    for b in(bf,bl,bt): painel(b,2,3,11,7)
    fecho(tf,bf,2); fecho(tf,bf,10)
    for q in(tt,): 
        for x in(2,10): q.r(x,3,x+1,4,.58,m='f')
    return monta(t,tf,tl,tt,bf,bl,bt,dentro(),forro(),fundo(),(.82,.74,.50,.66))
def v2():   # gaveteiro de oficina
    t=F(14,L=.71).borda(.04,-.05,-.03); t.r(2,2,11,11,.50,m='a'); t.r(2,2,11,2,d=-.05,m='a'); t.r(2,11,11,11,d=.04,m='a'); alca(t,6,4,9,'f')
    tf,tl,tt=lado_t(),lado_t(),lado_t(); bf,bl,bt=lado_b(),lado_b(),lado_b()
    bf.r(1,1,12,1,d=-.12)
    for y in(2,6):
        bf.r(1,y,12,y+2,d=.05); bf.r(1,y,12,y,d=.05); bf.r(1,y+3,12,y+3,.46)
        bf.r(3,y+1,10,y+1,.80,m='f'); bf.r(3,y+2,10,y+2,.56,m='f')
    for x in range(1,13): pass
    bl.r(4,3,9,3,.80,m='f'); bl.r(4,4,4,5,.62,m='f'); bl.r(9,4,9,5,.62,m='f'); bl.r(5,4,8,4,d=-.13)   # alca lateral
    painel(bt,2,3,11,7)
    return monta(t,tf,tl,tt,bf,bl,bt,dentro(),forro(),fundo(),(.82,.74,.50,.66))
def v3():   # sanfonada: duas abas e bandejas com bracos
    t=F(14,L=.71).borda(-.04,-.05,-.03)
    for y0,y1 in((1,5),(8,12)): t.r(1,y0,12,y0,d=.07); t.r(1,y1,12,y1,d=-.05)
    t.r(0,6,13,7,.42); t.r(1,8,12,12,d=-.03); alca(t,6,4,9)
    for x in(1,12): t.r(x,5,x,5,.76,m='f'); t.r(x,8,x,8,.58,m='f')
    fs=[]
    for lado in range(3):
        q=lado_t(); b=lado_b(); q.r(0,1,13,1,d=.02); 
        for y in(1,4,7):                                  # bandejas empilhadas
            b.r(0,y,13,y,d=.11 if y>1 else .10); b.r(0,y+1,13,y+1,d=.02)
            if y+2<10: b.r(0,y+2,13,y+2,.50)
        fs.append((q,b))
    (tf,bf),(tl,bl),(tt,bt)=fs
    for y in range(1,9):                                  # bracos em X nas laterais, pino no meio
        for x in(1+y,12-y): bl.r(x,y,x+(x<7)*0,y,.78 if x<7 else .70,m='f')
    bl.r(6,4,7,5,.60,m='f')
    for x,y in((2,1),(11,1),(4,8),(9,8)): pass
    fecho(tf,bf,2); fecho(tf,bf,10)
    return monta(t,tf,tl,tt,bf,bl,bt,dentro(),forro(),fundo(),(.82,.74,.50,.66))
# ---- 3D no molde real do bau (tampa 14x5x14, corpo 14x10x14, trinco 2x4x1) ----
def caixa(a,u,v,o,s,piv=None,ang=0):
    (x0,y0,z0),(w,h,d)=o,s; q=[]; 
    def P(x,y,z):
        if piv:
            yy,zz=y-piv[0],z-piv[1]; c,n=np.cos(ang),np.sin(ang); y,z=piv[0]+yy*c+zz*n,piv[1]+zz*c-yy*n
        return (x,y,z)
    def add(uu,vv,W_,H_,fn,sh):
        for j in range(H_):
            for i in range(W_):
                c=a[vv+j,uu+i]
                if c[3]>0: q.append(([P(*fn(i+p,j+r)) for p,r in((0,0),(1,0),(1,1),(0,1))],c[:3],sh))
    X,Y,Z=x0+w,y0+h,z0+d
    add(u+d,v,w,d,lambda i,j:(x0+i,y0,Z-j),'y'); add(u+d+w,v,w,d,lambda i,j:(x0+i,Y,Z-j),'y')
    add(u,v+d,d,h,lambda i,j:(x0,y0+j,Z-i),'x'); add(u+d,v+d,w,h,lambda i,j:(x0+i,y0+j,z0),'z')
    add(u+d+w,v+d,d,h,lambda i,j:(X,y0+j,z0+i),'x'); add(u+2*d+w,v+d,w,h,lambda i,j:(X-i,y0+j,Z),'z')
    return q
def render(a,ang=0,e=13,yaw=-35,pit=30,W=300,H=330,cy=None):
    q=caixa(a,0,19,(1,0,1),(14,10,14))
    if ang==0: q=[k for k in q if not(all(p[1]>=9 for p in k[0]))]
    q+=caixa(a,0,0,(1,9,1),(14,5,14),(9,1),ang)+caixa(a,0,0,(7,7,15),(2,4,1),(9,1),ang)
    ya,pi=np.radians(yaw),np.radians(pit)
    Ry=np.array([[np.cos(ya),0,np.sin(ya)],[0,1,0],[-np.sin(ya),0,np.cos(ya)]]); Rx=np.array([[1,0,0],[0,np.cos(pi),-np.sin(pi)],[0,np.sin(pi),np.cos(pi)]]); M=Rx@Ry
    L=[]
    im=np.zeros((H,W,3),np.uint8); im[:]=(90,110,80); zb=np.full((H,W),-1e9)
    ctr=np.array([8,7 if cy is None else cy,8])
    for p,c,sh in q:
        p3=np.array(p); n0=np.cross(p3[1]-p3[0],p3[3]-p3[0]); v=(p3-ctr)@M.T
        n=np.abs(n0/np.linalg.norm(n0)); k=n[1]*(1. if True else .5)+n[2]*.86+n[0]*.68; k=min(k/ max(n.sum(),1),1)
        xs,ys=v[:,0]*e+W/2,-v[:,1]*e+H/2
        x0,x1,y0,y1=int(xs.min()),int(xs.max())+2,int(ys.min()),int(ys.max())+2
        d1,d2=np.array([xs[1]-xs[0],ys[1]-ys[0]]),np.array([xs[3]-xs[0],ys[3]-ys[0]]); D=d1[0]*d2[1]-d1[1]*d2[0]
        if abs(D)<.5 or x1<=0 or y1<=0 or x0>=W or y0>=H: continue
        yy,xx=np.mgrid[max(y0,0):min(y1,H),max(x0,0):min(x1,W)]; px_,py_=xx+.5-xs[0],yy+.5-ys[0]
        s=(px_*d2[1]-py_*d2[0])/D; t=(d1[0]*py_-d1[1]*px_)/D; z=v[0,2]+s*(v[1,2]-v[0,2])+t*(v[3,2]-v[0,2])
        ok=(s>=-.01)&(s<=1.01)&(t>=-.01)&(t<=1.01); sub=zb[yy[:,0][0]:yy[-1,0]+1,xx[0,0]:xx[0,-1]+1] if yy.size else None
        if sub is None: continue
        ok&=z>sub+1e-3; sub[ok]=z[ok]; im[yy[ok],xx[ok]]=np.clip(c*k,0,255)
    return Image.fromarray(im)
def prancha(ops,arq,titulo):
    CW=390; o=Image.new('RGB',(CW*len(ops)+20,1010),(90,110,80)); d=ImageDraw.Draw(o); d.text((24,14),titulo,fill='white',font=_f(26))
    for i,(n,a) in enumerate(ops):
        x=10+i*CW; d.text((x+18,64),n,fill='white',font=_f(24))
        o.paste(render(a,0,15,W=CW-10,H=380),(x,100)); o.paste(render(a,1.75,13,W=CW-10,H=500,cy=11,pit=38),(x,490))
    o.save(arq)
if __name__=='__main__':
    ops=[('atual (baú GM)',abrir(caminho('entity/chest/normal'),False)),('1. Maleta clássica',v1()),('2. Gaveteiro',v2()),('3. Sanfonada',v3())]
    for i,(n,a) in enumerate(ops[1:],1): Image.fromarray(a.astype(np.uint8),'RGBA').save(f'{OUT}/copper-{i}.png')
    prancha(ops,f'{OUT}/bau-rodada1.png','Baú de cobre = caixa de ferramentas (fechada e aberta)')
