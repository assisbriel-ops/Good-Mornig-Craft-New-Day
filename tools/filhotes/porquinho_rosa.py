import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']; sys.dont_write_bytecode=True
from gm_tools import *; from render3d import *
OUT='/mnt/project-files/filhotes/porquinho/'; MAE='proximas/1.21.5/assets/minecraft/textures/entity/pig/temperate_pig.png'
v=abrir(MAE)[:32]; L,C,H=lch(v); op=opaco(v)
mb=np.zeros(op.shape,bool); mb[8:32,28:64]=True
pele=rampa(v,9,mascara=mb); lm=np.zeros(op.shape,bool); lm[20:26,0:16]=True; lama=rampa(v,5,mascara=lm&(L<.66))
rosto=v[8:16,8:16,:3].reshape(-1,3); olho=rosto[oklab(rosto)[:,0].argmin()]
or_=np.zeros(op.shape,bool); or_[9:14,1:6]=True; orelha=rampa(v,5,mascara=or_)[0]
rb=np.zeros(op.shape,bool); rb[8:16,46:56]=True; rabo=rampa(v,7,mascara=rb)[0]
fo=v[17:20,17:21,:3]; print(hexs(pele),lch(pele)[0].round(2),'lama',hexs(lama),'olho',hexs([olho]),'orelha',hexs([orelha]),'rabo',hexs([rabo]),'focinho',[hexs(x) for x in fo])
def tom(L):
    l=oklab(pele); l=l[np.argsort(l[:,0])]; L=np.clip(L,l[0,0],l[-1,0]+.01); return rgb(np.array([L,np.interp(L,l[:,0],l[:,1]),np.interp(L,l[:,0],l[:,2])]))
def pinta(marca,seed=2):
    t=np.zeros((32,32,4)); R=np.random.default_rng(seed)
    for c in PORQUINHO:
        for (u,w0),(w,h),o,di,dj,n in faces(c):
            for j in range(h):
                for i in range(w):
                    p=o+di*(i+.5)+dj*(j+.5)-n*.01; k=c['n']; g=R.normal(0,.006)
                    if k=='focinho':
                        q=fo[min(j*2,2),1] if abs(n[1])<.5 else fo[0,1]; col=rgb(oklab(q)+[g+(.02 if n[1]>.5 else 0),0,0])
                        if n[2]<-.5 and j==0 and i!=1: col=min(fo.reshape(-1,3),key=lambda x:oklab(x)[0])
                    else:
                        y0,Hh=(2,6) if k=='corpo' else (4,6) if k=='cabeca' else (0,2); q=(p[1]-y0)/Hh
                        Lt=.905 if n[1]>.5 else .74 if n[1]<-.5 else (.80+.095*q if k!='perna' else .85)
                        m=marca(k,p,n)
                        col=rgb(oklab(lama[2+int(R.integers(0,3))])+[g,0,0]) if m=='lama' else rgb(oklab(tom(.76+.03*q))+[g,.004,0]) if m=='mancha' else tom(Lt+g)
                        if k=='perna' and (j==1 and abs(n[1])<.5 or n[1]<-.5) : col=rgb(oklab(lama[2 if n[1]>-.5 else 1])+[g,0,0])
                    t[w0+j,u+i]=[*col,255]
    for x0 in(1,15):                                                   # orelhas em U: lateral direita (0..5) e esquerda (13..18)
        for dx,dy in((0,1),(0,2),(2,1),(2,2),(1,3)): t[21+dy,x0+dx,:3]=rgb(oklab(orelha)*[1,1,1]+[.03,0,0])
    for x in(7,11): t[23,x]=[*olho,255]
    for dx,dy in((3,1),(4,1),(4,2),(3,3),(2,2)): t[9+dy,25+dx,:3]=rabo   # rabinho enrolado
    return t
lisa=lambda k,p,n:None
def lama_(k,p,n):
    if k=='corpo':
        s=1.1+.9*np.sin(p[2]*1.3+(2 if p[0]>0 else 0))+(1.2 if p[0]*.3+p[2]>2 else 0)
        return 'lama' if p[1]-2<max(s,.6) and abs(n[1])<.5 or n[1]<-.5 or (n[0]>.5 and ((5<p[1]<6 and 0<p[2]<2) or (6<p[1]<7 and 1<p[2]<2))) else None
    if k=='cabeca': return 'lama' if (n[2]<-.5 and p[1]<5) or (n[0]<-.5 and 4<p[1]<6 and -5<p[2]<-3 and not(p[1]>5 and p[2]>-4)) else None
    return 'lama' if k=='perna' else None
TOPO="##..... ###.... ###.##. #...### ....##. ....... ....... ....... .......".split()
DIR="####..... ####..... .###..... ..#...... ......... .........".split()
ESQ="......... ..##..... .####.... .#####... ..###.... .........".split()
ATRAS="......# ......# ....... ....... ....... .......".split()
def mancha(k,p,n):
    e=lambda c,r: sum(((p[i]-c[i])/r[i])**2 for i in range(3))<1
    if k=='corpo':
        x,y,z=int(np.floor(p[0]+3.5)),int(np.floor(8-p[1])),int(np.floor(5-p[2]))
        g=TOPO[z][x] if n[1]>.5 else DIR[y][z] if n[0]<-.5 else ESQ[y][8-z] if n[0]>.5 else ATRAS[y][6-x] if n[2]>.5 else '.'
        return 'mancha' if g=='#' else None
    if k=='cabeca': return 'mancha' if e((3.4,9,-6.2),(2.6,3.4,2.8)) else None
ops={28:pinta(lisa),29:pinta(lama_),30:pinta(mancha)}
nome={28:'rosinha',29:'pezinho na lama',30:'manchinhas'}
for n,t in ops.items(): salvar(t,f'{OUT}porquinho-{n}.png')
F=lambda t:ImageFont.truetype(FONTE,t); W,Hh=1350,1000
o=Image.new('RGB',(W,Hh),(136,158,104)); d=ImageDraw.Draw(o); d.rectangle((0,590,W,Hh),fill=(122,143,92))
def cola(im,cx,base): o.paste(im,(int(cx-im.width/2),int(base-im.height)),im)
for k,n in enumerate(ops):
    im=Image.open(f'{OUT}porquinho-{n}.png'); cx=225+k*450
    d.text((cx-195,16),str(n),font=F(44),fill='white'); d.text((cx-125,32),nome[n],font=F(24),fill='white')
    cola(render(im,PORQUINHO,38,20,22),cx,390)
    for dx,y in zip((-150,0,150),(0,-90,215)): cola(render(im,PORQUINHO,y,14,10),cx+dx,560)
d.text((20,604),'a mãe, como já está na GM',font=F(24),fill='white'); d.text((560,604),'todos na mesma escala',font=F(24),fill='white')
e=13; cola(render(Image.open(MAE),PORCO,38,20,e),260,960)
for n,x in zip(ops,(660,900,1140)): cola(render(Image.open(f'{OUT}porquinho-{n}.png'),PORQUINHO,38,20,e),x,930); d.text((x-14,945),str(n),font=F(24),fill='white')
o.save(OUT+'rosa-rodada1.png')
