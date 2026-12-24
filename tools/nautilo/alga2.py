"""Alga (cores do kelp da GM) grudada na concha, molhada, caindo de cima. 21 escorrida, 22 enrolada, 23 cabeleira."""
from alga1 import *
import rosto1
TALO=de_hex(['#5A6500','#5A6500','#6D7200']);FOL=de_hex(['#757800','#7F7E00','#8E8700','#A59500','#BDA515','#CAB12B'])   # pixels do kelp e do kelp_plant
R_=np.random.default_rng
def fita(D,l,a,v0,v1,sem,folha=True,larg=1):
    """fita que desce de v0 ate v1 (v conta para cima; acima de 18 ja e o topo da concha)"""
    r=R_(sem);n=v0-v1;x=a;lado_=1 if sem%2 else -1
    for k in range(n):
        v=v0-k
        if k and r.random()<.24: x+=int(r.choice([-1,1]))
        fim=n-k
        D[l,x,v]=FOL[min(5,6-fim)] if fim<=3 else TALO[int(r.integers(3))]
        if larg==2 and fim>2: D.setdefault((l,x+1,v),FOL[int(r.integers(0,3))])
        if folha and v<18 and k%4==2 and fim>3:                     # folha molhada: sai do talo e cai
            for q,(dx,dv) in enumerate(((1,0),(2,-1),(2,-2),(3,-3))): D.setdefault((l,x+lado_*dx,v+dv),FOL[q+1 if q<3 else 5 if r.random()<.6 else 4])
            lado_*=-1
def mapa(op):
    D={}
    if op=='21':
        for l,a,v0,v1,s in(('L',-5,24,3,1),('L',2,25,8,2),('O',-4,25,3,5),('O',4,24,9,6),('T',-4,24,8,7),('T',2,25,2,8),('F',-3,24,11,9)): fita(D,l,a,v0,v1,s)
    if op=='23':
        for l in 'LOTF':
            r=R_(ord(l))
            for a in range(-7 if l in 'LO' else -6,7,2):
                c=int(r.integers(4,16)) if l!='F' else int(r.integers(3,8));fita(D,l,a,25-int(r.integers(0,3)),18-c,int(r.integers(99)),folha=c>9 and a%4==0,larg=1+(a%3==0))
    return D
PLANOS=[(np.array([.36,1,.50]),11.2)]   # uma volta inclinada em torno da concha
def enrolada(p,n,g):
    x,y,z=p;f=lado(n);melhor=None
    for q,(N_,c) in enumerate(PLANOS):
        h=(c-N_[0]*x-N_[2]*z)/N_[1]                        # altura do talo nessa coluna
        inc=max(1,abs(N_[2] if f in 'LO' else N_[0]))
        d=h-y;a=int(np.floor(z if f in 'LO' else x))+q*2
        if abs(d)<=.5*inc+.05: return TALO[int(abs(g*7))%3]
        if d>0 and melhor is None:
            e=int(np.ceil(d-.5));m=a%6
            if m==0 and e<=3: melhor=FOL[min(5,e)]
            elif m==1 and 3<=e<=5: melhor=FOL[min(5,e)]
            elif m==3 and e<=2: melhor=FOL[e]
    return melhor
def alga(op):
    rosto1.ALGA=dict(musgo=[(99,99,99,0)],fios=[]);out=rosto1.monta('17');base=out.copy();D=mapa(op);T={}
    if op=='22':                                           # no topo a volta passa por cima, com folhas deitadas
        x_=-1
        r=R_(3)
        for k in range(16):
            zz=7-k
            if k and r.random()<.45: x_+=int(r.choice([-1,1]))
            T[x_,zz]=TALO[int(r.integers(3))]
            if k%4==1:
                s=1 if k%8==1 else -1
                for i,(dx,dz) in enumerate(((1,0),(2,-1),(3,-1),(4,-2))): T.setdefault((x_+s*dx,zz+dz),FOL[i+1 if i<3 else 5])
    def cor(p,n,g):
        if n[1]<-.5 or op=='22' and p[2]>4 and p[1]<5: return None
        if op=='22':
            if n[1]>.5: return T.get((int(np.floor(p[0])),int(np.floor(p[2]))))
            return enrolada(p,n,g)
        for l,a,v in onde(p,n)[:4]:
            q=D.get((l,int(np.floor(a)),int(np.floor(v))+0))
            if q is not None: return q
    P=[(p,n,g,Y,X) for nome,face,p,n,g,Y,X in pixels() if nome in('casco','saia')]
    achou={}
    for p,n,g,Y,X in P: achou[tuple(np.round(p,2))+(lado(n),)]=cor(p,n,g)
    for p,n,g,Y,X in P:
        f=lado(n);q=achou[tuple(np.round(p,2))+(f,)]
        if q is not None: out[Y,X,:3]=q;continue
        t1=np.array([0,0,1.]) if f in 'LO' else np.array([1.,0,0]);t2=np.array([0,1.,0]) if f!='C' else np.array([0,0,1.])
        viz=lambda d:achou.get(tuple(np.round(p+d,2))+(f,)) is not None
        L=oklab(base[Y,X,:3].reshape(1,3).astype(float))[0]
        if np.hypot(*oklab(ve[Y,X,:3].reshape(1,3).astype(float))[0][1:])>.07 and (viz(t1) or viz(-t1) or viz(t2) or viz(-t2)): L=np.array(tom(RAMP(['#8A7F6C','#A79C86','#B9AF9A']),.35+.03*(min(p[1],20)-6)+.12*g))
        if viz(t2): L[0]-=.06                              # sombra colada embaixo da folha: parece grudada
        out[Y,X,:3]=np.clip(np.rint(rgb(L.reshape(1,3))[0]),0,255)
    return out
if __name__=='__main__':
    for k in('21','22','23'): Image.fromarray(alga(k)).save(f'nautilo-{k}.png')
    F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1560,1050;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    def cola(m,cx,cy): o.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m)
    for i,(n,t,s) in enumerate([('21','escorrida','cai de cima e gruda nos lados, folhas para baixo'),('22','enrolada','deu a volta na concha e ficou presa'),('23','cabeleira','um monte de fitas molhadas por cima')]):
        im=Image.open(f'nautilo-{n}.png');cx=260+i*520
        d.text((cx,38),f'{n}  {t}',font=F(27),fill='white',anchor='mm');d.text((cx,72),s,font=F(17,0),fill='#E4EEF0',anchor='mm')
        cola(render(im,NAUTILO,140,20,17),cx,310);cola(render(im,NAUTILO,90,4,8),cx-128,650);cola(render(im,NAUTILO,270,4,8),cx+128,650);cola(render(im,NAUTILO,320,28,9),cx-115,890);cola(render(im,NAUTILO,215,20,9),cx+125,890)
    o.save('nautilo-rodada9.png')
