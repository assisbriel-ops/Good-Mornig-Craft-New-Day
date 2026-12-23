"""Hoglin adulto do zero: 18 facoquero, 19 javali de brasa, 20 javali-cogumelo (amanita, como a floresta carmesim da GM).
Cada pixel sabe onde fica em 3D, entao manchas, luz e bordas emendam de uma face para a outra."""
import sys; sys.path.insert(0,'/mnt/project-files/filhotes/nether/hoglin'); sys.dont_write_bytecode=True
from molde import *
OUT='/mnt/project-files/filhotes/nether/hoglin/'; B_='assets/minecraft/textures/'
NF=('frente','dir','esq','tras','cima','baixo')
def cor(arq,sel=None,caixa=None):
    a=abrir(B_+arq); a=a[caixa[2]:caixa[3],caixa[0]:caixa[1]] if caixa else a[:a.shape[1]]; p=a[opaco(a)][:,:3]; o=oklab(p); C=np.hypot(o[:,1],o[:,2])
    return p[sel(o[:,0],C,p)] if sel else p
def rabo(x,y):                                          # espiral do porco GM, 6x6, na garupa
    d=['.XXXX.','X....X','X.XX.X','X.X..X','X.XXX.','X.....']; i,j=int(x+3),int(4-y); return 0<=i<6 and 0<=j<6 and d[j][i]=='X'
def pinta(fn,pal,seed=7,grao=.011):
    """fn(peca,face,x,y,z,i,j,w,h)->None ou (material,claridade[,grao]). x,y,z = lugar do pixel dentro da peca, y para cima."""
    t=np.zeros((64,128,4)); R=np.random.default_rng(seed); lab={k:oklab(p)[:,0] for k,p in pal.items()}; ja=set()
    for c in HOGLIN:
        if (c['uv'],c['s']) in ja: continue
        ja.add((c['uv'],c['s']))
        for nf,((u,v),(w,h),o,di,dj,_) in zip([n for n,(a,b) in zip(NF,(lambda W,H,D:((W,H),(D,H),(D,H),(W,H),(W,D),(W,D)))(*c['s'])) if a and b],faces(c)):
            fase=R.integers(0,3,w); G=R.normal(0,1,(h//3+3,w))   # pelo curto: tracinhos de 3 px em pe
            for j in range(h):
                for i in range(w):
                    q=o+di*(i+.5)+dj*(j+.5); r=fn(c['n'],nf,*q,i,j,w,h)
                    if r is None: continue
                    m,L,*g=r; L+=G[(j+fase[i])//3,i]*(g[0] if g else grao); d=abs(lab[m]-L); s=np.argsort(d)[:8]; y,x=v+j,u+i
                    viz=[t[y,x-1,:3] if i else None,t[y-1,x,:3] if j else None]
                    b=[k for k in s if not any(z is not None and (pal[m][k]==z).all() for z in viz)] or list(s); t[y,x]=[*pal[m][b[R.integers(min(3,len(b)))]],255]
    return t
lin=lambda a,b,t:a+(b-a)*min(1,max(0,t))
OLHO=cor('entity/hoglin/hoglin.png',lambda L,C,p:(p==47).all(1))
def base(P):
    """Partes comuns. P: claridades e materiais de cada bicho."""
    alt={k:v for k,v in enumerate([5,6,7,7,6,7,6,6,5,6,5,4,5,4,3,3,2,2,1])}   # crina: alta na nuca, some nas costas
    def fn(n,f,x,y,z,i,j,w,h):
        if n.startswith('presa'): return ('osso',lin(.72,.92,(y+0)/11),.004)
        if n=='crina':
            k=int(z+9); a=alt[k]; yy=y+7                # yy = altura acima das costas
            return None if yy>a else P['crina'](yy,a,k)
        if n.startswith('orelha'): return P['orelha'](f,x,y,z)
        if n[0]=='p':
            H=14 if n[1]=='f' else 11; d=-y              # d = distancia do alto da perna
            if f=='baixo': return ('casco',P['casco']-.03,.005)
            if d>H-2: return ('casco',P['casco']-(.05 if f=='frente' and i in((w-1)//2,) else 0),.005)
            return P['perna'](f,x,y,z,d,H)
        if n=='cabeca': return P['cabeca'](f,x,y,z,i,j)
        r=P['corpo'](f,x,y,z)
        if f=='tras' and rabo(x,y+P.get('rabo',0)): return (r[0],r[1]-.07,.004)
        return r
    return fn
def rosto(f,x,y,z,pele,Lt,Ld,sobr=.07,larg=1):
    """Olhos, sobrancelha, focinho e boca sobre a pele. Lt/Ld = claridade em cima / do lado."""
    X=abs(x)
    if f=='cima':
        k=int(-z)                                       # 0 na nuca, 18 na ponta do focinho
        if k==8 and 4<X<4+1.01*larg+.01: return ('olho',.31,0)
        if k in(6,7) and 3<X<6 and not(k==7 and X<4) and not(k==6 and X>5.01): return (pele,Lt-sobr,.004)
        return (pele,Lt+.025*(1-X/7)+(.02 if k>16 else 0))
    if f=='frente':
        if 1.9<X<4.1 and 0<y<2: return ('narina',.24,.003)
        return (pele,Lt+.01-.05*(3-y)/6,.006)
    if f in('dir','esq'):
        if -2<y<-1 and -17<z<-8 or -1<y<0 and -9<z<-7: return (pele,Ld-.09,.004)
        return (pele,lin(Ld-.05,Ld+.03,(y+3)/6))
    return (pele,Ld-.08)
def tufo(k,x,F): return k<F[min(int(abs(x)),6)]          # franja da testa caindo da crina
def h18():
    br=lambda L,C,p:(C>.035)&(L>.33); pal=dict(pele=np.r_[cor('entity/piglin/piglin_brute.png',lambda L,C,p:(C>.03)&(C<.075)&(L>.3))],juba=cor('entity/fox/fox.png',lambda L,C,p:C>.09),
        creme=cor('entity/fox/fox.png',lambda L,C,p:(L>.75)&(C<.05)),osso=cor('item/bone.png'),casco=cor('entity/piglin/piglin_brute.png',lambda L,C,p:L<.36),narina=cor('entity/piglin/piglin_brute.png',lambda L,C,p:L<.32),olho=OLHO)
    R=np.random.default_rng(3); fr=R.integers(0,2,40)
    def corpo(f,x,y,z):
        if f=='cima':
            if abs(x)<1.1+(z<3)*1 and z<8: return ('juba',.50+.05*(abs(x)<1))
            return ('pele',.535-.03*abs(x)/8)
        if f=='baixo': return ('pele',.38)
        return ('pele',lin(.39,.515,(y+7)/14))
    def cab(f,x,y,z,i,j):
        k=int(-z)
        if f=='cima' and tufo(k,x,(5,4,3,2,1,0,0)): return ('juba',.60-.03*(k==0))
        if f in('dir','esq') and -12<z<-3 and y<-.1-fr[int(-z)]: return ('creme',.84-.03*(int(z)%2),.004)   # suicas claras
        if f=='cima' and k in(10,11) and 5<abs(x)<7: return ('pele',.58-.05*(k==11),.004)   # verruguinhas
        return rosto(f,x,y,z,'pele',.53,.47)
    return pinta(base(dict(corpo=corpo,cabeca=cab,casco=.31,crina=lambda y,a,k:('juba',lin(.50,.69,(y+3)/(a+3))-(.025 if k%2 else 0),.006),
        orelha=lambda f,x,y,z:('pele',.42 if f=='baixo' else .49),perna=lambda f,x,y,z,d,H:('pele',lin(.46,.39,d/H)-(.03 if d<2 else 0)))),pal)
def h19():
    pal=dict(pele=cor('block/basalt_side.png',lambda L,C,p:L>.2),fogo=np.r_[cor('block/fire_0.png'),cor('block/magma.png',lambda L,C,p:L>.55)],brasa=np.r_[cor('block/magma.png',lambda L,C,p:L>.3),cor('entity/blaze.png',lambda L,C,p:(C>.09)&(L<.62))],
        osso=cor('item/bone.png'),casco=cor('block/magma.png',lambda L,C,p:(L>.25)&(L<.4)),narina=cor('block/magma.png',lambda L,C,p:L>.6),olho=cor('block/fire_0.png'))
    def corpo(f,x,y,z):
        if f=='cima':
            X=abs(x); q=(13-z)/26
            if z<9-X*1.5 and X<4: return ('brasa',(.70,.56,.44,.36)[int(X)])
            return ('pele',.385-.03*X/8)
        if f=='baixo': return ('pele',.27)
        return ('pele',lin(.27,.37,(y+7)/14))
    def cab(f,x,y,z,i,j):
        k=int(-z); X=abs(x)
        if f=='cima':
            if tufo(k,x,(4,3,2,1,0,0,0)): return ('fogo',.80-.04*k)
            if tufo(k,x,(5,4,3,2,1,0,0)): return ('brasa',.50)
        r=rosto(f,x,y,z,'pele',.385,.34,.05)
        if r[0]=='olho': return ('olho',.78,0)
        if r[0]=='narina': return ('narina',.66,.003)
        return r
    def perna(f,x,y,z,d,H):
        e=H-2-d
        return ('brasa',.60 if e<1 else .42) if e<2 else ('pele',lin(.33,.27,d/H))
    return pinta(base(dict(corpo=corpo,cabeca=cab,casco=.30,crina=lambda y,a,k:('fogo',lin(.90,.70,(y+0)/a)-(.02 if k%2 else 0),.006),
        orelha=lambda f,x,y,z:('pele',.31 if f=='baixo' else .37),perna=perna)),pal)
def h20():
    lar=lambda L,C,p:C>.12; pal=dict(capa=np.r_[cor('block/crimson_nylium.png',lar),cor('block/nether_wart_block.png',lar),cor('block/crimson_nylium_side.png',lar)],branco=cor('block/nether_wart_block.png',lambda L,C,p:L>.85),
        pele=cor('block/crimson_stem.png'),osso=cor('item/bone.png'),casco=cor('entity/piglin/piglin_brute.png',lambda L,C,p:L<.45),narina=cor('entity/piglin/piglin_brute.png',lambda L,C,p:L<.45),olho=OLHO)
    # pintas (s,z,raio): s anda pelas costas e desce pelos lados
    pin=[(-5,-9,1.7),(5.5,-5.5,1.3),(-4.5,-1.5,1.3),(5,3,1.7),(-5,6,1.7),(3,10,1),(-11.5,-4.5,1.3),(-11,3,1.7),(-11,-10,1),(11,-9,1.7),(11,-1,1),(11.5,7.5,1.3),(-11,10,1)]
    def capa(s,z,prof,borda):                           # prof = quanto ja desceu
        for a,b,r in pin:
            d=max(abs(s-a),abs(z-b))*.6+np.hypot(s-a,z-b)*.4
            if d<r: return ('branco',.96-.03*(z>b),.004)
            if d<r+.9: return ('capa',.615)
        return ('capa',lin(.69,.625,prof/borda) if borda-prof>1 else .575)
    def corpo(f,x,y,z):
        if f=='cima': return capa(x,z,0,7) if abs(x)>1 or z>9 else ('capa',.645)
        if f=='baixo': return ('pele',.60)
        l=z if f in('dir','esq') else x+40; borda=6.2+1.3*np.sin(l*.62+(0 if x<0 else 1.5)); prof=7-y
        if prof<borda:
            if f in('dir','esq'): return capa(np.sign(x)*(8+prof),z,prof,borda)
            return capa(x,13+prof,prof,borda)
        return ('pele',lin(.62,.745,(y+7)/8)-(.05 if prof<borda+1 else 0))
    def cab(f,x,y,z,i,j):
        k=int(-z); X=abs(x); b=6.4-.055*X*X             # chapeuzinho na testa
        if f=='cima' and k<b:
            d=np.hypot(x-2.5,k-2)
            if d<1.6: return ('branco',.95,.004)
            if np.hypot(x+4,k-3)<1.1: return ('branco',.95,.004)
            return ('capa',.67 if b-k>1 else .575)
        if f in('dir','esq') and k<3.4 and y>0: return ('capa',.64 if k<2.5 else .575)
        if f=='cima' and k<b+1: return ('pele',.70)
        return rosto(f,x,y,z,'pele',.755,.71,.08)
    def crina(y,a,k):
        return ('branco',.95,.004) if a-y<1.3 and k%3==1 and a>3 else ('capa',lin(.56,.69,y/a)-(.02 if k%2 else 0),.006)
    return pinta(base(dict(corpo=corpo,cabeca=cab,casco=.40,crina=crina,rabo=3,orelha=lambda f,x,y,z:('pele',.66) if f=='baixo' else ('capa',.64),
        perna=lambda f,x,y,z,d,H:('pele',lin(.72,.63,d/H)-(.04 if d<2 else 0)))),pal)
def mostra(ops,saida,fundo=(150,128,118),cols=4,adulto=None):
    F=lambda s:ImageFont.truetype(FONTE,s); W=1500; w=W//len(ops); o=Image.new('RGB',(W,900),fundo); d=ImageDraw.Draw(o)
    for k,(num,tx,im) in enumerate(ops):
        cx=k*w+w//2; d.text((cx,30),num,font=F(40 if len(num)<4 else 28),fill='white',anchor='mm'); d.text((cx,66),tx,font=F(22),fill='white',anchor='mm')
        for (y,p,e,yy,dx) in((38,20,9.2,430,0),(0,14,6,635,-w*.23),(90,12,5,635,w*.17),(218,28,6,870,0)):
            r=render(im,HOGLIN,y,p,e); o.paste(r,(int(cx+dx-r.width/2),yy-r.height),r)
    o.save(saida)
if __name__=='__main__':
    A=[('atual','',Image.open(B_+'entity/hoglin/hoglin.png'))]
    for n,fz,nm,tx in((18,h18,'facoquero','facóquero, o javali africano'),(19,h19,'brasa','javali de brasa'),(20,h20,'cogumelo','javali-cogumelo')):
        salvar(fz(),f'{OUT}{nm}-{n}.png'); A.append((str(n),tx,Image.open(f'{OUT}{nm}-{n}.png')))
    mostra(A,OUT+'hoglin-rodada6.png')
