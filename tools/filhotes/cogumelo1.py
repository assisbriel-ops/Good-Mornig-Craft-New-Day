"""Vaquinhas cogumelo (26.1): igual a mae, e cogumelinho (chapeu de pintas no corpo, patas claras de talo). Cores so da vaca cogumelo GM. Rodar na raiz do repositorio."""
import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']; sys.dont_write_bytecode=True
from gm_tools import *; from render3d import *
OUT='/mnt/project-files/filhotes/cogumelo/'; A='assets/minecraft/textures/entity/cow/'; N26='proximas/26.1/assets/minecraft/textures/entity/cow/'
def mae(cor):                                            # adulto no molde da 26.1: so o focinho muda de lugar
    v=abrir(A+cor+'_mooshroom.png'); f=v[11:14,7:13].copy(); h=abrir(N26+'cow_temperate.png'); a=np.zeros((64,64,4)); a[:32]=v; a[32:]=h[32:]; a[11:14,7:13]=v[11:14,[6,6,6,13,13,13]]
    a[33,10:16]=f[0]; a[34:37,10:16]=f; return a
BR=lambda p:(oklab(p)[:,0]>.78)&(np.hypot(*oklab(p)[:,1:].T)<.03)
MAE=dict(dir='............ .##......... .####....... ..##....###. .......####. ........##..'.split(),esq='.......##... ......####.. ......###... .##......... ####........ .###........'.split(),
 topo='........ ...##... #.####.. ##.###.. #...#... ........ ........ ....##.. ...####. ...###.. ....#... ........'.split())
PIN=dict(dir='....#....... .##.....##.. .##.....##.. .....#...... ..#....#..#. ............'.split(),esq='...#.......# ......##.... #.....##.... ..#......##. .........##. .....#......'.split(),
 topo='........ .##...#. .##..... .....##. ..#..##. ........ .......# .##..... .##..#.. ........ ....##.. ....##..'.split())
CAB=dict(cima='...... .##... .##..# ...... ....##'.split(),frente='....## ...... ...... ...... ...... ......'.split(),dir='..... ..... ..... ..... ....# .....'.split(),esq='..... ..... ..... #.... ..... .....'.split())
def bebe(cor,pintas,seed=4):
    v=abrir(A+cor+'_mooshroom.png'); R=np.random.default_rng(seed); t=np.zeros((64,64,4)); M=PIN if pintas else MAE
    corpo=v[4:32,18:62][opaco(v[4:32,18:62])][:,:3]; br=np.unique(corpo[BR(corpo)],axis=0); lb=oklab(br); W=float(np.median(lb[:,0]))
    pelo=np.r_[corpo,v[16:30,0:16][opaco(v[16:30,0:16])][:,:3]]; pelo=np.unique(pelo[np.hypot(*oklab(pelo)[:,1:].T)>.045],axis=0); lp=oklab(pelo)
    f=v[11:14,7:13].copy(); chifre=v[0:4,22:26][opaco(v[0:4,22:26])][:,:3]; casco=v[30:32,0:16,:3].reshape(-1,3); olho=v[8:11,7:13,:3].reshape(-1,3); olho=olho[oklab(olho)[:,0].argmin()]
    def fur(y0,y1,x0,x1):                                # cor tipica do pelo da mae naquele pedaco, sem o branco
        p=v[y0:y1,x0:x1]; p=p[opaco(p)][:,:3]; k=oklab(p); return np.median(k[np.hypot(k[:,1],k[:,2])>.045],axis=0)
    cima,lado,barr=fur(14,32,50,62),fur(14,32,18,28),fur(14,32,28,40); cima=cima*.45+lado*.55
    pt=[fur(y,y+1,0,16) for y in(20,22,24,26,28)]
    def poe(y,x,pal,lab,o,i,j,g=.009):
        o=np.array(o)+[R.normal(0,g),0,0]; d=np.linalg.norm((lab-o)*[1,.8,.8],axis=1); s=np.argsort(d)[:5]; viz=[t[y,x-1,:3] if i else None,t[y-1,x,:3] if j else None]
        b=[k for k in s if not any(z is not None and (pal[k]==z).all() for z in viz)] or list(s); t[y,x]=[*pal[b[R.integers(min(3,len(b)))]],255]
    for c in BEZERRO:
        k=c['n']
        for (u,w0),(w,h),o,di,dj,n in faces(c):
            for j in range(h):
                for i in range(w):
                    p=o+di*(i+.5)+dj*(j+.5)-n*.01; y,x=w0+j,u+i
                    if k in('corpo','cabeca'):
                        q=(p[1]-(6 if k=='corpo' else 9))/6
                        if k=='corpo':
                            X,Y,Z=int(np.floor(p[0]+4)),int(np.floor(12-p[1])),int(np.floor(6-p[2]))
                            e=M['topo'][Z][X]=='#' if n[1]>.5 else M['dir'][Y][Z]=='#' if n[0]<-.5 else M['esq'][Y][11-Z]=='#' if n[0]>.5 else False
                        elif pintas:
                            fc='cima' if n[1]>.5 else 'frente' if n[2]<-.5 else 'dir' if n[0]<-.5 else 'esq' if n[0]>.5 else None; e=bool(fc) and CAB[fc][j][i]=='#'
                        else:                            # estrela branca da testa da mae
                            e=(n[1]>.5 and p[2]<-6 and (abs(p[0])<1 or (p[2]<-8 and abs(p[0])<2))) or (n[2]<-.5 and (j<2 and abs(p[0])<2 or j==2 and abs(p[0])<1))
                        if e: poe(y,x,br,lb,[W+(.03 if n[1]>.5 else -.03*(1-q)),0,0],i,j,.008); continue
                        b=cima if n[1]>.5 else barr-[.02,0,0] if n[1]<-.5 else lado*q+barr*(1-q); poe(y,x,pelo,lp,b+[(.0 if n[1]>.5 else -.015*(1-q)),0,0],i,j)
                        if k=='corpo' and n[2]>.5 and i==4 and j<5: t[y,x,:3]=v[4+min(j*2,8),45,:3]
                    elif k=='perna':
                        if n[1]<-.5 or (abs(n[1])<.5 and j==5): t[y,x]=[*casco[R.integers(len(casco))],255]
                        elif pintas and (n[1]>.5 or j): poe(y,x,br,lb,[W-.03-.012*j,0,0],i,j,.008)
                        else: poe(y,x,pelo,lp,pt[min(j,4)] if n[1]<.5 else lado,i,j)
                    elif k=='orelha': s=chifre[np.argsort(oklab(chifre)[:,0])]; t[y,x]=[*s[int(np.clip(len(s)*(.75-.45*j if abs(n[1])<.5 else .9 if n[1]>0 else 0),0,len(s)-1))],255]
                    else:
                        col=f[min(j,2) if abs(n[1])<.5 else 0 if n[1]>0 else 2,2,:3]; col=rgb(oklab(col[None])+[R.normal(0,.007)+(.012 if n[1]>.5 else 0),0,0])[0]
                        if n[2]<-.5 and j==1 and i in(0,3): col=f[1,1,:3]
                        t[y,x]=[*col,255]
    for x0 in(1,12):                                     # orelhas em U, como as da mae
        for dx,dy in((0,1),(0,2),(2,1),(2,2),(1,3)): q=t[23+dy,x0+dx]; q[:3]=rgb(oklab(q[None,:3])+[-.09 if np.hypot(*oklab(q[None,:3])[0,1:])>.04 else -.16,0,0])[0]
    for x in(5,10): t[25,x]=[*olho,255]
    return t
if __name__=='__main__':
    im={}; F=lambda s:ImageFont.truetype(FONTE,s); o=Image.new('RGB',(1500,1240),(136,158,104)); d=ImageDraw.Draw(o); d.rectangle((0,620,1500,1240),fill=(122,143,92)); cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    n=17
    for l,cor in enumerate(('red','brown')):
        y=620*l; salvar(mae(cor),f'{OUT}mae-{cor}.png'); m=Image.open(f'{OUT}mae-{cor}.png'); V26=[dict(o=(-6,29,14),s=(12,18,10),uv=(18,4),rot=90,pv=(0,18,20)),dict(o=(-4,16,-15),s=(8,8,6),uv=(0,0)),dict(o=(-3,16,-16),s=(6,3,1),uv=(1,33)),dict(o=(-5,22,-13),s=(1,3,1),uv=(22,0)),dict(o=(4,22,-13),s=(1,3,1),uv=(22,0))]+VACA_CALOR[-4:]
        d.text((20,y+28),'a mãe, já na GM',font=F(24),fill='white'); cola(render(m,V26,38,20,9.5),200,y+400); cola(render(m,V26,0,14,6),200,y+590)
        for p,cx,tx in((0,650,'igual à mãe'),(1,1210,'cogumelinho')):
            q=f'{OUT}{cor}-{n}.png'; salvar(bebe(cor,p),q); b=Image.open(q); d.text((cx-230,y+12),str(n),font=F(44),fill='white'); d.text((cx-155,y+28),tx,font=F(24),fill='white')
            cola(render(b,BEZERRO,38,20,17),cx,y+400)
            for dx,yw in zip((-215,-90,75,210),(0,-90,90,215)): cola(render(b,BEZERRO,yw,14 if yw!=215 else 28,7.5),cx+dx,y+590)
            n+=1
    o.save(OUT+'cogumelo-rodada1.png')
