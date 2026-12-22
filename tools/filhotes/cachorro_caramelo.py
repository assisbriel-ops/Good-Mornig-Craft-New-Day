import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']; sys.dont_write_bytecode=True
from gm_tools import *; from render3d import *
OUT='/mnt/project-files/filhotes/cachorro/'; P='assets/minecraft/textures/entity/wolf/'
v=abrir(P+'wolf.png'); vt=abrir(P+'wolf_tame.png'); vc=abrir(P+'wolf_collar.png')
pelo=np.concatenate([v[20:29,18:42,:3].reshape(-1,3),v[7:13,21:43,:3].reshape(-1,3),v[0:7,28:44,:3].reshape(-1,3)])
l=oklab(pelo); pelo=pelo[np.hypot(l[:,1],l[:,2])>.05]; L_=oklab(pelo)[:,0]; print('pelo',L_.min().round(3),L_.max().round(3))
def tom(L,R):                                           # pixel do pelo do adulto na claridade pedida
    k=np.argsort(abs(L_-L))[:6]; return pelo[R.choice(k)]
creme=np.concatenate([v[26:28,9:17,:3].reshape(-1,3),v[7:10,5:10,:3].reshape(-1,3)]); mel=v[14:16,0:11,:3].reshape(-1,3); cinza=v[20:29,24:30,:3].reshape(-1,3)
def de(fam,L,R): k=np.argsort(abs(oklab(fam)[:,0]-L))[:4]; return fam[R.choice(k)]
perna=lambda j,R:v[20+j,R.integers(0,8),:3]
def pinta(tipo,seed=5):
    t=np.zeros((32,32,4)); R=np.random.default_rng(seed)
    for c in LOBINHO:
        for f,((u,w0),(w,h),o,di,dj,n) in enumerate(faces(c)):   # f: 0 frente 1 dir 2 esq 3 tras 4 topo 5 baixo
            for j in range(h):
                for i in range(w):
                    p=o+di*(i+.5)+dj*(j+.5)-n*.01; k=c['n']; g=R.normal(0,.009)
                    if k=='corpo':
                        q=(p[1]-3)/4
                        L=.665-.012*abs(p[0]) if f==4 else .535+.10*q+(.02 if f==0 else 0)
                        col=tom(L+g,R)
                        if f==5: col=de(cinza,.68+g,R)
                        if tipo=='claro':
                            onda=3.95+.95*(np.sin(p[2]*1.05+.4)>.15)
                            if f==5 or f in(1,2) and p[1]<onda or f==0 and (p[1]<5 or p[1]<6 and abs(p[0])<2): col=de(creme,(.77 if f==5 else .81+.02*q)+g,R)
                        elif f==0 and (p[1]<4 and abs(p[0])<2 or p[1]<5 and abs(p[0])<1): col=de(cinza,.72+g,R)   # peito do adulto
                    elif k=='cabeca':
                        q=(p[1]-4)/5; L=.675 if f==4 else .54 if f==5 else .56+.095*q-(.02 if f==3 else 0)
                        col=tom(L+g,R)
                        if f==0: col=v[(4,5,6,8,9)[j],4+i,:3]
                        if f==0 and i in(0,5) and j in(1,2): col=tom(.635-.02*j+g,R)      # sobrancelha so em cima do olho
                        if f in(1,2) and p[2]<-6 and p[1]<6: col=v[8 if p[1]>5 else 9,3 if f==1 else 10,:3]
                        if f in(1,2) and p[2]<-5 and p[2]>-6 and p[1]<5: col=v[9,3 if f==1 else 10,:3]
                    elif k=='focinho':
                        col=de(mel,(.80 if f==4 else .74 if f==0 else .725)+g,R)
                        if f==5 or f!=4 and j==1: col=v[16,(2+i)%8,:3]
                        if f==0 and j==0 and i==1: col=v[14,5,:3]
                    elif k=='orelha':
                        col=tom((.66,.63)[min(j,1)]+g,R) if f!=0 else de(creme,(.80,.76)[j]+g,R)
                        if f==0 and j==0 and i==(1 if p[0]>0 else 0): col=tom(.63+g,R)
                    elif k=='perna':
                        col=tom(.57+g,R) if f==4 else perna(7,R) if f==5 else perna((1,3,5)[j],R)
                        if tipo=='claro' and f!=4: col=de(creme,.80+g,R) if f==5 or j==2 else tom((.60,.565)[j]+g,R)
                    elif k=='rabo':                       # linha 0 = ponta
                        col=de(creme,.765+g,R) if f==4 or f<4 and j<2 else v[(24,22)[j-2],9+(i+f*2)%8,:3] if f<4 and j<4 else tom(.62+g,R)
                    t[w0+j,u+i]=[*col,255]
    if tipo=='mascara':
        esc=lambda q:v[(23,24,22)[q],R.integers(0,8),:3]
        for y,x in [(20,i) for i in range(5,11)]+[(21,i) for i in range(5,11)]+[(20,4),(21,4),(21,3),(20,11),(21,11),(21,12),(19,7),(19,8)]: t[y,x,:3]=esc(2 if y<21 else 0)
        for (u,w0),(w,h),*_ in faces(LOBINHO[2])[:5]:
            for j in range(h):
                for i in range(w): t[w0+j,u+i,:3]=esc(2 if w0<14 else j)
        t[14,20,:3]=v[27,3,:3]
        for u in(1,21):                                 # orelhinhas escuras por fora
            for i in(0,1): t[5,u+i,:3]=esc(0)
        for u in(0,3,20,23): t[6,u,:3]=esc(2); 
        for u in(4,5,24,25): t[6,u,:3]=esc(2)
    return t
def gorro(src):                                         # toquinha do adulto, no molde do filhote
    g=np.zeros((32,32,4))
    for y in range(5): g[12+y,5:11]=src[(0,1,2,3,2)[y],4:10]
    for x in range(22): g[17,x]=src[4,(x-1)%20]
    for a,b in(((18,17),(6,16)),((18,18),(6,17)),((19,17),(7,16))): g[a]=src[b]
    return g
def veste(t,g): o=t.copy(); m=g[...,3]>127; o[m]=g[m]; return o
ops={42:pinta('mae'),43:pinta('claro'),44:pinta('mascara')}
nome={42:'igual ao adulto',43:'barriguinha clara',44:'focinho escurinho'}
G=gorro(vt); salvar(gorro(vc),OUT+'toquinha.png'); im={}; sem={}
for n,t in ops.items():
    salvar(t,f'{OUT}caramelo-{n}.png'); salvar(veste(t,G),f'{OUT}caramelo-{n}-manso.png')
    sem[n]=Image.open(f'{OUT}caramelo-{n}.png'); im[n]=Image.open(f'{OUT}caramelo-{n}-manso.png')
F=lambda t:ImageFont.truetype(FONTE,t); W,Hh=1350,1060
o=Image.new('RGB',(W,Hh),(136,158,104)); d=ImageDraw.Draw(o); d.rectangle((0,620,W,Hh),fill=(122,143,92))
def cola(m,cx,base): o.paste(m,(int(cx-m.width/2),int(base-m.height)),m)
for k,n in enumerate(ops):
    cx=225+k*450
    d.text((cx-195,16),str(n),font=F(44),fill='white'); d.text((cx-125,32),nome[n],font=F(24),fill='white')
    cola(render(im[n],LOBINHO,38,20,22),cx,400)
    for dx,y in zip((-155,-15,145),(0,-90,215)): cola(render(im[n],LOBINHO,y,14 if y!=215 else 28,10),cx+dx,595)
d.text((20,634),'o adulto, como já está na GM',font=F(24),fill='white'); d.text((560,634),'sem a toquinha (antes de adotar), na mesma escala do adulto',font=F(24),fill='white')
cola(render(Image.open(P+'wolf_tame.png'),LOBO,38,20,15),260,1025)
for n,x in zip(ops,(660,900,1140)): cola(render(sem[n],LOBINHO,38,20,15),x,960); d.text((x-14,985),str(n),font=F(24),fill='white')
o.save(OUT+'caramelo-rodada1.png')
