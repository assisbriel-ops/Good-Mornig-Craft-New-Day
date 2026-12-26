"""Céus pintados da GM: gera os atlas 768x512 (formato OptiFine) de 3 estilos."""
import sys,os
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,label,binary_dilation
R='/home/user/good-mornig-craft-new-day/';T=R+'assets/minecraft/textures/'
N=256
def rx(a):c,s=np.cos(a),np.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a):c,s=np.cos(a),np.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a):c,s=np.cos(a),np.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
r=np.radians
# (matriz da face, coluna, linha): Skyboxify/OptiFine
FACES=[(ry(r(90)),0,0),(rx(r(180))@ry(r(-90)),1,0),(rx(r(90))@rz(r(90)),2,0),(rx(r(90))@rz(r(180)),0,1),(rx(r(90))@rz(r(-90)),1,1),(rx(r(90)),2,1)]
def mundo(a=0):return ry(r(-90))@rx(r(a))     # textura -> mundo, a = angulo do sol (0 = meio-dia)
def unit(v):return v/np.linalg.norm(v,axis=-1,keepdims=True)
def dirs(M):
    g=(np.arange(N)+.5)/N*2-1;u,v=np.meshgrid(g,g);p=unit(np.stack([u,-np.ones_like(u),v],-1))
    out=np.zeros((2*N,3*N,3))
    for F,c,l in FACES:out[l*N:l*N+N,c*N:c*N+N]=p@(M@F).T
    return out
def para_pixel(d):
    """direcao no quadro da textura -> (x,y) no atlas"""
    x=np.zeros(d.shape[:-1],int);y=x.copy();best=np.full(d.shape[:-1],-9.)
    for F,c,l in FACES:
        q=d@F;w=-q[...,1];m=w>best+1e-9
        with np.errstate(all='ignore'):
            u=np.clip(np.nan_to_num((q[...,0]/w+1)/2*N),0,N-1).astype(int);v=np.clip(np.nan_to_num((q[...,2]/w+1)/2*N),0,N-1).astype(int)
        x=np.where(m,c*N+u,x);y=np.where(m,l*N+v,y);best=np.where(m,w,best)
    return x,y
# ---------- cor
def lin(c):return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def gam(c):c=np.clip(c,0,1);return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
M1=np.array([[.4122214708,.5363325363,.0514459929],[.2119034982,.6806995451,.1073969566],[.0883024619,.2817188376,.6299787005]])
M2=np.array([[.2104542553,.793617785,-.0040720468],[1.9779984951,-2.428592205,.4505937099],[.0259040371,.7827717662,-.808675766]])
I1,I2=np.linalg.inv(M1),np.linalg.inv(M2)
def lab(c):return np.cbrt(lin(np.asarray(c,float)/255)@M1.T)@M2.T
def rgb(l):return gam(((l@I2.T)**3)@I1.T)*255
def H(s):return np.array([[int(h[i:i+2],16) for i in(1,3,5)] for h in s.split()],float)
def ramp(hx,t,pos=None):
    P=lab(H(hx));pos=np.linspace(0,1,len(P)) if pos is None else np.array(pos,float)
    return np.stack([np.interp(t,pos,P[:,i]) for i in range(3)],-1)
def mix(a,b,t):return a+(b-a)*np.asarray(t)[...,None]
def ss(x,a,b):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
# ---------- ruido
VOL=np.random.default_rng(7).random((48,48,48)).astype(np.float32)
def ruido(p):
    p=np.asarray(p,float);f=np.floor(p);t=p-f;q=f+t*t*(3-2*t)
    return map_coordinates(VOL,np.moveaxis(q,-1,0)%47.999,order=1,mode='grid-wrap')
def fbm(p,o=4):
    s=0;w=0
    for i in range(o):s=s+ruido(p*2**i+i*9.7+20)*.5**i;w+=.5**i
    return s/w
def elev(d):return np.degrees(np.arcsin(np.clip(d[...,1],-1,1)))
def ang(d,c):return np.degrees(np.arccos(np.clip(d@unit(np.array(c,float)),-1,1)))
def polar(d,c):
    c=unit(np.array(c,float));up=np.array([0,1.,0]) if abs(c[1])<.95 else np.array([1.,0,0])
    dr=unit(np.cross(c,up));u=np.cross(dr,c);return ang(d,c),np.arctan2(d@u,d@dr)
def azel(az,e):az,e=r(az),r(e);return np.array([np.sin(az)*np.cos(e),np.sin(e),-np.cos(az)*np.cos(e)])
LESTE,OESTE=[1,.03,0],[-1,.03,0]
# ---------- paletas (pixels da GM) do horizonte ao topo
PAL={
 'amanhecer':'#F9D6A2 #F7D8B4 #F4B0B0 #E8DDCA #B8D0D9 #88B0C6 #6A8FCB',   # quadro lowmist + rosa da la + gelo azul
 'dia':'#F5E9D6 #E8EAE5 #CADBE5 #A0CAE0 #96C3DF #81B3D4 #6D9AD4',         # quadro passage + gelo azul
 'tarde':'#FFC85C #EFBC81 #E99659 #F19B9B #9676B3 #5B7BC4 #3E5C9B',        # endboss, las laranja/rosa/azul, obsidiana chorona
 'noite':'#5C81BC #3E5C9B #2B4D9B #254589 #193061 #193061 #193061'}        # gelo azul + la azul
POS=[0,.09,.2,.34,.5,.72,1]
SOL={'amanhecer':LESTE,'tarde':OESTE}
def base(d,h,amp=0):
    """gradiente: 0 horizonte, 1 topo; perto do sol o calor sobe"""
    t=np.clip(elev(d),0,90)/80+amp
    if h in SOL:
        a=ang(d,SOL[h]);t=t*(1.25-.62*np.exp(-(a/55)**2))+.10*ss(a,60,150)
    return np.clip(t,0,1)
def grao(d,l,k=.008):
    g=np.random.default_rng(3).normal(0,k,l.shape[:-1]);l=l.copy();l[...,0]+=g;return l
def alfa(d):return ss(elev(d),-22,-4)*255
def fechar(d,l):return np.dstack([rgb(grao(d,l)),alfa(d)])
# ---------- 1 aquarela
NUV={'amanhecer':'#E8A1A1 #F6DEC2 #FFEFD6','dia':'#CADBE5 #EDF1F5 #FEFEFF','tarde':'#9676B3 #F19B9B #FFC85C','noite':'#254589 #3E5C9B #5C81BC'}
def aquarela(d,h):
    n=fbm(d*[2.2,5,2.2],4)-.5;l=ramp(PAL[h],base(d,h,n*.16),POS)
    man=fbm(d*5+3,4)-.5;l[...,0]+=man*.05                                   # mancha da agua
    w=d+.10*(np.stack([fbm(d*4+k,3) for k in(1,30,60)],-1)-.5)
    q=w*[2.6,8.5,2.6];s=np.array(SOL.get(h,[.3,.9,.2]));c=fbm(q,5);c2=fbm(q+s*[.35,.8,.35],5)
    e=elev(d);lim=.57+.05*ss(e,35,80);m=ss(c,lim,lim+.075)*ss(e,-2,7)
    luz=np.clip(.5+(c-c2)*5+(c-lim)*1.2,0,1);luz=np.round(luz*5)/5*.6+luz*.4
    l=mix(l,ramp(NUV[h],luz),m*(.88 if h!='noite' else .5))
    b=ss(c,lim-.012,lim)*(1-ss(c,lim,lim+.02))*ss(e,-2,7);l[...,0]-=b*(.018 if h!='noite' else 0) # beira da aguada
    return fechar(d,l)
# ---------- 2 ventania em espiral
VOR={ # az, elev, raio, voltas, sentido
 'amanhecer':[(90,5,34,2.6,1),(38,30,20,2.6,-1),(140,34,22,2.8,-1),(180,14,15,2.2,1),(0,16,16,2.2,1),(270,38,26,2.8,1),(225,18,16,2.3,-1),(310,14,14,2.2,-1),(90,72,22,2.6,1)],
 'noite':[(75,48,24,3,1),(112,22,15,2.4,-1),(40,20,17,2.6,-1),(150,40,21,2.8,1),(190,18,16,2.4,-1),(230,42,24,3,1),(275,20,17,2.5,-1),(320,40,22,2.8,1),(0,46,17,2.4,-1)]}
VOR['dia']=[(a+25,e+4,R_,v,s) for a,e,R_,v,s in VOR['amanhecer'][1:]]
VOR['tarde']=[(a+180,e,R_,v,s) for a,e,R_,v,s in VOR['amanhecer']]
def ventania(d,h):
    n=fbm(d*[1.6,4,1.6],3)-.5;w=d+.16*(np.stack([fbm(d*2+k,2) for k in(5,33,61)],-1)-.5)
    v=fbm(w*[2.0,17,2.0],3)-.5;v=v*2.2;peso=np.zeros(d.shape[:-1])
    for az,e,R_,vo,s in VOR[h]:
        a,th=polar(d,azel(az,e));a=a*(1+.16*(n+.0))
        f=a/R_*vo+s*th/(2*np.pi);f=f-np.floor(f);tri=1-np.abs(f*2-1)           # braco da espiral
        esp=(ss(tri,.12,.88)-.5)*1.05+(fbm(np.stack([a*.35,np.cos(th)*2+9,np.sin(th)*2+9],-1),2)-.5)*.7
        p=1-ss(a,R_*.72,R_*1.02);v=v*(1-p)+esp*p;peso=np.maximum(peso,p)
    t=base(d,h,n*.08);amp=.17 if h!='dia' else .2
    q=np.round((v)*4)/4*.65+v*.35                                               # pinceladas em degraus
    l=ramp(PAL[h],np.clip(t-q*amp*(.35+.65*ss(t,0,.35)),0,1),POS)
    alto={'amanhecer':'#FFEFD6','dia':'#FEFEFF','tarde':'#FFE79B','noite':'#A0CAE0'}[h]
    l=mix(l,lab(H(alto))[0],ss(v,.22,.5)*(.55 if h!='noite' else .42)*ss(elev(d),-2,8))
    return fechar(d,l)
# ---------- 3 papel recortado
PAP={'amanhecer':'#FFEFD6 #F6DEC2 #F4B0B0 #E8A1A1','dia':'#FEFEFF #EDF1F5 #D5E2E5 #CADBE5','tarde':'#EFBC81 #F4B0B0 #EA8080 #9676B3','noite':'#3E5C9B #3E5C9B #2B4D9B #254589'}
def papel(d,h):
    e=elev(d)
    if h in SOL:
        a=ang(d,SOL[h]);t=base(d,h)*.55+np.clip(a/150,0,1)*.45*ss(a,0,90)
    else:t=base(d,h)
    k=9;t=np.clip(t+(fbm(d*3,3)-.5)*.05,0,1);x=t*k;t=(np.floor(x)+ss(x-np.floor(x),.93,1))/k   # folhas de papel
    l=ramp(PAL[h],t,POS);l[...,0]-=ss(x-np.floor(x),.80,.93)*(1-ss(x-np.floor(x),.93,.96))*.012
    rng=np.random.default_rng({'amanhecer':5,'dia':8,'tarde':12,'noite':21}[h]);cores=lab(H(PAP[h]))
    grupos=[]                                     # nuvens soltas, no alto
    for i in range(11 if h!='noite' else 6):
        az=i*360/(11 if h!='noite' else 6)+rng.uniform(-9,9);el=rng.uniform(22,52);s=rng.uniform(.75,1.25)
        f=1/np.cos(r(el));grupos.append((0,el-1.2*s,az,[(az+x*s*f,el+y*s,R_*s) for x,y,R_ in[(-11,.8,3.2),(-5.5,3.2,5),(2,4.8,6.6),(9,2.2,4.4),(13.5,.5,2.6)]]))
    for c,(hh,rm,n_) in enumerate([(9,7.5,34),(5,6.5,38),(1,5.5,44)]):              # bancos no horizonte
        grupos.append((c+1,None,None,[(i*360/n_+rng.uniform(-3,3),hh+rng.uniform(-3.2,3.2),rm*rng.uniform(.65,1.25)) for i in range(n_)]))
    for c,corte,_,P in grupos:
        dist=np.full(e.shape,9.);idx=np.zeros(e.shape,int)
        for i,(az,el,R_) in enumerate(P):
            q=ang(d,azel(az,el))/R_;m=q<dist;dist=np.where(m,q,dist);idx=np.where(m,i,idx)
        dentro=dist<1
        if corte is None:dentro|=e<np.interp(c,[1,3],[7,-1])
        else:dentro&=e>corte
        somb=np.zeros(e.shape)                     # sombra da folha de cima
        d2=d+np.array([0,.022,0])
        l2=cores[c].copy();L=np.broadcast_to(l2,l.shape).copy()
        L[...,0]+=.022*(1-ss(dist,.80,.86))*0+.03*ss(dist,.86,.93)*(dist<1)      # beira clara do papel
        for i,(az,el,R_) in enumerate(P):          # espiral da GM nas nuvens grandes
            if R_<5.4 or rng.random()<.35:continue
            a,th=polar(d,azel(az,el));f=a/(R_*.27)-th/(2*np.pi);f=np.abs(f-np.round(f))
            m=(f<.15)&(a<R_*.66)&(idx==i);L[...,0]=np.where(m,L[...,0]-(.055 if h!='noite' else -.06),L[...,0])
        l=np.where(dentro[...,None],L,l)
    return fechar(d,l)
# ---------- estrelas (camada que gira com o sol)
def espirais():
    a=np.array(Image.open(T+'entity/end_portal.png').convert('L'))>127;lb,n=label(binary_dilation(a,iterations=1));o=[]
    for i in range(1,n+1):
        y,x=np.where((lb==i)&a)
        if len(y)>18 and 0<y.min() and y.max()<255 and 0<x.min() and x.max()<255 and max(np.ptp(y),np.ptp(x))<16:o.append((lb==i)[y.min():y.max()+1,x.min():x.max()+1]&a[y.min():y.max()+1,x.min():x.max()+1])
    return o
COR=H('#FEFEFF #FFE79B #C5EBEF #A0CAE0 #FFEFD6')
FIG={ # pontos (graus) e linhas; 2o valor do ponto = brilho
 'abelha':([(-9,0),(-5,4.5),(2,5),(8,2),(9,-2),(3,-5),(-5,-4.5),(-1,5),(-1,-5),(-3,12),(3,12.5),(-12,4),(-14,8),(12.5,0)],[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),(7,8),(1,9),(9,10),(10,2),(0,11),(11,12),(3,13),(13,4)]),
 'girassol':([(0,0)]+[(np.cos(k*np.pi/4)*q,np.sin(k*np.pi/4)*q+0) for k in range(8) for q in(4.6,10)]+[(0,-17),(1,-24),(7,-18)],[(1+2*k,1+2*((k+1)%8)) for k in range(8)]+[(1+2*k,2+2*k) for k in range(8)]+[(14,17),(17,18),(17,19)]),
 'caracol':([(np.cos(a)*q,np.sin(a)*q+4) for a,q in[(k*np.pi/3.2+2.2,1.6+k*.72) for k in range(12)]]+[(-10,-5.5),(12,-5.5),(15,1),(13.5,6),(17.5,6)],[(k,k+1) for k in range(11)]+[(12,13),(13,14),(14,15),(14,16)]),
 'ovelha':([(-9,3),(-5,7),(1,7.5),(6,6),(8,1),(5,-3),(-6,-3),(11,7),(15,4.5),(12,1.5),(-6,-9),(5,-9)],[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),(3,7),(7,8),(8,9),(9,4),(6,10),(5,11)])}
def estrelas(op):
    rng=np.random.default_rng(40+op);A=np.zeros((2*N,3*N,4));D=dirs(np.eye(3))
    def pt(x,y,c,a):
        if a>=A[y,x,3]:A[y,x]=[*c,a]
    qt={1:1500,2:700,3:750}[op];v=unit(rng.normal(size=(qt,3)));X,Y=para_pixel(v)
    if op==1:                                     # via lactea
        eixo=unit(np.array([.75,.25,.55]));k=np.abs(D@eixo+.10*(fbm(D*3,3)-.5));m=(1-ss(k,.03,.30))*ss(fbm(D*6+4,4),.36,.66)
        A[...,:3]=rgb(ramp('#5C81BC #A2A0D8 #C5EBEF'.replace('#A2A0D8','#A281E7'),np.clip(m,0,1)));A[...,3]=m*105
        w=unit(rng.normal(size=(5000,3)));w=w[np.abs(w@eixo)<.2*rng.random(5000)];x,y=para_pixel(w)
        for i in range(len(x)):pt(x[i],y[i],COR[i%4],rng.uniform(110,220))
    for i in range(qt):pt(X[i],Y[i],COR[rng.integers(5)],rng.choice([110,150,200,255]))
    grande={1:46,2:60,3:44}[op]                   # cruzinhas
    lua=np.array([0,-1.,0])
    for p in unit(rng.normal(size=(grande,3))):
        x,y=para_pixel(p)
        if not(3<x%N<N-4 and 3<y%N<N-4) or ang(p,lua)<16:continue
        c=COR[rng.integers(3)];pt(x,y,c,255)
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):pt(x+dx,y+dy,c,150)
    S=espirais();us=[]
    for p in unit(rng.normal(size=({1:60,2:230,3:26}[op],3))):          # estrelas em espiral do portal do End
        x,y=para_pixel(p)
        if not(10<x%N<N-10 and 10<y%N<N-10) or ang(p,lua)<20 or any(ang(p,q)<11 for q in us):continue
        us.append(p);s=S[rng.integers(len(S))];c=COR[[1,4,0,2][rng.integers(4)]]
        yy,xx=np.where(s);yy=yy-s.shape[0]//2;xx=xx-s.shape[1]//2
        if op==2:                                 # halo pintado
            g=np.arange(-14,15);gx,gy=np.meshgrid(g,g);h=(1-ss(np.hypot(gx,gy),3,14))*120
            for a,b,q in zip(gx.ravel(),gy.ravel(),h.ravel()):
                if 0<=x%N+a<N and 0<=y%N+b<N:pt(x+a,y+b,H('#A0CAE0')[0],q)
        for a,b in zip(xx,yy):A[y+b,x+a]=[*c,255]
    if op==3:
        lista=[('abelha',48,40),('caracol',132,38),('girassol',185,44),('ovelha',232,34),('abelha',278,42),('caracol',322,30),('ovelha',5,36)]
        W=mundo(142)                              # quadro da meia-noite
        for nome,az,e in lista:
            c=azel(az,e)@W;up0=np.array([0,1.,0])@W;dr=unit(np.cross(c,up0));u=np.cross(dr,c);P,L=FIG[nome];k=1.05
            f=lambda q:unit(c+np.tan(r(q[0]*k))*dr+np.tan(r(q[1]*k))*u);Q=[f(q) for q in P]
            for i in range(-26,27):               # limpa em volta
                for j in range(-26,27):
                    x,y=para_pixel(f((i*.9*.8,j*.9*.8)));A[y,x,3]*=.35
            for a,b in L:
                n=int(ang(Q[a],Q[b])*3)
                for t in np.linspace(.12,.88,max(n,2)):
                    x,y=para_pixel(unit(Q[a]*(1-t)+Q[b]*t));A[y,x]=[*COR[3],165]
            for q in Q:
                x,y=para_pixel(q);A[y,x]=[*COR[1],255]
                for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                    if 0<=x%N+dx<N and 0<=y%N+dy<N:A[y+dy,x+dx]=[*COR[1],200]
    return A
EST={1:aquarela,2:ventania,3:papel}
def gerar(a):
    op,h=a
    os.makedirs(f'/tmp/ceu/op{op}',exist_ok=True)
    A=estrelas(op) if h=='estrelas' else EST[op](dirs(mundo()),h)
    Image.fromarray(np.clip(np.rint(A),0,255).astype(np.uint8),'RGBA').save(f'/tmp/ceu/op{op}/{h}.png')
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:p.map(gerar,[(o,h) for o in(1,2,3) for h in('amanhecer','dia','tarde','noite','estrelas')],chunksize=1)
