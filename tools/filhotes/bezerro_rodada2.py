import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']; sys.dont_write_bytecode=True
from gm_tools import *; from render3d import *
OUT='/mnt/project-files/filhotes/bezerro/'
v=abrir(caminho('entity/cow/cow')); cz=lambda L:rgb(np.array([L,0,0]))
# --- 14: vaca holandesa no molde novo (focinho vira caixa propria) ---
a=np.zeros((64,64,4)); a[:32]=v; f=v[11:14,7:13].copy()
a[34:37,2:8]=f; a[33,2:8]=f[0]; a[33,8:14]=f[2]; a[34:37,1]=f[:,0]; a[34:37,8]=f[:,5]
a[33,2:8,:3]=rgb(oklab(f[0])+[.02,0,0]); a[34:37,9:15]=f; a[35,[10,13]]=f[0,0]
a[11:14,7:13]=v[11:14,[6,6,6,13,13,13]]
# --- bezerro: pintado por posicao 3D, para as manchas continuarem de uma face para a outra ---
rosa=[f[0,2,:3],f[1,2,:3],f[2,2,:3]]; narina=f[1,1,:3]; casco=v[30:32,0:16,:3].reshape(-1,3); rabo=v[4:14,45,:3]
def elip(p,c,r): return sum(((p[i]-c[i])/r[i])**2 for i in range(3))
def pinta(preto,seed=4):
    t=np.zeros((64,64,4)); R=np.random.default_rng(seed)
    for c in BEZERRO:
        for (u,w0),(w,h),o,di,dj,n in faces(c):
            for j in range(h):
                for i in range(w):
                    p=o+di*(i+.5)+dj*(j+.5)-n*.01; k=c['n']; g=R.normal(0,.010)
                    e=preto(k,p,n)
                    if k in('corpo','cabeca'):
                        y0,H=(6,6) if k=='corpo' else (9,6); q=(p[1]-y0)/H
                        L=.875 if n[1]>.5 else .74 if n[1]<-.5 else .77+.085*q
                        if k=='corpo' and n[2]<-.5: L-=.04
                        col=cz((.325+.03*q if e else L)+g*(.8 if e else 1))
                        if k=='corpo' and n[2]>.5 and i==4 and j<5: col=np.array([200,154,110.])*0+rabo[min(j*2,9)]
                    elif k=='perna':
                        if abs(n[1])>.5: col=casco[(i*3+j*5)%len(casco)] if not(i==1 and j==1) or n[1]>0 else cz(.70)
                        else: col=cz([.80,.845,.85,.77,.67][j]+g) if j<5 else casco[(i*5+int(p[2]*3))%len(casco)]
                    elif k=='orelha':
                        col=cz((.34 if e else .80)-.03*j+g)
                        if n[2]<-.5 and j==1: col=rosa[2]
                    else:
                        col=rgb(oklab(rosa[min(j,2)] if abs(n[1])<.5 else rosa[0] if n[1]>0 else rosa[2])+[g*.8,0,0])
                        if n[2]<-.5 and j==1 and i in(0,3): col=narina
                    t[w0+j,u+i]=[*col,255]
    for x in(5,10): t[25,x]=[13,13,13,255]                # olhos (preto do olho da vaca)
    return t
def malhado(k,p,n):
    if k=='corpo': return min(elip(p,(4,11,-2.4),(3.1,3.1,2.4)),elip(p,(-4,9.6,2.3),(2.7,2.9,2.7)),elip(p,(.6,12,4.6),(2.7,2.2,1.9)),elip(p,(-2.6,12.4,-3.6),(2,1.7,1.7)),elip(p,(4,7,3.6),(1.5,1.5,1.7)))<1
    if k=='cabeca': return elip(p,(-2.4,15,-7.6),(2.7,3.2,2.9))<1 or elip(p,(3,12.6,-6),(1,2.2,1.8))<1
    return k=='orelha' and p[0]<0
def manto(k,p,n):
    if k=='corpo': return p[1]>8.2+.9*np.sin(p[2]*1.1+(p[0]>0)*1.6) and -3.4<p[2]<9 and not(p[2]>5.9 and p[1]<9)
    if k=='cabeca': return p[2]>-20 and abs(p[0])>(1 if p[1]>11.9 else 9) or (p[2]>-8 and p[1]>11 and abs(p[0])>1)
    return k=='orelha'
def pirata(k,p,n):
    if k=='corpo': return min(elip(p,(-1.5,12,2.8),(3.6,3.6,2.9)),elip(p,(4,8.4,-2.6),(1.6,1.7,1.7)))<1
    if k=='cabeca': return elip(p,(3,13,-9),(2.7,2.4,2.9))<1
    return k=='orelha'

# manchas do corpo desenhadas a mao, face por face, com as emendas batendo
M=dict(dir="""
.........##.
...##.....#.
..#####.....
.######.....
.#####......
...##.......""",esq="""
..####......
.######.....
.#######....
..#####.....
...###..##..
....#..####.""",topo="""
........
..##....
.#####..
.######.
..####..
...##...
......##
.....###
.....###
##....##
###.....
........""")
M={k:t.split() for k,t in M.items()}
def corpo18(k,p,n):
    if k!='corpo': return pirata(k,p,n) if k=='cabeca' else False
    x,y,z=int(np.floor(p[0]+4)),int(np.floor(12-p[1])),int(np.floor(6-p[2]))
    if n[1]>.5: return M['topo'][z][x]=='#'
    if n[0]<-.5: return M['dir'][y][z]=='#'
    if n[0]>.5: return M['esq'][y][11-z]=='#'
    return False
t=pinta(corpo18)
ch=v[1:4,22:26,:3]                                            # chifre da mae
for u in(4,8):                                                # caixas 1x2x1: topo, baixo, 4 lados
    t[29,u+1:u+3,:3]=[v[0,23,:3],v[3,24,:3]]
    for i in range(4): t[30,u+i,:3]=ch[0,i]; t[31,u+i,:3]=ch[2,i]
# orelha desenhada na lateral da cabeca, em U, como na mae
for x0 in(1,12):
    for dx,dy in((0,1),(0,2),(2,1),(2,2),(1,3)):
        px=t[23+dy,x0+dx]; L0=oklab(px)[0]; px[:3]=cz(L0-.17 if L0>.5 else L0-.07)
salvar(t,OUT+'bezerro-18.png')
F=lambda q:ImageFont.truetype(FONTE,q); W,Hh=1350,860
o=Image.new('RGB',(W,Hh),(136,158,104)); d=ImageDraw.Draw(o)
def cola(im,cx,base): o.paste(im,(int(cx-im.width/2),int(base-im.height)),im)
b=Image.open(OUT+'bezerro-18.png')
d.text((30,16),'18',font=F(44),fill='white'); d.text((100,32),'corpo da 15 com a cara da 17',font=F(24),fill='white')
cola(render(b,BEZERRO,38,20,20),250,490); cola(render(b,BEZERRO,-38,20,20),670,490)
cola(render(b,BEZERRO,215,28,20),1100,490)
d.rectangle((0,540,W,Hh),fill=(122,143,92))
for i,(tx,y,pt) in enumerate((('frente',0,8),('um lado',90,8),('outro lado',-90,8),('por cima',38,65))):
    cola(render(b,BEZERRO,y,pt,9.5),110+i*205,790); d.text((70+i*205,810),tx,font=F(20),fill='white')
cola(render(Image.open(OUT+'vaca-14.png'),VACA,38,20,9),970,830); cola(render(b,BEZERRO,38,20,9),1210,815)
d.text((900,550),'com a mãe',font=F(20),fill='white')
o.save(OUT+'bezerro-rodada2.png')
