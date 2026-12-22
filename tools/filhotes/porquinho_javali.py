import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']; sys.dont_write_bytecode=True
from gm_tools import *; from render3d import *
OUT='/mnt/project-files/filhotes/porquinho/'; MAE='proximas/1.21.5/assets/minecraft/textures/entity/pig/warm_pig.png'
v=abrir(MAE)[:32]; pele=rampa(v[8:32,28:64],9); testa=v[8:10,8:16,:3].reshape(-1,3)      # claro da testa dela
casco=v[25,0:16,:3]; presa=v[14,8,:3]; foc=v[12,10:14,:3]; nar=v[13,9,:3]; sobr=v[10,8:16,:3]; olho=v[11,8,:3]
claro=rampa(abrir('proximas/1.21.5/assets/minecraft/textures/entity/cow/warm_cow.png')[4:32,18:62],9)[5:]   # caramelo claro da vaca caramelo GM
def tom(L):
    l=oklab(pele); l=l[np.argsort(l[:,0])]; L=np.clip(L,l[0,0],l[-1,0]+.02); return rgb(np.array([L,np.interp(L,l[:,0],l[:,1]),np.interp(L,l[:,0],l[:,2])]))
def pinta(marca,presinha=False,mascara=True,seed=2):
    t=np.zeros((32,32,4)); R=np.random.default_rng(seed)
    for c in PORQUINHO:
        for (u,w0),(w,h),o,di,dj,n in faces(c):
            for j in range(h):
                for i in range(w):
                    p=o+di*(i+.5)+dj*(j+.5)-n*.01; k=c['n']; g=R.normal(0,.013)
                    if k=='focinho':
                        col=rgb(oklab(foc[i%4])+[g*.5+(.04 if n[1]>.5 else -.04*j),0,0])
                        if n[2]<-.5 and j==0 and i!=1: col=nar
                    elif k=='perna': col=casco[(i*3+j*5+int(p[2]))%16] if j==1 and abs(n[1])<.5 or n[1]<-.5 else tom(.40+g)
                    else:
                        y0=2 if k=='corpo' else 4; q=(p[1]-y0)/6
                        L=.505 if n[1]>.5 else .33 if n[1]<-.5 else .375+.10*q
                        m=marca(k,p,n)
                        col=rgb(.45*(oklab(claro[int(R.integers(0,4))])+[(.0 if n[1]>.5 else -.10+.07*q),0,0])+.55*oklab(tom(L+g))) if m=='c' else tom(L-.13+g*.5) if m=='e' else tom(L+g)
                    t[w0+j,u+i]=[*col,255]
    if mascara:                                                      # testa clara e sobrancelha escura, como a mae
        for x in range(7): t[21,6+x,:3]=testa[8+x]; t[22,6+x,:3]=sobr[x]
    for x0 in(1,15):
        for dx,dy in((0,1),(0,2),(2,1),(2,2),(1,3)): t[21+dy,x0+dx,:3]=rgb(oklab(t[21+dy,x0+dx,:3])+[-.11 if marca is not listras else -.13,0,0])
    for x in(7,11): t[23,x]=[*olho,255]
    if presinha:
        for x in(7,11): t[25,x,:3]=presa; t[24,x,:3]=presa if x==0 else t[24,x,:3]
    for dx,dy in((3,1),(4,1),(4,2),(3,3),(2,2)): t[9+dy,25+dx,:3]=tom(.28)
    return t
TOPO="....... .c...c. .c.e.c. .c.e.c. .c.e.c. .c.e.c. .c.e.c. .c...c. .c...c.".split()
DIR="......... ......... .ccccccc. ......... ..ccccc.. .........".split()
ESQ="......... ......... .ccccccc. ......... ..ccccc.. .........".split()
ATRAS="....... ....... ....... ....... ....... .......".split()
def listras(k,p,n):
    if k=='corpo':
        x,y,z=int(np.floor(p[0]+3.5)),int(np.floor(8-p[1])),int(np.floor(5-p[2]))
        return (TOPO[z][x] if n[1]>.5 else DIR[y][z] if n[0]<-.5 else ESQ[y][8-z] if n[0]>.5 else ATRAS[y][6-x] if n[2]>.5 else '.')
    if n[1]>.5: return 'c' if int(np.floor(p[0]+3.51)) in(1,5) and p[2]<-2 else '.'
    return '.'
def risca(k,p,n):
    x=int(np.floor(p[0]+3.51)); z=p[2]
    if n[1]>.5: return 'e' if x==3 or (k=='corpo' and x in(2,4) and -3<z<2) or (k=='cabeca' and x in(2,4) and z>-3) else '.'
    return 'e' if k=='corpo' and n[2]>.5 and x==3 and p[1]>7 else '.'
liso=lambda k,p,n:'.'

# 34 = 31 com as listras 55% mais suaves
if __name__=='__main__': salvar(pinta(listras),OUT+'porquinho-34.png')
