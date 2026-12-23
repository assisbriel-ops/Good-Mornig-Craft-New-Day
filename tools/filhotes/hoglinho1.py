"""Filhotes do hoglin e do zoglin (26.1, 64x64). Cor e claridade lidas do adulto, face por face. Listras = o javalizinho de verdade nasce listrado."""
import sys; sys.path.insert(0,'/mnt/project-files/filhotes/nether/hoglin'); sys.dont_write_bytecode=True
from molde import *
OUT='/mnt/project-files/filhotes/nether/filhotes-hoglin/'; E_='assets/minecraft/textures/entity/'
_a=.8727
HOGLINHO=arvore([T('cabeca',(0,13,-7),(_a,0,0),((0,0),(-5,-2.2605,-10.547),(10,4,12))),T('presa1',(0,0,0),Z,((44,29),(-7,-4.0981,-8.4879),(2,5,2)),'cabeca'),T('presa2',(0,0,0),Z,((52,29),(5,-4.0981,-8.4879),(2,5,2)),'cabeca'),
 T('corpo',(0,24,0),Z,((0,16),(-4,-14,-7),(8,8,14))),T('crina',(0,24,0),Z,((24,39),(0,-18,-8),(0,6,11))),
 T('orelha1',(-5,-1,-1.5),(0,0,-_a),((32,5),(-5.1,-.5,-2),(6,1,4)),'cabeca'),T('orelha2',(5,-1,-1.5),(0,0,_a),((32,0),(-.9,-.5,-2),(6,1,4)),'cabeca'),
 T('pt1',(-2.5,18,4.5),Z,((0,47),(-1.5,0,-1.5),(3,6,3))),T('pt2',(2.5,18,4.5),Z,((12,47),(-1.5,0,-1.5),(3,6,3))),
 T('pf1',(-2.5,18,-4.5),Z,((0,38),(-1.5,0,-1.5),(3,6,3))),T('pf2',(2.5,18,-4.5),Z,((12,38),(-1.5,0,-1.5),(3,6,3)))])
[c.update(esp=1) for c in HOGLINHO if c['n']=='orelha2']
RABO=['.XXX.','X...X','X.X.X','X.XX.','X....']
ALT=[3,4,4,3,4,3,3,2,2,1,1]                              # crina, da nuca para tras
def cores(arq,x0,x1,y0,y1,sel): p=abrir(arq)[y0:y1,x0:x1]; p=np.unique(p[opaco(p)][:,:3],axis=0); o=oklab(p); return p[sel(o[:,0],np.hypot(o[:,1],o[:,2]))]
def filhote(zumbi,listras,seed=6):
    ad=abrir(E_+('hoglin/zoglin.png' if zumbi else 'hoglin/hoglin.png')); po={c['n']:c for c in HOGLIN}; R=np.random.default_rng(seed); t=np.zeros((64,64,4)); info={}
    def face(n,nf):                                      # pixels do adulto + claridade tipica por altura
        if (n,nf) not in info:
            c=po[n]; (a,b),(w,h),*_=dict(zip(nomes(c),faces(c)))[nf]; f=ad[b:b+h,a:a+w]; L=np.full((h,w),np.nan); m=f[...,3]>128; L[m]=oklab(f[m][:,:3])[:,0]
            info[n,nf]=f,L
        return info[n,nf]
    tudo=ad[opaco(ad)][:,:3]; tudo=np.unique(tudo,axis=0); k=oklab(tudo); C=np.hypot(k[:,1],k[:,2]); pele=tudo[C>.03]; olho=np.array([[47,47,47.]])
    fc,Lc=face('cabeca','cima'); olho=np.unique(fc[(np.ptp(fc[...,:3],axis=2)<6)&(Lc<.4)][:,:3],axis=0)
    crn=face('crina','dir')[0]; crn=np.unique(crn[opaco(crn)][:,:3],axis=0); osso=np.unique(np.r_[tuple(face('presa1',f)[0].reshape(-1,4) for f in('frente','dir','cima'))][:,:3],axis=0)
    pf=face('pf1','frente')[0]; casco=np.unique(pf[-1,:,:3],axis=0)
    if zumbi: lis=cores('assets/minecraft/textures/block/birch_planks.png',0,16,0,16,lambda L,C:L>0)
    else: lis=cores('assets/minecraft/textures/block/stripped_cherry_log.png',0,16,0,16,lambda L,C:L>.7)
    pl=oklab(pele)[:,0]; meio=lambda p:np.array([np.round(a*.5+pele[np.argsort(abs(pl-.47))[k%12]]*.5) for k,a in enumerate(p)]); lism=meio(lis)   # tom do meio nas pontas da listra
    med=lambda n,nf,q:float(np.nanmedian(face(n,nf)[1][min(int(q*face(n,nf)[1].shape[0]),face(n,nf)[1].shape[0]-1)]))
    li=.70 if not zumbi else .69
    corte=R.integers(0,2,(8,32))
    vao=((6,13),(0,7,13),(0,1,5,11,12,13)); viva=lambda k,c:0<=c<14 and c not in vao[k]
    def fn(n,nf,x,y,z,i,j,w,h):
        X=abs(x); q=(j+.5)/h
        if n=='crina':
            kk=int(z+8); yy=y-14; a=ALT[kk]              # yy = acima das costas
            return None if yy>a else (crn,np.percentile(oklab(crn)[:,0],25+50*(yy+2)/(a+2))-(.02 if kk%2 else 0),.004)
        if n.startswith('presa'): return (osso,med(n,nf,q),.004)
        if n.startswith('orelha'): return (pele,med(n,nf,q),.008)
        if n[0]=='p':
            if nf=='baixo': return (casco,med(n,nf,q),.004)
            if nf!='cima':
                sobe=1+(zumbi and corte[int(n[2])+(4 if n[1]=='f' else 0),i+3*nomes(HOGLINHO[-1]).index(nf)])
                if h-j<=sobe: return (casco,med(n,nf,.97),.005)
            return (pele,med(n,nf,q*.72),.011)
        if n=='cabeca':
            if nf=='cima':
                kk=j                                     # 0 na nuca, 11 no focinho
                L=med(n,nf,q)
                if kk==5 and 3<X<4: return (olho,.31,0)
                if kk==4 and 2<X<4: return (pele,L-.065,.004)
                if kk<(2,2,1,0,0)[min(int(X),4)]: return (pele,L-.075,.006)
                if listras and kk<4 and 2<X<3 : return (lism,np.median(oklab(lism)[:,0]),.012)
                return (pele,L,.010)
            if nf=='frente':
                if 1<X<3 and j==2: return (pele if zumbi else pele,.24,.003)
                return (pele,med(n,nf,.3),.008)
            if nf in('dir','esq'):
                m=-z                                     # boca: um risquinho perto do focinho
                if j==2 and 5<m<10.6: return (pele,med(n,nf,.4)-.08,.004)
            return (pele,med(n,nf,q),.010)
        L=med('corpo',nf,q)
        if nf=='tras':
            a,b=int(x+3),j-1
            if 0<=a<5 and 0<=b<5 and x>-3 and RABO[b][a]=='X': return (pele,L-.075,.004)
        if listras and nf in('cima','dir','esq'):
            c=int(z+7); fx=None
            if nf=='cima':
                if 2<X<3: fx=(0,c not in(5,11,13))
            else:
                if j==1: fx=(1,c not in(0,4,9,13))
                if j==4: fx=(2,c not in(0,1,7,8,12,13))
            if fx and fx[1]:
                ponta=not all(viva(fx[0],c+e) for e in(-1,1)); p=lism if ponta else lis
                return (p,np.median(oklab(p)[:,0])-(0,.03,.06)[fx[0]],.022)
        return (pele,L,.012)
    for c in HOGLINHO:
        for nf,((u,v),(w,h),o,di,dj,_) in zip(nomes(c),faces({k:x for k,x in c.items() if k!='esp'})):
            fase=R.integers(0,3,w); G=R.normal(0,1,(h//3+3,w))
            for j in range(h):
                for i in range(w):
                    r=fn(c['n'],nf,*(o+di*(i+.5)+dj*(j+.5)),i,j,w,h)
                    if r is None: continue
                    p,L,g=r; lab=oklab(p)[:,0]; s=np.argsort(abs(lab-(L+G[(j+fase[i])//3,i]*g)))[:8]; y,x=v+j,u+i
                    viz=[] if c['n'][:2]=='pr' else [t[y,x-1,:3] if i else None,t[y-1,x,:3] if j else None]; b=[k for k in s if not any(q is not None and (p[k]==q).all() for q in viz)] or list(s)
                    t[y,x]=[*p[b[R.integers(min(3,len(b)))]],255]
    return t
if __name__=='__main__':
    A={}
    for n,(z,l,tx) in {1:(0,0,'igual ao adulto'),2:(0,1,'listradinho'),3:(1,0,'igual ao adulto'),4:(1,1,'listradinho')}.items():
        p=f'{OUT}{"zoglin" if z else "hoglin"}-{n}.png'; salvar(filhote(z,l),p); A[n]=(Image.open(p),tx)
    ad=lambda r:Image.open(E_+'hoglin/'+r)
    for k,(r,a,b,f) in enumerate((('hoglin.png',1,2,(176,150,138)),('zoglin.png',3,4,(124,146,110)))): prancha(A,[(r,a,b)],f'/tmp/p{k}.png',ad,HOGLIN,HOGLINHO,ea=7.6,ef=16.5,fundo=(f,f))
    o=Image.new('RGB',(1500,1240)); [o.paste(Image.open(f'/tmp/p{k}.png'),(0,620*k)) for k in(0,1)]; o.save(OUT+'hoglinhos-rodada1.png')
    o=Image.new('RGB',(1200,900),(150,150,130))
    for n in A:
        for k,(y,e) in enumerate(((0,18),(90,16),(180,18))): m=render(A[n][0],HOGLINHO,y,12,e); o.paste(m,(10+390*k,10+220*(n-1)),m)
    o.save('/tmp/z.png')
