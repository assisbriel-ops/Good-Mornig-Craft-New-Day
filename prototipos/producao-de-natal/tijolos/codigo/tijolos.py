# 8 tijolos novos. Rodar na raiz do repo: python3 <este arquivo> <pasta de saida>
import sys; sys.path.insert(0,'tools')
from gm_tools import *
from gm_tools import _f,_img
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
T=lambda n: abrir(caminho('block/'+n))
R=lambda n,k=9: rampa(T(n),k)
def cor(c,dL=0,kC=1):
    q=oklab(np.asarray(c,float)[None,None,:3])[0,0].copy(); q[0]+=dL; q[1:]*=kC; return q
def grao(seed,amp=.012):
    """tracos deitados de 2 a 3 px, emenda no ladrilho"""
    r=np.random.default_rng(seed); g=np.zeros((16,16))
    for y in range(16):
        x=r.integers(16)
        for _ in range(6):
            n=r.integers(2,4); v=r.normal()*amp
            for i in range(n): g[y,(x+i)%16]=v
            x+=n
    return g
def fim(lab,nome):
    a=np.zeros((16,16,4)); a[...,:3]=np.rint(rgb(lab)); a[...,3]=255
    salvar(a,f'{OUT}/{nome}.png'); return a
def pinta(ids,cores,junta,seed,luz=.035,sombra=.035,amp=.012,var=None):
    """ids: mapa de pecas (-1 = junta). Luz no alto e sombra embaixo de cada peca."""
    g=grao(seed,amp); lab=np.zeros((16,16,3))
    for y in range(16):
        for x in range(16):
            i=ids[y,x]
            if i<0: lab[y,x]=junta; lab[y,x,0]+=g[y,x]*.6; continue
            lab[y,x]=cores[i%len(cores)]; lab[y,x,0]+=g[y,x]
            if ids[y-1,x]!=i: lab[y,x,0]+=luz
            elif ids[(y+1)%16,x]!=i: lab[y,x,0]-=sombra
            if ids[y,x-1]!=i and ids[y-1,x]==i: lab[y,x,0]+=luz*.35
    return lab
def fiadas(linhas):
    """linhas: (altura da peca, [cortes x da junta]) ; 1 px de junta embaixo"""
    ids=-np.ones((16,16),int); y=0;n=0
    for h,cortes in linhas:
        cs=sorted(cortes)
        for k,c in enumerate(cs):
            f=cs[(k+1)%len(cs)]; f=f if f>c else f+16
            for yy in range(y,y+h):
                for x in range(c+1,f): ids[yy,x%16]=n
            n+=1
        y+=h+1
    return ids
def escama():
    b=np.median(T('cyan_terracotta')[...,:3].reshape(-1,3),0); lab=np.zeros((16,16,3)); g=grao(3,.008)
    tons=[0,-.045,.03,-.015,.02,-.03,.04,-.02]; meia=[4,4,4,4,4,4,3,2]
    def por(y,x,v):
        if 0<=y<16: lab[y,x%16]=cor(b,v)
    for f in range(5,-4,-1):  # de baixo para cima, cada fiada cobre a de baixo
        for k in(0,1):
            cx=k*8+(4 if f%2 else 0); t=tons[(f%4)*2+k]
            for x in range(-4,4):
                m=abs(x+.5); fundo=max(j for j in range(8) if m<meia[j])
                for j in range(fundo+1):
                    por(f*4+j,cx+x, t+.075 if j==fundo else t+(j-4)*.01+g[(f*4+j)%16,(cx+x)%16])
                por(f*4+fundo+1,cx+x,-.15)
    return lab
def biscoito():
    c=R('bricks')[4]; ids=-np.ones((16,16),int); pecas=[(0,0,15,6),(8,8,15,6)]
    for n,(x0,y0,w,h) in enumerate(pecas):
        for y in range(h):
            for x in range(w):
                if (x in(0,w-1)) and y in(0,h-1): continue
                ids[y0+y,(x0+x)%16]=n
    lab=pinta(ids,[cor(c,0),cor(c,-.03)],cor(R('snow')[6]),5,luz=.05,sombra=.05,amp=.01)
    neve=R('snow')
    for x,y,n in [(2,0,1),(3,0,2),(4,0,1),(10,0,1),(11,0,1),(0,8,1),(1,8,1),(11,8,1),(12,8,2),(13,8,1)]:
        for j in range(n): lab[y+j,x]=cor(neve[7]); 
        lab[y+n,x]=cor(c,-.09)
    for y in(6,14): lab[y]=cor(neve[3],-.02); lab[y+1]=cor(neve[8])
    for x,y,n in [(6,3,'red_wool'),(14,11,'lime_wool'),(9,4,'yellow_wool'),(3,11,'red_wool'),(8,11,'yellow_wool'),(3,3,'lime_wool')]:
        k=R(n)[6]; lab[y,x]=cor(k,.03); lab[y,(x+1)%16]=cor(k,-.04)
    return lab
def florido():
    c=R('calcite'); ids=fiadas([(4,[7,15]),(4,[3,11]),(5,[7,15])]); ids=np.roll(ids,0,0)
    # fiadas de 5, 5 e 6
    ids=fiadas([(4,[6,15]),(4,[2,11]),(5,[7,14])])
    t=[cor(c[k],d) for k,d in((4,0),(2,-.02),(6,0),(4,-.015),(3,-.035),(7,0))]
    lab=pinta(ids,t,cor(c[0],-.13),8,luz=.025,sombra=.045,amp=.008)
    m=R('moss_block')
    for x,y,k in [(1,9,3),(2,9,6),(3,9,4),(2,8,8),(2,10,1),(3,10,3),(4,9,1),(1,10,1),
                  (10,4,2),(11,4,5),(12,4,6),(13,4,3),(12,3,8),(11,5,3),(11,6,1),
                  (7,15,2),(8,15,4),(9,15,1),(7,14,6),(7,13,3),(8,14,8),(6,15,5),(8,0,1)]: lab[y,x]=cor(m[k])
    p=R('pink_petals')
    for x,y in [(13,2),(4,7)]:
        for dx,dy in((0,-1),(-1,0),(1,0),(0,1)): lab[y+dy,x+dx]=cor(p[8 if dy<0 or dx<0 else 6])
        lab[y,x]=cor(R('gold_block')[5])
    x,y=9,12
    for dx,dy in((0,-1),(-1,0),(1,0),(0,1)): lab[y+dy,x+dx]=cor(R('gold_block')[7 if dy<0 or dx<0 else 3])
    lab[y,x]=cor(R('orange_wool')[3])
    return lab
def sextavado():
    ids=-np.ones((16,16),int); larg=[5,7,9,9,9,7,5]  # face; o resto e junta de 1 px
    for n,(cx,y0) in enumerate([(4,0),(4,8),(12,4),(12,12)]):
        for j,w in enumerate(larg):
            for x in range(-(w//2),w//2+1): ids[(y0+j)%16,(cx+x)%16]=n
    b=R('bricks'); o=R('orange_terracotta')
    return pinta(ids,[cor(b[5]),cor(b[3],.01),cor(o[4]),cor(b[2],.03)],cor(b[0],-.03,.8),12,luz=.045,sombra=.035,amp=.012)
def azulejo():
    b=R('bricks'); ids=-np.ones((16,16),int)
    base=fiadas([(3,[7,15]),(3,[3,11]),(7,[7,15])])
    lab=pinta(base,[cor(b[3]),cor(b[2]),cor(b[1],.02),cor(b[4]),cor(T('calcite')[0,0]),cor(T('calcite')[0,0])],cor(b[7]),21,luz=.03,sombra=.03,amp=.01)
    z=R('blue_glazed_terracotta'); A=cor(z[2]);B=cor(z[1]);C=cor(z[3]);Y=cor(R('gold_block')[4]); W=cor(z[7])
    d1=["B..C..B",
        "..CAC..",
        ".C.A.C.",
        "CAAYAAC",
        ".C.A.C.",
        "..CAC..",
        "B..C..B"]
    d2=["CB...BC",
        "BAC.CAB",
        ".CA.AC.",
        "...Y...",
        ".CA.AC.",
        "BAC.CAB",
        "CB...BC"]
    for x0,d in((0,d1),(8,d2)):
        for y in range(7):
            for x in range(7):
                v={'A':A,'B':B,'C':C,'Y':Y,'.':W}[d[y][x]].copy(); v[0]+=(.012 if y==0 else -.02 if y==6 else 0); lab[8+y,x0+x]=v
    return lab
def vidro():
    p=R('blue_ice'); q=R('packed_ice'); s=R('snow'); lab=np.zeros((16,16,3)); lab[:]=cor(s[4]); g=grao(31,.006)
    for by in(0,1):
        for bx in(0,1):
            t=[0,-.025,-.03,.01][by*2+bx]
            for y in range(7):
                for x in range(7):
                    c=(cor(q[4])*.62+cor(p[6])*.38); c[0]+=t+g[by*8+y,bx*8+x]
                    if y==0 or x==0: c=cor(q[8],.02+t/2)
                    elif y==6 or x==6: c=cor(q[4])*.35+cor(p[4])*.65; c[0]+=t
                    elif y==1 or x==1: c=cor(q[4])*.4+cor(p[4])*.6; c[0]+=t+.02
                    elif x+y in((6,) if (bx+by)%2 else (6,7)) : c=cor(q[8],.02)
                    lab[by*8+y,bx*8+x]=c
                    if (x,y) in((0,0),): lab[by*8+y,bx*8+x]=cor(s[8])
    return lab
def caiado():
    ids=fiadas([(3,[7,15]),(3,[3,11]),(3,[6,15]),(3,[2,11])]); c=R('calcite'); b=R('bricks')
    lab=pinta(ids,[cor(c[k],d) for k,d in((5,.01),(3,0),(6,0),(4,-.01),(2,0),(6,.01),(5,0),(3,.005))],cor(c[0],-.075),44,luz=.02,sombra=.035,amp=.008)
    # tinta gasta: o tijolo aparece no canto das pecas
    M=["................","....xxx.........","...xxxx.........","................",
       "............xx..","............xxx.",".............x..","................",
       "................","................","................","................",
       "...xxxx.........","...xxxxx........","....xx..........","................"]
    r=[b[3],b[2],b[4],b[3]]; g=grao(9,.012)
    for y in range(16):
        for x in range(16):
            if M[y][x]=='x' and ids[y,x]>=0:
                topo=M[y-1][x]!='x'; lab[y,x]=cor(r[y//4],g[y,x]+(-.05 if topo else .01))
    return lab
def ouro():
    w=R('blue_wool'); ids=-np.ones((16,16),int)
    M=["aaaaa.bbbbbbbbb-","aaaaa.bbbbbbbbb-","aaaaaa.bbbbbbbb-","aaaaaa..bbbbbbb-",
       "aaaaaaaa.bbbbbb-","aaaaaaaa.bbbbbb-","aaaaaaa.bbbbbbb-","----------------",
       "ccccccc-ddddd.ee","ccccccc-ddddd.ee","ccccccc-dddd.eee","ccccccc-ddd.eeee",
           "ccccccc-ddd..eee","ccccccc-dd.ee.ee","ccccccc-dd.eeeee","----------------"]
    for y in range(16):
        for x in range(16): ids[y,x]='-.abcdef'.index(M[y][x])-2
    lab=pinta(ids,[cor(w[3]),cor(w[2]),cor(w[2],.02),cor(w[3],.015),cor(w[3]),cor(w[1],.05)],cor(w[0],-.02),52,luz=.05,sombra=.035,amp=.012)
    o=R('gold_block')
    for y in range(16):
        for x in range(16):
            if ids[y,x]==-1: lab[y,x]=cor(o[[4,5,7,5,3,2,4,6][(x+3*y)%8]])
    return lab
lista=[('escama','Escamas',escama),('biscoito','Biscoito com glacê',biscoito),('florido','Jardim no muro',florido),('sextavado','Lajota sextavada',sextavado),
       ('azulejo','Faixa de azulejo',azulejo),('vidro','Tijolo de vidro',vidro),('caiado','Parede caiada',caiado),('emenda_de_ouro','Emenda de ouro',ouro)]
A=[fim(f(),f'{i+1}_{n}') for i,(n,_,f) in enumerate(lista)]
# prancha: bloco grande + parede 4x4
E=8; P=5; cw=128+16*4*P+18+30; ch=16*4*P+70
im=Image.new('RGB',(cw*4+24,ch*2+20),(90,110,80)); d=ImageDraw.Draw(im)
for i,a in enumerate(A):
    x=24+i%4*cw; y=16+i//4*ch
    d.text((x,y),str(i+1),fill='white',font=_f(38)); d.text((x+38,y+14),lista[i][1],fill=(240,240,225),font=_f(22))
    im.paste(_img(a).convert('RGB').resize((128,128),0),(x,y+52)); im.paste(mosaico(a,4,P).convert('RGB'),(x+142,y+52-0))
im.save(f'{OUT}/prancha.png')
for i,a in enumerate(A): print(i+1,lista[i][0],medir(a))
