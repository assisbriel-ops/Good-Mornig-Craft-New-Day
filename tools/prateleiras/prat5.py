# Prateleira da selva, rodada 5: 10 cipo, 11 varas amarradas, 12 tabua bruta (a 7, de esteira, foi recusada). Rodar na raiz do repo.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import prat4
from prat4 import *; from prat1 import _f,_img
def cipo(m,s=301):                                  # tabuas em pe na sombra e o cipo descendo da tabua de cima
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3);W=np.full((32,32),np.nan);r=np.random.default_rng(s)
    def fundo(y,x,sd):
        V[y:y+8,x:x+16]=.45+grao(8,16,sd,False)*1.3;F[y:y+8,x:x+16]=True
        for k in(5,10): V[y:y+8,x+k]-=.32
        V[y,x:x+16]-=.3;V[y+1,x:x+16]-=.12
    fundo(4,0,s+4);V[4:12,[0,15]]=.62+grao(8,2,s+5,False);F[4:12,[0,15]]=False
    for k,(y,x,a,b) in enumerate(LIG):
        fundo(y,x,s+9+k)
        if a: V[y:y+8,x]=.62;F[y:y+8,x]=False
        if b==15: V[y:y+8,x+15]=.58;F[y:y+8,x+15]=False
    def folha(y,x,v=.75):                           # folhinha 2x2, luz em cima
        for j in(0,1):
            for i in(0,1): W[y+j,x+i]=v-.22*j-.10*i+r.normal(0,.03)
    for x in range(16): W[1 if (x//3)%2 else 2,x]=.34+r.normal(0,.05)     # o cipo corre na tabua e da a volta
    for c0,_,_ in LADOS:
        for i in range(3): W[1+(i==1),c0+i]=.34+r.normal(0,.05)
        folha(2,c0,.66)
    def pende(y,x,X,n):
        for j in range(n): W[y+j,x+X]=.32+r.normal(0,.05)
    for x,y in((1,0),(6,2),(9,0),(13,1)): folha(y,x)
    pende(3,0,0,7);pende(3,0,5,3);pende(3,0,10,5);pende(3,0,15,4)
    folha(5,0,.8);folha(9,0,.62);folha(5,5,.70);folha(7,9,.78);folha(6,14,.70)
    for k,(y,x,a,b) in enumerate(LIG):
        for X,n in((5,2),(10,3)): pende(y,x,X,n)
        folha(y+2,x+5,.70);folha(y+2,x+9,.78)
        if a: pende(y,x,0,5);folha(y+3,x,.72)
        if b==15: pende(y,x,15,3);folha(y+2,x+14,.7)
    q=np.sort(np.vstack([rampa_de('vine.png'),rampa_de('jungle_leaves.png')]),0)   # cores do cipo e da folha da selva
    o=pinta(V,m,F);k=~np.isnan(W);o[k,:3]=cor(q,W[k]);return o
def varas(m,s=331):                                 # varas em pe ao fundo, tabuas amarradas com corda nas pontas
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3)
    def fundo(y,x,sd):
        V[y:y+8,x:x+16]=.50+grao(8,16,sd,False)*1.2
        for a,b in((0,2),(3,6),(7,9),(10,13),(14,16)):
            V[y:y+8,x+a]+=.18
            if b<16: V[y:y+8,x+b]=.0+np.random.default_rng(sd+b).normal(.05,.05,8);F[y:y+8,x+b]=True
        V[y,x:x+16]-=.34;V[y+1,x:x+16]-=.14
    fundo(4,0,s+4)
    for k,(y,x,a,b) in enumerate(LIG): fundo(y,x,s+9+k)
    o=pinta(V,m,F);k_=oklab(abrir(B_+'dried_kelp_top.png')[:16,:16,:3]).reshape(-1,3);k_=k_[k_[:,0]>.5];k_=k_[np.argsort(k_[:,0])];q=np.array([p.mean(0) for p in np.array_split(k_,6)]);r=np.random.default_rng(s)   # corda do nosso bloco de nori
    def corda(y,x,h=2):                              # volta de corda: fios inclinados, sombra embaixo
        for j in range(h):
            for i in(0,1): o[y+j,x+i,:3]=cor(q,(.75 if (i+j)%2 else .25)+r.normal(0,.05))
    for y in(0,12):
        for x in(1,13): corda(y,x,4)
    for c0,t,f in LADOS:
        for y in(1,13):
            for i in range(3):
                for j in(0,1): o[y+j,c0+i,:3]=cor(q,(.75 if (i+j)%2 else .25)+r.normal(0,.05))
    return o
def bruta(m,s=361):                                 # tabua cortada do tronco, com a casca ainda na beirada
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3);W=np.full((32,32),np.nan);r=np.random.default_rng(s)
    V[3,:16]+=.2;V[15,:16]+=.2
    def fundo(y,x,x0,x1,sd):
        vao(V,F,y,x+x0,x+x1,8,sd)
    V[4:12,:16]=.60+grao(8,16,s+4,False);fundo(4,0,1,15,s+5)
    for k,(y,x,a,b) in enumerate(LIG): V[y:y+8,x:x+16]=.60+grao(8,16,s+9+k,False);fundo(y,x,a,b,s+14+k)
    def casca(y,x,v): W[y,x]=v+r.normal(0,.07)
    cima=[1,1,2,2,2,1,1,1,2,3,3,2,2,2,1,1]            # quanto de casca em cada coluna, em ondas largas
    baixo=[2,2,1,1,1,2,2,3,2,2,1,1,1,1,2,2]
    for x in range(16):
        for j in range(min(cima[x],2)): casca(3-j,x,.62 if j else .34)
        if cima[x]>2: casca(4,x,.22);F[4,x]=False
        for j in range(baixo[x]): casca(15-j,x,(.22,.42,.66)[j])
    for c0,_,_ in LADOS:
        for i in range(3): casca(3,c0+i,.34);casca(15,c0+i,.22);casca(14,c0+i,.46)
        casca(2,c0+1,.6)
    o=pinta(V,m,F);k=~np.isnan(W);o[k,:3]=cor(rampa_de('jungle_log.png',.05,.9),W[k]);return o
if __name__=='__main__':
    M=[('10 · Cipó','o cipó desce da tábua e dá a volta','jungle',cipo),('11 · Varas','varas em pé, amarradas com corda','jungle',varas),('12 · Tábua bruta','cortada do tronco, com casca na beirada','jungle',bruta)]
    prancha(M,'prateleira-rodada5.png')
