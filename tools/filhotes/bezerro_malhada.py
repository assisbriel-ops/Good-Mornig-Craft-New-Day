import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']; sys.dont_write_bytecode=True
from gm_tools import *; from render3d import *
OUT='/mnt/project-files/filhotes/bezerro/'
v=abrir('proximas/1.21.5/a-adaptar/entity/cow/cold_cow.png'); f=v[11:14,7:13].copy()
LL,CC,HH=lch(v); op=opaco(v); cm=(LL>.80)&op; mb=np.zeros(op.shape,bool); mb[4:32,18:62]=True
corpo=rampa(v,9,mascara=mb&(LL<.52)&(CC>.03)); chifre=rampa(v[0:4,22:26],5); creme=rampa(v,5,mascara=mb&cm); print(hexs(corpo),lch(corpo)[0].round(2),hexs(chifre),hexs(creme),hexs(f[0]),hexs(f[1]))
# --- mae no molde novo ---
a=np.zeros((64,64,4)); a[:32]=v; a[0:4,22:26]=0
a[33,10:16]=f[0]; a[33,16:22]=f[2]; a[34:37,10:16]=f; a[34:37,9]=f[:,0]; a[34:37,16]=f[:,5]; a[34:37,17:23]=f
a[11:14,7:13]=v[11:14,[6,6,6,13,13,13]]
R=np.random.default_rng(3)
for v0 in(32,40):                                      # chifre 2x6x2, base mais escura e ponta clara
    for (u,vv),(fw,fh),*_,n in faces(dict(o=(0,0,0),s=(2,6,2),uv=(0,v0))):
        for j in range(fh):
            for i in range(fw):
                q=4 if n[1]>.5 else 0 if n[1]<-.5 else 4-j*.7
                a[vv+j,u+i]=[*chifre[int(np.clip(round(q+R.uniform(-.4,.4)),0,4))],255]
salvar(a,OUT+'vaca-23.png')
# --- mae peluda: camada de pelo com franja irregular na barriga ---
b=a.copy(); pel=v[4:32,18:62].copy(); pel[10:,10:22]=0  # sem a barriga
lb=oklab(pel); r1=np.random.default_rng(11)
fio=np.zeros((28,44)); fio[10:]=np.repeat(r1.choice([-.035,-.012,.018,.042],(18,1)),44,1); fio[:10]=np.tile(r1.choice([-.035,-.012,.018,.042],44),(10,1))
fio+=r1.normal(0,.006,fio.shape); pc=np.where(pel[...,3:]>0,rgb(lb+np.stack([fio,0*fio,0*fio],-1)),0)
pel[...,:3]=pc
c1=[0,1,3,1,0,2,1,0,2,3,1,0,1,2,0,1,3,1]; c2=[1,0,2,1,3,1,0,2,0,1,2,0,3,1,0,2,1,0]
for j in range(18): pel[10+j,10-c1[j]:10]=0; pel[10+j,22:22+c2[j]]=0
for i in range(24):
    k=[1,0,2,1,0,3,1,2,0,1,2,0][i%12]
    if k: pel[10-k:10,10+i]=0
b[32:60,20:64]=np.where(pel[...,3:]>127,pel,0); salvar(b,OUT+'vaca-24.png')
def tom(L): # cor do pelo da mae na claridade pedida
    l=oklab(corpo); l=l[np.argsort(l[:,0])]; L=np.clip(L,l[0,0],l[-1,0]); return rgb(np.array([L,np.interp(L,l[:,0],l[:,1]),np.interp(L,l[:,0],l[:,2])]))
cr=lambda L:rgb(np.array([L,*oklab(creme[2])[1:]]))      # creme do focinho da mae
def pinta(claro,meia,seed=4):
    t=np.zeros((64,64,4)); R=np.random.default_rng(seed)
    for c in BEZERRO:
        for (u,w0),(w,h),o,di,dj,n in faces(c):
            for j in range(h):
                for i in range(w):
                    p=o+di*(i+.5)+dj*(j+.5)-n*.01; k=c['n']; g=R.normal(0,.009); e=claro(k,p,n)
                    if k in('corpo','cabeca'):
                        y0=6 if k=='corpo' else 9; q=(p[1]-y0)/6
                        L=.445 if n[1]>.5 else .33 if n[1]<-.5 else .355+.075*q
                        col=cr(.925 if n[1]>.5 else .84 if n[1]<-.5 else .86+.045*q)+g*.8 if e else tom(L+g)
                        if k=='corpo' and n[2]>.5 and i==4 and j<5: col=v[4+min(j*2,8),45,:3]
                    elif k=='perna':
                        if abs(n[1])>.5: col=v[17,9,:3] if n[1]<0 else tom(.4)
                        else: col=v[(20,22,24,27,28,31)[j] if meia else (20,22,23,24,25,31)[j],(i*5+int(p[0]*3+p[2]))%16,:3]
                    elif k=='orelha': col=chifre[3-2*j] if abs(n[1])<.5 else chifre[4 if n[1]>0 else 0]
                    else:
                        col=f[min(j,2) if abs(n[1])<.5 else 0 if n[1]>0 else 2,2,:3]; col=rgb(oklab(col)+[g*.7+(.015 if n[1]>.5 else 0),0,0])
                        if n[2]<-.5 and j==1 and i in(0,3): col=f[1,1,:3]
                    t[w0+j,u+i]=[*col,255]
    for x0 in(1,12):                                      # orelhas em U, como as da mae
        for dx,dy in((0,1),(0,2),(2,1),(2,2),(1,3)): px=t[23+dy,x0+dx]; px[:3]=rgb(oklab(px)+[-.075 if oklab(px)[0]<.6 else -.16,0,0])
    olho=v[8:11,7:13,:3].reshape(-1,3); olho=olho[oklab(olho)[:,0].argmin()]
    for x in(5,10): t[25,x]=[*olho,255]
    return t
M=dict(dir="""
..###.......
.####.......
..##........
.......##...
......####..
.......###..""",esq="""
............
..##........
.#####......
..####...##.
...##..####.
.......##...""",topo="""
........
...##...
#.####..
##.###..
#...#...
........
........
....##..
...####.
...###..
....#...
........""")
M={k:t.split() for k,t in M.items()}
def malha(p,n):
    x,y,z=int(np.floor(p[0]+4)),int(np.floor(12-p[1])),int(np.floor(6-p[2]))
    return M['topo'][z][x]=='#' if n[1]>.5 else M['dir'][y][z]=='#' if n[0]<-.5 else M['esq'][y][11-z]=='#' if n[0]>.5 else False
def malhado(k,p,n):
    if k=='corpo': return malha(p,n)
    return k=='cabeca' and p[2]<-6.2 and ((n[2]<-.5 and abs(p[0])<1) or (n[1]>.5 and -1<p[0]<(2 if p[2]>-8.5 else 1)) )
def caretinha(k,p,n):
    if k=='corpo': return n[2]<-.5 and abs(p[0])<2 and p[1]<10+(p[0]<0)
    if k!='cabeca': return False
    return n[2]<-.5 or (p[2]<-9 and not(n[1]>.5 and abs(p[0])>2)) or (p[2]<-8 and p[1]<11)
def franja(k,p,n):
    if k=='corpo': return malha(p,n) and p[2]>0
    if k!='cabeca': return False
    if n[2]<-.5: return p[1]>15-{-3:0,-2:1,-1:2,0:1,1:3,2:1}[int(np.floor(p[0]))]
    return n[1]>.5 and abs(p[0])<2 and p[2]<-7+(p[0]>0)
ops={25:pinta(malhado,1),26:pinta(caretinha,1),27:pinta(franja,1)}
nome={25:'malhadinho',26:'cara branca',27:'franjinha'}
for n,t in ops.items(): salvar(t,f'{OUT}bezerro-{n}.png')
F=lambda t:ImageFont.truetype(FONTE,t); W,Hh=1350,1080
o=Image.new('RGB',(W,Hh),(136,158,104)); d=ImageDraw.Draw(o); d.rectangle((0,610,W,Hh),fill=(122,143,92))
def cola(im,cx,base): o.paste(im,(int(cx-im.width/2),int(base-im.height)),im)
for k,n in enumerate(ops):
    im=Image.open(f'{OUT}bezerro-{n}.png'); cx=225+k*450
    d.text((cx-195,16),str(n),font=F(44),fill='white'); d.text((cx-125,32),nome[n],font=F(24),fill='white')
    cola(render(im,BEZERRO,38,20,16),cx,400)
    for dx,y in zip((-150,0,150),(0,-90,215)): cola(render(im,BEZERRO,y,14,7.5),cx+dx,580)
e=9.5
for m,(cx,tx) in {23:(200,'mãe, pelo liso'),24:(560,'mãe, peluda')}.items():
    d.text((cx-170,624),str(m),font=F(44),fill='white'); d.text((cx-100,640),tx,font=F(24),fill='white'); cola(render(Image.open(f'{OUT}vaca-{m}.png'),VACA_FRIO,38,20,e),cx,1040)
for n,x in zip(ops,(830,1030,1230)): cola(render(Image.open(f'{OUT}bezerro-{n}.png'),BEZERRO,38,20,e),x,1010); d.text((x-14,1025),str(n),font=F(24),fill='white')
o.save(OUT+'malhada-rodada1.png')
