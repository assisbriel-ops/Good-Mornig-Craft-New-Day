"""Potrinho zumbi e potrinho esqueleto."""
from marcas3 import *
def zumbi(costela):
    v=abrir(H+'horse_zombie.png'); cab=v[20:25,0:7,:3]; l=lum(cab); y,x=np.unravel_index(l.argmax(),l.shape); a=v[opaco(v)][:,:3]; q=oklab(a); C=np.hypot(q[:,1],q[:,2]); h=np.degrees(np.arctan2(q[:,2],q[:,1]))%360
    red=a[(h<40)&(C>.09)]; red=np.unique(red,axis=0); red=red[np.argsort(lum(red))]; print('vermelhos',len(red)); b=base()
    t=pinta('zombie',b,dict(E=cab[y:y+1,x])); f,_=adulto('zombie'); clara=oklab(f['N']); clara=clara[clara[:,0]>np.quantile(clara[:,0],.6)].mean(0); G=np.unique(a,axis=0); LG=oklab(G); vis=set()
    esc=oklab(f['H']).mean(0)
    for q_ in POTRO:
        for F,((u,vv),(w,h_),o,di,dj,n) in enumerate(faces(q_)):
            for j in range(h_):
                for i in range(w):
                    y,x=vv+j,u+i
                    if (y,x) in vis: continue
                    vis.add((y,x)); X,Y,Z=o+di*(i+.5)+dj*(j+.5); k=q_['n']; s=0; m=clara
                    if k=='corpo' and costela and F in(1,2) and -3<Z<4:
                        c=int(np.floor(Z)); s=(0,.55,.62,.55,.35,0,0)[j] if c%2==0 else 0
                        if not s and 1<=j<=3: s,m=.22,esc
                    if k=='corpo' and not costela:                                              # machucado, no lugar do da mae
                        if F==1 and (j,int(np.floor(Z))) in((1,1),(2,0),(2,1),(2,2),(3,1),(3,0),(1,2)): t[y,x,:3]=red[(i+j)%len(red)]; continue
                        if F==1 and (j,int(np.floor(Z))) in((1,0),(2,3),(2,-1),(3,2),(4,0),(0,1),(4,1),(1,3),(3,-1)): s,m=.45,esc
                    if s: a_=oklab(t[y:y+1,x,:3])[0]; a_=a_+(m-a_)*s; t[y,x,:3]=G[((LG-a_)**2).sum(1).argmin()]
    return t
def esqueleto(fechado,seed=5):
    v=abrir(H+'horse_skeleton.png'); P=np.unique(v[opaco(v)][:,:3],axis=0); P=P[np.hypot(*oklab(P)[:,1:].T)<.012]; L=lum(P)   # sem os marrons da sela
    R=np.random.default_rng(seed); t=np.zeros((64,64,4)); vis=set(); OSS,SOM,ESC=.86,.74,.50
    def quem(k,p,F,i,j,q):
        X,Y,Z=p
        if k=='cabeca':
            if F in(1,2) and j in(1,2) and -9.1<Z<-7: return float(L.min())                                  # orbita
            if F==0 and j==1 and i in(1,4): return ESC
            return OSS-(.02*j if F<4 else .05 if F==5 else 0)
        if k=='orelha': return SOM if F==0 and j>0 else OSS
        if k=='pescoco': return ESC+.16 if j%3==2 else OSS-.03
        if k=='rabo': return ESC+.16 if int(Z-6)%3==2 else OSS-.04
        if k=='perna':
            if Y<2 or F==5: return .60
            if fechado: return SOM-.06 if j in(3,6) else OSS-.02*(j>3)
            cx,cz=q['o'][0]+1.5,q['o'][2]+1.5; dentro=(X-cx)*np.sign(cx)<-.4 and Z-cz>.4
            return None if dentro and j in(2,3,5) else OSS-.02 if j!=4 else OSS
        if F==4: return (OSS if abs(X)<1 or abs(Z)>4.5 or int(np.floor(Z))%2==0 else (SOM-.02 if fechado else None)) if abs(X)<4 else None
        if F==5: return ESC+.04 if fechado else (SOM if abs(X)<1 else None)
        if F in(0,3):
            if fechado: return OSS-.02 if abs(X)>2 or j<2 else SOM-(.05 if j%2 else 0)
            return OSS-.02 if abs(X)>2 or j<2 else None
        if Z>3.9 or Z<-3.9: return OSS-.015*j
        if j==0: return OSS
        if int(np.floor(Z))%(3 if fechado else 2)==0 and j<(6 if fechado else 5): return OSS-.03-.01*j
        return ESC+.04 if fechado else None
    for q in POTRO:
        for F,((u,vv),(w,h),o,di,dj,n) in enumerate(faces(q)):
            for j in range(h):
                for i in range(w):
                    y,x=vv+j,u+i
                    if (y,x) in vis: continue
                    vis.add((y,x)); a=quem(q['n'],o+di*(i+.5)+dj*(j+.5),F,i,j,q)
                    if a is None: continue
                    z=np.argsort(abs(L-a-R.normal(0,.012)))[:4]; z=[r for r in z if abs(L[r]-a)<.045] or [z[0]]; viz=[t[y,x-1,:3] if x else None,t[y-1,x,:3] if y else None]; z=[s for s in z if not any(m is not None and (P[s]==m).all() for m in viz)] or list(z); t[y,x]=[*P[R.choice(z[:3])],255]
    return t
if __name__=='__main__':
    for n,k in((30,False),(31,True)): salvar(zumbi(k),f'{OUT}zumbi-{n}.png')
    for n,k in((32,False),(33,True)): salvar(esqueleto(k),f'{OUT}esqueleto-{n}.png')
    I=lambda a:Image.open(a).convert('RGBA'); ab=lambda g:[dict(c,aberto=True) for c in g]
    prancham([(I(H+'horse_zombie.png'),CAVALO,POTRO,12,'zumbi, adulto atual',[(30,I(OUT+'zumbi-30.png'),'igual ao adulto'),(31,I(OUT+'zumbi-31.png'),'costelinhas aparecendo')]),
              (I(H+'horse_skeleton.png'),ab(CAVALO),ab(POTRO),12,'esqueleto, adulto atual',[(32,I(OUT+'esqueleto-32.png'),'vazado, igual ao adulto'),(33,I(OUT+'esqueleto-33.png'),'fechado, mais simples')])],'mortos-rodada9.png')
