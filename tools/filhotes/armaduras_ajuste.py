"""Ajustes (6): pescoco livre nas armaduras de cavalo, armadura de cavalo de netherita e manga curta nas de bebe.
Rodar na raiz do repositorio."""
import sys; sys.dont_write_bytecode=True; sys.path[:0]=['tools','/mnt/project-files/filhotes','/mnt/project-files/bebes/armaduras','/mnt/project-files/bebes/piglins-zumbis']
from gm_tools import *; from render3d import *
from render3d import render as render_c
OUT='/mnt/project-files/ajustes/armaduras/'; T='assets/minecraft/textures/'; H=T+'entity/horse/'; B='proximas/26.1/'+T+'entity/equipment/humanoid_baby/'
NOMES=('iron','gold','diamond')
arm=lambda n:abrir(H+f'armor/horse_armor_{n}.png')
def pescoco(t,gola=0):
    """tira a armadura do pescoco; gola = quantas fileiras ficam na base"""
    t=t.copy(); t[35:42,7:11]=0; t[42:54-gola,0:22]=0; return t
# ---- cores: so pixels da armadura de netherita da GM
_c=np.concatenate([(lambda a:a[opaco(a)][:,:3])(abrir(T+p)) for p in('models/armor/netherite_layer_1.png','models/armor/netherite_layer_2.png','item/netherite_helmet.png','item/netherite_chestplate.png')])
_c=np.unique(_c,axis=0); _l=oklab(_c); _C=np.hypot(_l[:,1],_l[:,2]); _m=np.degrees(np.arctan2(_l[:,2],_l[:,1]))%360
def fam(m): c,l=_c[m],_l[m][:,0]; o=np.argsort(l); return c[o],l[o]
LACA,LAM,ORO=fam((_C>.08)&(_m<45)),fam((_C<.01)&(_l[:,0]>.25)),fam((_m>50)&(_m<95)&(_C>.07))
class Tinta:
    def __init__(s,seed=4): s.r=np.random.default_rng(seed)
    def __call__(s,f,t,viz=()):
        c,l=f; a=l[0]+(l[-1]-l[0])*min(1,max(0,t+s.r.normal(0,.03))); o=np.argsort(abs(l-a))[:5]
        q=[k for k in o if not any((c[k]==v).all() for v in viz)] or list(o); return c[q[0]]
def laminas(a,j):                                          # laminas deitadas com cordao vermelho, como a saia do elmo do nautilo
    k=j%3
    if k==1 and (a+2*(j//3))%4==1: return LACA,.62           # um no de cordao aqui e ali, desencontrado
    return LAM,(.85,.60,.32)[k]
def placas(a,j):                                           # plaquinhas de laca, em escama
    k=(a+2*((j//2)%2))%4; return LACA,(.10 if k==0 else .74 if j%2==0 else .50)-.015*j
MON=('.oo.','o..o','o..o','.oo.')
def corpo(op,a,j,topo=False,x=0):
    """a = da frente (0) para tras (21); j = fileira de cima (0) para baixo (9)"""
    manta=6<=a<=16
    if topo:
        if a in(6,16): return ORO,.70
        if manta: return (LACA,.62-.03*abs(x-4.5)) if op==2 else (LAM,.62-.03*abs(x-4.5))
        return ((LAM,(.85,.60,.38)[a%3]) if op==2 else placas(x,a)) if x not in(4,5) else ((LACA,.55) if op==2 else (LAM,.55))
    if manta:                                               # manta com o brasao
        if j==9: return None if a%4==0 else (ORO,.35)
        if a in(6,16) or j==8: return ORO,.72-.03*j
        u,v=a-9,j-2
        if 0<=u<=4 and 0<=v<=4 and (abs(u-2)+abs(v-2) in(2,) or u==2 and v==2): return ORO,.95-.06*v
        return (LACA,.66-.045*j) if op==2 else (LAM,.62-.05*j)
    if j==0: return ORO,.80
    if j==9: return None if a%3==0 else ((LAM,.20) if op==2 else (LACA,.12))
    return laminas(a,j) if op==2 else placas(a,j)
def frente(op,i,j):
    if j==0: return ORO,.85
    if j==9: return None if i in(0,3,6,9) else ((LAM,.20) if op==2 else (LACA,.12))
    if (i,j) in{(4,2),(5,2),(3,3),(6,3),(3,4),(6,4),(4,5),(5,5)}: return ORO,.95-.08*(j-2)
    if i in(4,5) and j in(3,4): return LACA,.75
    return laminas(i+1,j) if op==2 else placas(i,j)
def cabeca(op,nf,i,j):
    M,S=(LACA,LAM) if op==2 else (LAM,LACA)
    if nf=='cima':                                          # testa: a fileira de baixo e a da frente. Chifres em V do elmo
        # 6 de largo x 7
        d=('mm..mm','mmoomm','mmoomm','omoomo','ommmmo','oommoo','moooom')[j][i]
        return None if d=='.' else (ORO,.90) if d=='o' else (M,.70-.03*j)
    if nf in('dir','esq'):
        if nf=='dir': i=6-i                                 # i = 0 na frente
        if j==0: return ORO,.65
        if j==1 and i in(4,5,6): return M,.45
        if j==2 and i in(5,6): return M,.30
    return None
def focinho(op,nf,i,j):
    M=LACA if op==2 else LAM
    if nf=='cima': return (ORO,.80) if i in(1,2) and j in(3,) else (ORO,.55) if j==4 else (M,.62-.05*j) if i in(1,2) else (M,.45)
    if nf in('dir','esq') and j==0: return LAM if op==2 else LACA,.45
    return None
def netherita(op):
    P=Tinta(); t=np.zeros((64,64,4))
    def poe(x,y,q):
        if q: t[y,x]=[*P(*q,viz=[t[y,x-1,:3],t[y-1,x,:3]]),255]
    for j in range(10):
        for i in range(22): poe(i,54+j,corpo(op,21-i,j)); poe(32+i,54+j,corpo(op,i,j))
        for i in range(10): poe(22+i,54+j,frente(op,i,j)); poe(54+i,54+j,frente(op,i,j) if j in(0,9) else laminas(i+1,j) if op==2 else placas(i,j))
    for j in range(22):
        for i in range(10): poe(22+i,32+j,corpo(op,21-j,0,True,i))
    N=('frente','dir','esq','tras','cima','baixo')
    for c,fn in((CAVALO[2],cabeca),(CAVALO[4],focinho)):
        for nf,((u,v),(w,h),*_) in zip(N,faces(c)):
            for j in range(h):
                for i in range(w): poe(u+i,v+j,fn(op,nf,i,j))
    for (v,u),_ in np.ndenumerate(np.zeros((4,6))):          # orelhas douradas: os chifres do elmo
        if v==0 and not 1<=u<=4: continue
        poe(19+u,16+v,(ORO,.95-.12*v-(.25 if u in(0,3,4,5) else 0)))
    return t
def manga(n):
    """manga curta: 2 fileiras, o ombro e a barra que a manga ja tinha"""
    t=abrir(B+n+'.png').copy()
    for v in(17,25):
        f=[y for y in range(v+3,v+8) if (t[y,30:40,3]>0).any()]
        if not f: continue
        t[v+4,30:40]=t[f[-1],30:40]; t[v+5:v+8,30:40]=0; t[v:v+3,34:36]=0   # sem a tampa de baixo, que ficaria solta no punho
    return t
def icone(n):
    """icone com o pescoco de madeira do cavalete"""
    if n!='netherite':
        t=abrir(T+f'item/{n}_horse_armor.png').copy()
    else: t=abrir(T+'item/iron_horse_armor.png').copy()
    mad=[t[y,x].copy() for y,x in((4,13),(4,12),(5,14),(12,5))]
    for y,xs in((4,(9,10,11)),(5,(9,10,11)),(6,(8,9,10,11))):
        for k,x in enumerate(xs): t[y,x]=mad[min(3,(y-4)+(k==0)+(k==len(xs)-1 and y>4))]
    if n=='netherite':
        P=Tinta(); p=lambda x,y,q:t.__setitem__((y,x),[*P(*q,viz=[t[y,x-1,:3],t[y-1,x,:3]]),255])
        for x,y in((10,0),(12,0)): p(x,y,(ORO,.95))
        for x,y,q in((10,1,(LACA,.75)),(11,1,(LACA,.85)),(12,1,(ORO,.9)),(10,2,(LACA,.55)),(11,2,(ORO,.7)),(12,2,(ORO,.9)),(13,2,(LACA,.6)),(9,3,(LAM,.45)),(10,3,(LACA,.4)),(11,3,(LACA,.5)),(13,3,(LACA,.45)),(9,2,(LAM,.6))): p(x,y,q)
        for y in range(7,12):
            for x in range(12):
                if t[y,x,3]==0: continue
                m=3<=x<=9; j=y-7
                if m: q=(ORO,.75-.1*(j>3)) if j in(0,4) or (x,y) in((6,8),(5,9),(7,9),(6,10)) else (LACA,.62-.12*j)
                else: q=(ORO,.7) if j==0 else (LACA,.5) if j in(2,) and x in(1,10) else (LAM,(.8,.75,.5,.75,.35)[j])
                p(x,y,q)
    return t
def icone_netherita():
    """6: no jeito dos icones atuais, com o pescoco coberto (decisao do Gabriel: os icones ficam como estao)"""
    t=icone('netherite'); P=Tinta(); f=abrir(T+'item/iron_horse_armor.png')
    for y,xs in((4,(9,10,11)),(5,(9,10,11)),(6,(8,9,10,11))):
        for k,x in enumerate(xs):
            q=(LACA,.6) if (x,y) in((10,5),) else (LAM,(.80,.62,.40)[y-4]-.08*(k==0))
            t[y,x]=[*P(*q,viz=[t[y,x-1,:3],t[y-1,x,:3]]),255]
    return t
