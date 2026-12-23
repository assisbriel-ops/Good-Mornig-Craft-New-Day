"""Lulinhas (1 e 2 comum, 3 e 4 brilhante). So cores da lula adulta da GM; molde da 26.1."""
import sys; sys.path.insert(0,'/mnt/project-files/filhotes/floresta'); sys.dont_write_bytecode=True
from pintor import *
OUT='/mnt/project-files/filhotes/agua/lula/'; E_='assets/minecraft/textures/entity/squid/'; Pi=np.pi
def molde(corpo,yc,bra,yb,r):
    p=[('corpo',None,(0,yc,0),(0,0,0),[corpo])]
    for i in range(8):
        a=i*Pi/4; p.append(('perna',None,(np.cos(a)*r,yb,np.sin(a)*r),(0,-a+Pi/2,0),[bra]))
    return arvore(p)
LULA=molde(((0,0),(-6,-8,-6),(12,16,12)),8,((48,0),(-1,0,-1),(2,18,2)),15,5)
LULINHA=molde(((0,0),(-4,-5,-4),(8,10,8)),13,((0,18),(-1,-.5,-1),(2,6,2)),18.5,3)
def media(a,w,h):                                       # encolhe por area, sem inventar cor
    P=lambda n,m:np.array([[max(0,min((i+1)*m/n,j+1)-max(i*m/n,j)) for j in range(m)] for i in range(n)])*n/m
    return np.einsum('ij,jkc,lk->ilc',P(h,a.shape[0]),a,P(w,a.shape[1]))
def lulinha(arq,olho,claro=0,seed=3,v=None,alto=False):   # alto: olhos da brilhante no lugar dos da vermelha
    v=abrir(E_+arq) if v is None else v; t=np.zeros((32,32,4)); R=np.random.default_rng(seed); glow='glow' in arq
    f=v.copy(); ye=11 if glow and not alto else 4                    # tira os olhos: repete o pixel da mesma linha no meio da testa
    for y in range(12+ye,14+ye):
        for x0 in(13,20): f[y,x0:x0+3]=f[y,16:19]
    corpo=f[12:28,0:48][:,:,:3].reshape(-1,3); topo=f[0:12,12:24,:3].reshape(-1,3); bra=np.r_[f[2:20,48:56,:3].reshape(-1,3)]
    for (cA,cF,pal) in((LULA[0],LULINHA[0],np.r_[corpo,topo]),(LULA[1],LULINHA[1],bra)):
        pal=np.unique(pal,axis=0); lp=oklab(pal)
        for nf,((a,b),(W,H),*_),((u,w_),(w,h),*_) in zip(FACES,faces(cA),faces(cF)):
            src=f[b:b+H,a:a+W,:3]
            if cA['n']=='corpo' and nf=='baixo':        # aro da base: so a moldura do adulto
                src=np.broadcast_to(np.r_[f[b,a:a+W,:3],f[b+H-1,a:a+W,:3]].mean(0),(H,W,3))
            if claro and nf not in('cima','baixo') and cA['n']=='corpo': src=src[:int(H*(1-claro))]
            alvo=oklab(media(src.astype(float),w,h).reshape(-1,3)).reshape(h,w,3)
            for j in range(h):
                for i in range(w):
                    o=np.argsort(np.linalg.norm(lp-alvo[j,i],axis=1))[:6]
                    viz=[t[w_+j,u+i-1,:3] if i else None,t[w_+j-1,u+i,:3] if j else None]
                    q=[k for k in o if not any(z is not None and (pal[k]==z).all() for z in viz)] or list(o)
                    t[w_+j,u+i]=[*pal[R.choice(q[:3])],255]
    # boca 6x6 com os dentinhos alternados, como na adulta
    b=v[0:12,24:36,:3]; lb=oklab(b.reshape(-1,3)).reshape(12,12,3)[...,0]; dente=b[lb>.75]; fundo=b[4:8,4:8].reshape(-1,3)
    for j in range(6):
        for i in range(6):
            anel=i in(0,5) or j in(0,5); d_=anel and (i+j)%2==1
            p=dente if d_ else fundo; t[1+j,17+i,:3]=p[R.integers(len(p))]
    # olhos: pixels da adulta
    ey=v[12+ye:14+ye,13:16,:3]; br=ey[0 if glow else 1,0]; pu=ey[1 if glow else 0,1]; y=8+(7 if glow and not alto else 2)
    y=8+(6 if glow else 3) if olho==3 else y
    D=[(1,1),(5,0)] if olho==2 else [(0,1),(5,1)]
    for x0,k in D:
        t[y:y+2,8+x0:8+x0+olho,:3]=br; t[y+(1 if glow else 0),8+x0+k,:3]=pu
    return t
if __name__=='__main__':
    ops={1:('squid.png',2,0,'igual à adulta'),2:('squid.png',3,0,'olhões'),3:('glow_squid.png',2,0,'igual à adulta'),4:('glow_squid.png',2,.35,'mais clarinha')}
    im={}
    for n,(q,o,c,tx) in ops.items(): salvar(lulinha(q,o,c),f'{OUT}{q[:-4]}-{n}.png'); im[n]=Image.open(f'{OUT}{q[:-4]}-{n}.png')
    F=lambda s:ImageFont.truetype(FONTE,s); W=1500; o=Image.new('RGB',(W,1240)); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for l,(q,a,b,fd) in enumerate((('squid.png',1,2,(112,158,168)),('glow_squid.png',3,4,(150,160,165)))):
        y0=l*620; d.rectangle((0,y0,W,y0+620),fill=fd); d.text((20,y0+28),'a adulta, já na GM',font=F(24),fill='white'); A=Image.open(E_+q)
        cola(render(A,LULA,30,16,9),190,y0+430); cola(render(A,LULA,0,8,4.4),110,y0+605); cola(render(A,LULA,20,-50,4.4),280,y0+605)
        for n,cx in((a,650),(b,1210)):
            d.text((cx-230,y0+12),str(n),font=F(44),fill='white'); d.text((cx-170,y0+28),ops[n][3],font=F(24),fill='white')
            cola(render(im[n],LULINHA,30,16,20),cx,y0+430)
            for dx,(y,p) in zip((-215,-70,75,220),((0,8),(90,8),(180,8),(20,-50))): cola(render(im[n],LULINHA,y,p,8),cx+dx,y0+605)
    o.save(OUT+'lula-rodada1.png')
