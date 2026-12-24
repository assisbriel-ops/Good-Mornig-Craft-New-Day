# Prateleiras, rodada 6: 13 mangue, 14 cerejeira, 15 bambu. Rodar na raiz do repo. "salvar" grava em proximas/1.21.9.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from prat5 import *; from prat1 import _f,_img
def faixa(arq,lo,hi,n=6,verde=None):                # tons de uma peca da GM entre duas claridades
    a=abrir(B_+arq)[:16,:16];l=oklab(a[...,:3])[a[...,3]>127];l=l[(l[:,0]>=lo)&(l[:,0]<=hi)];l=l[np.argsort(l[:,0])]
    return np.array([p.mean(0) for p in np.array_split(l,n)])
def arco(m,s=401):                                  # mangue: um arco so, largo, com o friso claro da porta
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3);W=np.full((32,32),np.nan);r=np.random.default_rng(s)
    def fundo(y,x,a,b,sd):                           # a, b = tem ponta de arco deste lado
        V[y:y+8,x:x+16]=.55+grao(8,16,sd,False)
        alt=np.zeros(16,int)
        for i in range(16):
            d=min(i if a else 99,15-i if b else 99);alt[i]={0:99,1:4,2:2,3:1,4:1}.get(d,0)
        for i in range(16):
            for j in range(8):
                if j>=alt[i]+1 and alt[i]<99: F[y+j,x+i]=True;V[y+j,x+i]=.45+r.normal(0,.09)-(.30 if j==alt[i]+1 else 0)
                elif alt[i]<99 and j==alt[i]: W[y+j,x+i]=.75+r.normal(0,.10)
            if alt[i]<99:                             # o friso fecha o degrau
                for viz in(i-1,i+1):
                    if 0<=viz<16 and alt[viz]<alt[i]:
                        for j in range(alt[viz],alt[i]): W[y+j,x+i]=.62+r.normal(0,.10)
        if a: W[y+4:y+8,x+1]=.55+r.normal(0,.10,4);F[y+4:y+8,x+1]=False
        if b: W[y+4:y+8,x+14]=.45+r.normal(0,.10,4);F[y+4:y+8,x+14]=False
    fundo(4,0,1,1,s+4)
    for k,(y,x,a,b) in enumerate(LIG): fundo(y,x,a==1,b==15,s+9+k)
    for y in(1,13):                                  # friso curto na lateral, irmao do arco
        for c0,_,_ in LADOS: W[y,c0:c0+3]=.55+r.normal(0,.10,3);V[y+1,c0:c0+3]-=.2
    q=faixa('mangrove_door_top.png',.74,1.);o=pinta(V,m,F);k=~np.isnan(W);o[k,:3]=cor(q,W[k]);return o
def papel(m,s=431):                                 # cerejeira: papel de arroz com a grade da porta
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3);W=np.full((32,32),np.nan);G=W.copy();r=np.random.default_rng(s)
    def fundo(y,x,a,b):
        for j in range(8):
            for i in range(16): W[y+j,x+i]=.62+r.normal(0,.13)-(.62 if j==0 else .25 if j==1 else 0)
        for i in((0,5,10,15) if b else (0,5,10)): G[y:y+8,x+i]=.55+r.normal(0,.14,8)
        G[y+4,x:x+16]=.45+r.normal(0,.14,16)
        G[y,x:x+16]=.12+r.normal(0,.08,16)
    fundo(4,0,1,1)
    for y,x,a,b in LIG: fundo(y,x,a,b==15)
    for c0,t,f in LADOS:                             # janelinha de papel na lateral
        for j in range(2,6): W[j,c0+1]=.6+r.normal(0,.12)
        G[1,c0+1]=.4;G[6,c0+1]=.5
    p=faixa('cherry_door_top.png',.72,1.);g=faixa('cherry_door_top.png',.2,.5)
    o=pinta(V,m,F);k=~np.isnan(W);o[k,:3]=cor(p,W[k]);k=~np.isnan(G);o[k,:3]=cor(g,G[k]);return o
def bambu(m,s=461):                                 # bambu: varas deitadas na frente, varas em pe ao fundo, amarradas de verde
    V,F=base_lat('liso')(s);W=np.full((32,32),np.nan);r=np.random.default_rng(s)
    def deitada(y,x0,x1,nos,sd):                     # vara de 2 px: luz em cima, sombra embaixo, no claro
        n=x1-x0;V[y,x0:x1]=.80+grao(1,n,sd)[0];V[y+1,x0:x1]=.40+grao(1,n,sd+1)[0]
        for k in nos: V[y,x0+k]=1.;V[y+1,x0+k]=.66;V[y:y+2,x0+(k+1)%n]=(.42,.16)
    for y,nos in((0,(5,)),(2,(10,)),(12,(9,)),(14,(5,))): deitada(y,0,16,nos,s+y)
    def fundo(y,x,sd):
        for a in(0,3,6,8,11,14):
            w=3 if a in(0,3,8,11) else 2
            V[y:y+8,x+a:x+a+w]=.27+grao(8,w,sd+a,False);V[y:y+8,x+a+w-1]=.06+r.normal(0,.05,8);V[y:y+8,x+a]+=.10
            no={0:5,3:2,6:6,8:3,11:5,14:2}[a];V[y+no,x+a:x+a+w-1]+=.42;V[y+no+1,x+a:x+a+w-1]-=.18
        V[y,x:x+16]=.03+r.normal(0,.03,16);V[y+1,x:x+16]-=.12
    fundo(4,0,s+4)
    for k,(y,x,a,b) in enumerate(LIG): fundo(y,x,s+30+20*k)
    for y,nos in((0,(4,)),(2,(9,)),(4,(6,)),(12,(3,)),(14,(8,))): deitada(y,19,29,nos,s+50+y)
    V[6,19:29]=.12;V[7:12,19:29]=.62+grao(5,10,s+77);V[9,19:29]=.28+r.normal(0,.06,10);V[11,19:29]+=.18
    for c0,t,f in LADOS:                             # lateral: uma vara grossa em pe, com dois nos
        V[:16,c0:c0+3]=.60+grao(16,3,s+90+c0,False);V[:16,t]-=.20;V[:16,f]+=.14
        for y in(4,13): V[y,c0:c0+3]=.97+r.normal(0,.03,3);V[y+1,c0:c0+3]-=.30
    for x in(1,14):                                  # amarra verde, do bambu vivo
        for y in(*range(0,4),*range(12,16)): W[y,x]=(.75,.35)[y%2]+r.normal(0,.06)
    for c0,_,_ in LADOS:
        for i in range(3): W[1,c0+i]=.75+r.normal(0,.08);W[2,c0+i]=.35+r.normal(0,.08)
    q=rampa_de('bamboo_door_top.png',.15,.95);o=pinta(V,m,F);k=~np.isnan(W);o[k,:3]=cor(q,W[k]);return o
if __name__=='__main__':
    prancha([('13 · Mangue','um arco só, com o friso claro da porta','mangrove',arco),('14 · Cerejeira','papel de arroz e grade, como a porta','cherry',papel),('15 · Bambu','varas de verdade, com amarra verde','bamboo',bambu)],'prateleira-rodada6.png')
