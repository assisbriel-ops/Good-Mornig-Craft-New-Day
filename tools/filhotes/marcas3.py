"""Marca de pintas pretas do potro e a roupa da lhaminha do mercador."""
from marcas2 import *
def marcap(alfa,seed=3):
    a=abrir(H+'horse_markings_blackdots.png'); C=np.unique(a[a[...,3]>0.5*a[...,3].max()][:,:3],axis=0); C=C[lum(C)<=np.quantile(lum(C),.6)]; R=np.random.default_rng(seed); t=np.zeros((64,64,4)); vis=set()
    for q in POTRO:
        for F,((u,v),(w,h),o,di,dj,n) in enumerate(faces(q)):
            for j in range(h):
                for i in range(w):
                    if (v+j,u+i) in vis: continue
                    vis.add((v+j,u+i)); s=alfa(q['n'],o+di*(i+.5)+dj*(j+.5),F,i,j)
                    if s>0: t[v+j,u+i]=[*C[R.integers(len(C))],round(255*min(1,s*(1+R.normal(0,.035))))]
    return t
def f26(k,p,F,i,j):                                     # manto escuro que desce do lombo e some
    if not livre(k,p,F,i,j) or k in('perna','cabeca'): return 0
    X,Y,Z=p
    if k=='pescoco': return .45*float(np.interp(Z,(-7,-4.5),(0,1))) if F in(1,2) else 0
    if F==5: return 0
    s=.72*float(np.interp(Y+.35*np.sin(Z*.9+X*.4),(10.8,14.2),(0,1)))
    return s if s>.05 else 0
P27=[('corpo',c,(r,r,r),.72) for c,r in(((-4,10.5,4.5),1.4),((-4,12.5,.5),1.75),((-4,11.5,-3.5),1.3),((4,11.5,4.5),1.75),((4,13.5,.5),1.3),((4,10.5,-3.5),1.4),((1.5,15,3.5),1.75),((-1.5,15,0),1.4),((1.5,15,-3.5),1.3),((-1,11.5,7),1.4))]   # centros no meio do pixel: pinta redonda
f27=bolhas(P27,.5)
def fr(c0): return np.unique(np.array(c0),axis=0)
def roupa(cabresto,seed=4):
    a=abrir('assets/minecraft/textures/entity/llama/decor/trader_llama.png'); px_=a[a[...,3]>127][:,:3]; l=oklab(px_); C=np.hypot(l[:,1],l[:,2]); h=np.degrees(np.arctan2(l[:,2],l[:,1]))%360
    f=dict(A=px_[(h>180)&(h<260)],V=px_[(h<32)&(l[:,0]<.42)],B=px_[(h<45)&(l[:,0]>=.42)&(C>.05)],T=px_[(h>48)&(h<75)&(l[:,0]<.52)],G=px_[(h>48)&(h<80)&(l[:,0]>=.60)])
    print({k:len(v) for k,v in f.items()}); f={k:fr(v) for k,v in f.items()}; LA={k:lum(v) for k,v in f.items()}; R=np.random.default_rng(seed); t=np.zeros((64,64,4)); vis=set()
    q_=lambda k,x:float(np.quantile(LA[k],x))
    def quem(k,p,F,i,j):
        X,Y,Z=p
        if k=='corpo':
            if F==4 and -3<Z<6: return ('B',.6) if Z<-2 or Z>5 else ('A',.85)
            if F in(1,2) and -3<Z<6:
                if j<4 and (Z<-2 or Z>5): return 'B',.5
                if j<3: return 'A',(.62,.45,.3)[j]
                if j==3: return 'V',.6
                if j==4 and int(np.floor(Z))%2==0 and -2<Z<5: return 'G',.4                    # franja
        if k=='pescoco':
            if F<4 and j==7: return 'T',.6                                                       # coleira
            if F==0 and j in(8,9) and i in(2,3): return 'G',.85 if j==8 else .35                 # sininho
            if cabresto and F in(1,2,3) and j==3: return 'T',.5
            if cabresto and F==0 and j==3 and i in(0,1,4,5): return 'T',.5
        if k=='focinho' and cabresto and F in(1,2,4,5) and Z>-10 and Z<-9: return 'T',.7
    for q in LHAMINHA:
        for F,((u,v),(w,h_),o,di,dj,n) in enumerate(faces(q)):
            for j in range(h_):
                for i in range(w):
                    y,x=v+j,u+i
                    if (y,x) in vis: continue
                    vis.add((y,x)); k=quem(q['n'],o+di*(i+.5)+dj*(j+.5),F,i,j)
                    if not k: continue
                    fm=f[k[0]]; z=np.argsort(abs(LA[k[0]]-q_(*k)-R.normal(0,.03 if k[0]=='A' else .008)))[:5]; viz=[t[y,x-1,:3] if x else None,t[y-1,x,:3] if y else None]
                    z=[s for s in z if not any(m is not None and (fm[s]==m).all() for m in viz)] or list(z); t[y,x]=[*fm[R.choice(z[:3])],255]
    return t
def vestida(b,r): return junta(b,r)
if __name__=='__main__':
    for n,m in((26,f26),(27,f27)): salvar(marcap(m),f'{OUT}marca-blackdots-{n}.png')
    for n,m in((28,True),(29,False)): salvar(roupa(m),f'{OUT}mercador-{n}.png')
    b=OUT+'potro-white-1.png'; lb=OUT+'lhama-creamy-17.png'
    prancham([(junta(H+'horse_white.png',H+'horse_markings_blackdots.png'),CAVALO,POTRO,12,'pintas pretas, adulto atual',[(26,junta(b,OUT+'marca-blackdots-26.png'),'igual ao adulto'),(27,junta(b,OUT+'marca-blackdots-27.png'),'pintas soltas')]),
              (junta(LL+'creamy.png',LL+'decor/trader_llama.png'),LHAMA,LHAMINHA,11.5,'lhama do mercador, atual',[(28,junta(lb,OUT+'mercador-28.png'),'igual à mãe'),(29,junta(lb,OUT+'mercador-29.png'),'só manta e sininho, sem cabresto')])],'marcas-rodada8.png')
