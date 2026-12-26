import sys;sys.path.insert(0,'/tmp/ceu')
from ceu import *
from PIL import ImageDraw,ImageFont
W_,H_=640,360
def tx(n):return np.array(Image.open(T+f'block/{n}.png').convert('RGBA')).astype(float)[:16,:16]
g=tx('grass_block_top')
verde=np.array([166,173,48])/255
top=g.copy();
if np.ptp(g[...,:3],-1).mean()<12:top[...,:3]*=verde
lado=tx('dirt');ov=tx('grass_block_side_overlay');k=ov[...,3:]/255;oc=ov[...,:3]*(verde if np.ptp(ov[...,:3],-1).max()<30 else 1);lado[...,:3]=lado[...,:3]*(1-k)+oc*k
fo=tx('oak_leaves');
fo[...,:3]*=np.array([166,173,48])/255
TX=np.stack([top,lado,tx('dirt'),tx('oak_log'),fo,tx('oak_log_top')])
G=160;V=np.zeros((G,48,G),np.uint8)
xx,zz=np.meshgrid(np.arange(G),np.arange(G),indexing='ij');p=np.stack([xx/26,zz/26,0*xx+3.3],-1);h=(8+fbm(p,3)*15).astype(int)
dc=np.hypot(xx-80,zz-80);h=np.where(dc<9,17,h);h=np.where((dc>=9)&(dc<40),np.minimum(h,17-((dc-9)/7).astype(int)),h)
for y in range(48):V[:,y][y<h]=1
rng=np.random.default_rng(4)
for _ in range(120):
    x,z=rng.integers(4,G-4,2);
    if np.hypot(x-80,z-80)<17:continue
    y=h[x,z];n=rng.integers(4,7)
    for a in range(-2,3):
        for b in range(-2,3):
            for c in range(n-2,n+2):
                R_=2 if c<n else 1
                if abs(a)<=R_ and abs(b)<=R_ and not(abs(a)==R_ and abs(b)==R_ and (c>=n or rng.random()<.5)) and y+c<48:V[x+a,y+c,z+b]=3
    V[x,y:y+n,z]=2
def raios(yaw,pitch,fov=70):
    t=np.tan(r(fov/2));x=(np.arange(W_)+.5)/W_*2-1;y=1-(np.arange(H_)+.5)/H_*2;X,Y=np.meshgrid(x*t*W_/H_,y*t)
    f=azel(yaw,pitch);dr=unit(np.cross(f,[0,1,0]));u=np.cross(dr,f);return unit(f+X[...,None]*dr+Y[...,None]*u)
def terreno(d):
    o=np.array([80.5,18.62,80.5]);D=d.reshape(-1,3);n=len(D);p=np.floor(np.tile(o,(n,1))).astype(int);st=np.sign(D).astype(int);inv=1/np.where(np.abs(D)<1e-9,1e-9,np.abs(D))
    tm=np.where(D>0,p+1-o,o-p)*inv;C=np.zeros((n,3));Z=np.full(n,np.inf);at=np.arange(n)
    for _ in range(260):
        ax=np.argmin(tm[at],1);t=tm[at,ax];p[at,ax]+=st[at,ax];tm[at,ax]+=inv[at,ax]
        q=p[at];ok=(q>=0).all(1)&(q[:,0]<G)&(q[:,2]<G)&(q[:,1]<48);at,ax,t,q=at[ok],ax[ok],t[ok],q[ok]
        b=V[q[:,0],q[:,1],q[:,2]];hit=b>0;i=np.where(hit)[0]
        if len(i):
            P=o+D[at[i]]*t[i,None];fr=P-np.floor(P);a=ax[i];u=np.where(a==0,fr[:,2],fr[:,0]);v=np.where(a==1,fr[:,2],1-fr[:,1])
            B=b[i];Qi=q[i];cima=V[Qi[:,0],np.minimum(Qi[:,1]+1,47),Qi[:,2]]
            tt=np.where(B==1,np.where(a==1,0,np.where((cima==1),2,1)),np.where(B==2,np.where(a==1,5,3),4))
            c=TX[tt,(v*16).astype(int)%16,(u*16).astype(int)%16];s=np.array([.72,1,.85])[a]
            op=c[:,3]>100;C[at[i][op]]=c[op,:3]*s[op,None];Z[at[i][op]]=t[i][op];k=np.ones(len(at),bool);k[i[op]]=False;at=at[k]
        if not len(at):break
    return C.reshape(H_,W_,3),Z.reshape(H_,W_)
def quad(img,d,c,meia,spr,add=True):
    """sol/lua: quadrado a 100 de distancia"""
    c=unit(np.array(c,float));dr=np.array([0,0,1.]);u=np.cross(dr,c);w=d@c;a=(d@dr)/w*100/meia;b=(d@u)/w*100/meia
    m=(w>0)&(abs(a)<1)&(abs(b)<1);n=spr.shape[0];s=spr[np.clip(((1-b)/2*n).astype(int),0,n-1),np.clip(((a+1)/2*n).astype(int),0,n-1)][...,:3]
    img[m]=np.minimum(255,img[m]+s[m]);return img
sol=np.array(Image.open(T+'environment/sun.png').convert('RGB')).astype(float);lua=np.array(Image.open(T+'environment/moon_phases.png').convert('RGB')).astype(float)[:32,:32]
nuv=np.array(Image.open(T+'environment/clouds.png').convert('RGBA')).astype(float)
#       yaw pitch angulo-sol  luz do chao                 nuvem  desloc
CENA={'amanhecer':(80,19,-84,[.92,.80,.74],[1,.88,.82],30),'dia':(200,24,-25,[1,1,1],[1,1,1],90),'tarde':(280,19,84,[.90,.70,.62],[1,.80,.72],140),'noite':(90,33,142,[.24,.30,.48],[.20,.25,.38],60)}
def vanilla(d,h):
    e=elev(d);z=ss(e,0,30)[...,None]
    if h=='noite':
        i=np.array([12,14,24.])*(1-z)+np.array([0,1,3.])*z;q=unit(np.random.default_rng(1).normal(size=(9000,3)));c=mundo(142);
        x,y=para_pixel(d@c);m=np.zeros((2*N,3*N));X,Y=para_pixel(q[:1500]);m[Y,X]=1;return i+m[y,x][...,None]*150
    cor={'dia':([192,216,255],[120,167,255]),'amanhecer':([150,165,195],[85,118,185]),'tarde':([150,160,190],[80,112,178])}[h];i=np.array(cor[0])*(1-z)+np.array(cor[1])*z
    if h in SOL:
        a=ang(d,SOL[h]);w=np.exp(-(a/42)**2)*(1-ss(e,2,26))*.85;i=i*(1-w[...,None])+np.array([225,120,60.])*w[...,None]
    return i
def ceu(op,h,d,rot):
    im=vanilla(d,h)
    def camada(n,M):
        nonlocal im
        A=np.array(Image.open(f'/tmp/ceu/op{op}/{n}.png')).astype(float);x,y=para_pixel(d@M);c=A[y,x];a=c[...,3:]/255;im=im*(1-a)+c[...,:3]*a
    camada(h,mundo())
    if h=='noite':camada('estrelas',mundo(rot))
    return im
def cena(op,h):
    yaw,pit,a,luz,ln,of=CENA[h];d=raios(yaw,pit);im=vanilla(d,h) if op==0 else ceu(op,h,d,a)
    s=mundo(a)@np.array([0,1.,0]);im=quad(im,d,s,30,sol) if h!='noite' else quad(im,d,-s,20,lua)
    t=128./np.where(d[...,1]>.02,d[...,1],np.inf);X=(d[...,0]*t/12+OF[h][0]).astype(int)%256;Y=(d[...,2]*t/12+OF[h][1]).astype(int)%256
    c=nuv[Y,X];k=(c[...,3]>20)&(t<900)&(d[...,1]>.02);al=(k*.8*(1-ss(t,500,900)))[...,None];im=im*(1-al)+c[...,:3]*ln*al
    C,Z=TER[h];m=np.isfinite(Z);f=ss(Z,45,95)[...,None];hz=(vanilla if op==0 else (lambda D,q:ceu(op,q,D,a)))(unit(d*[1,0,1]+[0,.05,0]),h)
    im=np.where(m[...,None],C*luz*(1-f*.75)+hz*f*.75,im);return Image.fromarray(np.clip(im,0,255).astype(np.uint8))
TER={}
OF={}
def _o(h):
    d=raios(*CENA[h][:2])[::8,::8];d=d[d[:,:,1]>.06];t=128/d[:,1];rg=np.random.default_rng(2);A=nuv[...,3]>20;alvo={'noite':.05}.get(h,.13);b=None
    for _ in range(1500):
        o=rg.integers(0,256,2);X=(d[:,0]*t/12+o[0]).astype(int)%256;Y=(d[:,2]*t/12+o[1]).astype(int)%256;q=abs(A[Y,X].mean()-alvo)
        if b is None or q<b[0]:b=(q,o)
    return b[1]
def _t(h):return terreno(raios(*CENA[h][:2]))
def _c(a):return cena(*a)
if __name__=='__main__':
    from multiprocessing import Pool
    hs=list(CENA)
    OF.update({h:_o(h) for h in hs})
    with Pool(4) as p:TER.update(zip(hs,p.map(_t,hs)))
    with Pool(4) as p:I=p.map(_c,[(o,h) for o in range(4) for h in hs],chunksize=1)
    F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
    # celular: cada opcao em 2x2? -> linhas = horario, colunas = opcao
    P=Image.new('RGB',(150+4*(W_+10),80+4*(H_+10)),(62,74,58));q=ImageDraw.Draw(P)
    for o,n in enumerate(['atual','1 · Aquarela','2 · Ventania','3 · Papel recortado']):q.text((150+o*(W_+10)+W_//2,40),n,font=F(38),fill='white',anchor='mm')
    for j,(h,n) in enumerate(zip(hs,['manhã','dia','tarde','noite'])):
        q.text((75,80+j*(H_+10)+H_//2),n,font=F(32),fill='white',anchor='mm')
        for o in range(4):P.paste(I[o*4+j],(150+o*(W_+10),80+j*(H_+10)))
    P.save('/tmp/ceu/prancha.png')

    # conferencia das emendas: olhando para cima e para os cantos
    Q=Image.new('RGB',(W_*3,H_*3))
    for o in(1,2,3):
        for k,(h,y,pi,a) in enumerate([('tarde',315,50,84),('dia',45,60,0),('noite',0,65,180)]):Q.paste(Image.fromarray(np.clip(ceu(o,h,raios(y,pi,100),a),0,255).astype(np.uint8)),(k*W_,(o-1)*H_))
    Q.save('/tmp/ceu/emendas.png')
