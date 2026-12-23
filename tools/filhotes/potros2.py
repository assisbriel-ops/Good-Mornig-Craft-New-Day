from potros1 import *
import glob
BICHOS=['horse/horse_*.png','llama/*.png','camel/*.png','cow/*.png','rabbit/*.png','wolf/*.png','cat/*.png','horse/donkey.png']
def pool():
    P=[]
    for g in BICHOS:
        for a in glob.glob('assets/minecraft/textures/entity/'+g): v=abrir(a); P.append(v[opaco(v)][:,:3])
    return np.unique(np.vstack(P),axis=0)
def peso(k,p,f,i,j):                                    # quanto de creme claro: sobe aos poucos, sem degrau
    X,Y,Z=p
    if k=='corpo': return .95 if f==5 else 0 if f==4 else (0,0,.10,.28,.50,.72,.92)[j]
    if k=='perna' and f<4: return {1:.62,2:.40,3:.20,4:.07}.get(j,0)
    if k=='cabeca' and f!=3:
        if f==0: return .95
        return float(np.interp(Z,(-12.5,-11.5,-10.5,-9.5,-8.5),(.92,.66,.38,.14,0)))
    return 0
def degrade(t,leite,seed=5,cor='creamy',peso=peso):
    R=np.random.default_rng(seed); P=pool(); LP=oklab(P); m=oklab(leite).mean(0); o=t.copy(); fixo=[tuple(adulto(cor)[0][k][0]) for k in 'En']; feito=set()
    for q in POTRO:
        for F,((u,v),(w,h),a,di,dj,n) in enumerate(faces(q)):
            for j in range(h):
                for i in range(w):
                    y,x=v+j,u+i; s=peso(q['n'],a+di*(i+.5)+dj*(j+.5),F,i,j)
                    if not s or (y,x) in feito or tuple(t[y,x,:3]) in fixo: continue
                    feito.add((y,x)); c=oklab(t[y:y+1,x,:3])[0]; alvo=c+(m-c)*s; alvo[0]+=R.normal(0,.007)
                    z=np.argsort(((LP-alvo)**2).sum(1))[:4]; z=[r for r in z if not any((P[r]==o[b,e,:3]).all() for b,e in((y,x-1),(y-1,x)))] or z
                    o[y,x,:3]=P[z[0]]
    return o
if __name__=='__main__':
    lt=px('llama/creamy.png',(.74,.92),(.02,.09))
    t=degrade(pinta('creamy',base(),suave=.1),lt)
    salvar(t,OUT+'potro-creamy-5.png')
    prancha([(H+'horse_creamy.png','creme, adulto atual',[(4,OUT+'potro-creamy-4.png','antes'),(5,OUT+'potro-creamy-5.png','borda suave')])],'potros-rodada2.png')
