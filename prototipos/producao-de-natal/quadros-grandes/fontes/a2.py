from eng import *
# ---- caravana nas dunas 128x64
q=Q(128,64,11)
q.sky([(0,H('6f7db0')),(12,H('a493b8')),(24,H('e0a9a4')),(34,H('f6cf9a')),(42,H('fbe6b8'))],None,'h',.007)
for i in range(16):
    x,y=q.r.integers(3,124),q.r.integers(3,13);q.l[y,x,0]+=.14
# lua fina e sol
q.glow(94,31,30,H('ffe295'),.75,1.3);q.p(q.ell(94,31,8,8),C('block/glowstone',97),.02*(31-q.y)/8,'n',.006)
q.p(q.ell(22,11,4.5,4.5)&~q.ell(24,10,4.2,4.2),H('fbf3e0'))
for x,y,w in((60,14,20),(68,16,14),(100,20,17),(10,24,16),(34,27,12),(112,27,10)): q.p(q.rect(x,y,w,1)|q.rect(x+3,y-1,w-8,1),H('f3b8a0'),.02,'h',.01,.75)
# piramides de rocha distantes
def dune(f,c,cs,dl=0,a=.012):
    m=q.y>=f; q.p(m,c,dl,'h',a);return m
# oasis distante: rochedo
q.p(q.poly((36,42),(41,33),(46,31),(50,34),(56,33),(62,42)),H('b98a8c'),-.03*(q.x-48)/10,'h',.012)
q.p(q.poly((108,42),(112,36),(118,35),(127,40),(127,44)),H('c39690'),0,'h',.012)
sA=H('e2b183');sB=H('d99a66')
def ridge(pts):
    xs=[p[0] for p in pts];ys=[p[1] for p in pts];return np.interp(q.x,xs,ys)
def dn(pts,lit,shade,crest,slope,dl=0):
    """duna: lado de luz + face de sombra a partir da crista"""
    f=ridge(pts);m=q.y>=f;q.p(m,lit,dl-.0028*(q.y-f),'h',.012)
    s=m&(q.x>=crest[0]-(q.y-crest[1])*slope[0])&(q.x<=crest[0]+(q.y-crest[1])*slope[1]);
    return m,f
f=36+3.5*np.sin(q.x/17+.5)+1.5*np.sin(q.x/7.3);m=q.y>=f
q.p(m,H('e9bd90'),-.004*(q.y-f),'h',.01)
def bigdune(px,py,L,Rr,base,lit,shd,cur):
    # pico px,py ; crista serpenteia ate a base
    left=py+(base-py)*np.clip((px-q.x)/L,0,1)**.8;right=py+(base-py)*np.clip((q.x-px)/Rr,0,1)**.75
    top=np.where(q.x<px,left,right);m=(q.y>=top)&(q.x>px-L)&(q.x<px+Rr)
    q.p(m,lit,-.003*(q.y-py),'h',.012)
    t=np.clip((q.y-py)/(base-py),0,2);cx=px+cur*np.sin(t*2.6)*t**.5
    s=m&(q.x<cx);q.p(s,shd,-.02+.05*t,'h',.012)
    # marcas do vento
    return m,s
bigdune(20,30,60,52,58,H('efc08a'),H('b77d6d'),14)
bigdune(112,33,48,60,60,H('f0c490'),H('bd8470'),-9)
f=49+2.5*np.sin(q.x/21+2.4)-.0*q.x;m=q.y>=f
q.p(m,H('e8b077'),-.004*(q.y-f),'h',.012)
q.p(m&(q.y<f+1),H('f8d9a2'),0,'h',.01)
for i in range(26):
    x=q.r.integers(3,118);y=q.r.integers(53,61);q.p(q.rect(x,y,q.r.integers(5,13),1),H('c98a5c'),.02,'h',.01,.55)
# caravana
def camel(x,y,c,load,flip=False,small=False):
    k=np.array(c);D=k-[.09,0,0];L=k+[.05,0,0]
    # sombra comprida
    q.p(q.poly((x-10,y+18),(x+13,y+17),(x+6,y+20),(x-16,y+20)),H('9b6458'),0,'h',.01,.65)
    for a,b,dd in((3,0,1),(14,1,1),(1,0,0),(16,0,0)):
        cc=D if dd else k;q.p(q.rect(x+a,y+10,2,8),cc,-.004*(q.y-y-10),'v',.012);q.p(q.rect(x+a,y+13,2,1),cc,-.03);q.p(q.rect(x+a,y+17,3,1),D,-.03)
    b=q.ell(x+9,y+8,9.4,4.6);q.p(b,k,-.012*(q.y-y-8),'n',.014)
    q.p(q.ell(x+9,y+3.5,4.2,4.2),k,-.01*(q.y-y-3),'n',.014)
    m,sd,_=q.tube([(x+17,y+8),(x+21,y+9),(x+22.5,y+4),(x+23,y)],4.6,2.8);q.p(m,k,-.03*sd,'n',.012)
    q.p(q.ell(x+25,y-1,3.6,1.9),L,0,'n',.01);q.p(q.rect(x+27,y-1,2,2),L,-.03);q.px([(x+22,y-3),(x+23,y-3)],D);q.px([(x+25,y-2)],H('2a1a10'));q.px([(x+28,y+1)],D)
    q.p(q.line([(x,y+6),(x-2,y+11)]),D);q.px([(x-2,y+12)],D-[.1,0,0])
    q.p(q.line([(x+24,y+1),(x+27,y+1)]),C('block/red_wool',50))
    load(x,y)
def rug(x,y,a,b):
    m=q.rect(x+4,y+2,10,8);q.p(m,a,-.01*(q.y-y-5),'h',.012);q.p(q.rect(x+4,y+4,10,1)|q.rect(x+4,y+8,10,1),b);q.px([(x+i,y+6) for i in range(5,14,2)],b);q.px([(x+i,y+10) for i in range(4,14,2)],b)
RED=C('block/red_wool',50);GO=C('block/gold_block',45);BL=C('block/blue_wool',50);WH=C('block/white_wool',60);CY=C('block/cyan_wool',45);PU=C('block/purple_wool',45)
def rider(x,y,robe,tur):
    q.p(q.poly((x+6,y+4),(x+7,y-4),(x+11,y-4),(x+13,y+4)),robe,-.02*(q.x-x-9)/3,'v',.014)
    q.p(q.line([(x+11,y-2),(x+15,y)],2),robe,-.04);q.px([(x+16,y)],H('a86a44'));q.p(q.line([(x+16,y+1),(x+23,y+1)]),H('6b3a20'))
    q.p(q.rect(x+8,y-8,4,4),H('b87a50'));q.p(q.ell(x+9.5,y-9,3.2,2.1),tur,.02,'h',.01);q.p(q.rect(x+6,y-8,2,6),tur,-.05);q.px([(x+11,y-7)],H('2a1a10'))
def l1(x,y): rug(x,y,RED,GO);rider(x,y,BL,WH)
def l2(x,y):
    rug(x,y,CY,WH)
    q.p(q.rect(x+2,y-1,6,6),C('block/oak_planks',70),-.01*(q.y-y),'h',.014);q.p(q.rect(x+2,y+1,6,1),C('block/oak_planks',20))
    q.p(q.ell(x+11.5,y+2,3,3.8),C('block/bricks',25),-.03*(q.x-x-11)/3);q.p(q.rect(x+9,y+1,6,1),GO);q.p(q.rect(x+10,y-3,3,1),C('block/bricks',10))
    q.p(q.rect(x+3,y-4,5,1)|q.rect(x+2,y-3,7,2),RED);q.p(q.rect(x+3,y-4,1,3)|q.rect(x+7,y-4,1,3),GO)
def l3(x,y):
    rug(x,y,PU,GO)
    q.p(q.rect(x+4,y-7,1,9)|q.rect(x+13,y-7,1,9),H('6b3a20'));q.p(q.rect(x+5,y-6,8,8),H('5a2430'),0);q.p(q.poly((x+2,y-7),(x+9,y-13),(x+15,y-7)),RED,-.03*(q.x-x-9)/6,'h',.012);q.p(q.poly((x+8,y-7),(x+9,y-13),(x+10,y-7)),GO);q.p(q.rect(x+2,y-7,14,1),GO);q.px([(x+i,y-6) for i in range(2,16,2)],GO)
    q.p(q.rect(x+7,y-3,4,5),C('block/green_wool',75));q.p(q.rect(x+7,y-6,4,3),H('c98a5c'));q.p(q.rect(x+7,y-6,4,1)|q.rect(x+7,y-6,1,5),H('2a1a10'));q.px([(x+10,y-5)],H('2a1a10'))
    q.p(q.rect(x+5,y-6,1,8)|q.rect(x+12,y-6,1,8),C('block/pink_wool',60))
cA=H('c98f58')
q.p(q.line([(24,34),(30,38),(38,38)]),H('6b3a20'))
q.p(q.line([(65,33),(72,37),(80,35)]),H('6b3a20'))
camel(8,34,H('b87c4c'),l2);camel(48,33,H('9c5f3a'),l3);camel(87,32,H('c98f58'),l1)
# filhote
x,y=36,46
k=H('b0703f')
q.p(q.rect(x-5,57,14,1),H('9b6458'),0,'n',0,.6)
for a in(0,2,7,9): q.p(q.rect(x+a,y+5,1,6),k,-.05*(a in(2,7)))
q.p(q.ell(x+4.5,y+3.5,5,2.6),k,-.02*(q.y-y-3));q.p(q.ell(x+4,y+1,2,2),k);q.p(q.line([(x+9,y+3),(x+11,y),(x+11,y-2)],2),k);q.p(q.rect(x+11,y-3,4,2),k,.04);q.px([(x+12,y-3)],H('2a1a10'));q.px([(x+10,y-4)],k-[.08,0,0]);q.p(q.rect(x+9,y+1,3,1),RED)
# mato seco e cacto
for x,y in((120,56),(4,58),(79,58)):
    for d in(-2,-1,0,1,2): q.p(q.line([(x,y+2),(x+d,y-1+abs(d)//2)]),C('block/dead_bush',50))
q.save('4x2_caravana_nas_dunas')

# ---- casinhas no canal 128x64
q=Q(128,64,8)
q.sky([(0,H('97bfd8')),(18,H('c4dbe6')),(34,H('f2deca'))])
q.cloud(20,8,.8);q.cloud(70,5,.7);q.cloud(112,9,.9)
T=C('block/white_wool',70)
WY=41
def hs(x,w,top,wall,roof,kind,cols,door,wdl=0,sh_c=None,flower=True):
    m=q.rect(x,top,w,WY-top);q.p(m,wall,wdl-.04*(q.x-x)/w,'h',.01);q.p(q.rect(x+w-1,top,1,WY-top),wall,wdl-.12)
    if kind=='tri': r=q.poly((x-1,top),(x+w//2,top-8),(x+w,top));q.p(r,roof,-.012*(q.y-top+4),'h',.02);q.p(q.rect(x+w//2-1,top-4,3,3),T);q.p(q.rect(x+w//2,top-3,1,2),H('4a6a86'))
    if kind=='step':
        for i in range(5): q.p(q.rect(x+i*w/10,top-2*(i+1),w-2*i*w/10,2),wall,wdl-.02);q.p(q.rect(x+i*w/10,top-2*(i+1),w-2*i*w/10,1),T,-.02)
        q.p(q.ell(x+(w-1)/2,top-4,1.6,1.6),H('4a6a86'))
    if kind=='sino':
        r=q.ell(x+(w-1)/2,top,w/2-1.5,8)&(q.y<top);q.p(r,wall,wdl-.01);q.p(r&~sh(r,0,1),T,-.02);q.p(q.rect(x,top-1,w,1),T,-.03);q.p(q.rect(x+w//2-1,top-5,3,4),T);q.p(q.rect(x+w//2,top-4,1,3),H('4a6a86'))
    if kind=='man':
        r=q.poly((x-1,top),(x+2,top-7),(x+w-3,top-7),(x+w,top));q.p(r,roof,-.01*(q.y-top+4),'h',.02)
        for a in(x+3,x+w-6): q.p(q.rect(a,top-6,4,5),T);q.p(q.rect(a+1,top-5,2,3),H('4a6a86'))
    n=cols;fl=[y for y in range(top+2,WY-11,8)]
    for i in range(n):
        wx=int(round(x+(i+.5)*w/n-1.5))
        for y in fl:
            q.p(q.rect(wx-1,y-1,5,7),T,-.01);q.p(q.rect(wx,y,3,5),H('4a6a86'),-.012*(q.y-y),'n',.01);q.px([(wx,y),(wx,y+1),(wx+1,y)],H('97bfd8'));q.p(q.rect(wx,y+2,3,1),T,-.03)
            if sh_c is not None: q.p(q.rect(wx-2,y,1,5)|q.rect(wx+4,y,1,5),sh_c)
            if flower and (i+y)%2==0:
                q.p(q.rect(wx-1,y+6,5,1),C('block/green_wool',60));q.px([(wx-1,y+5),(wx+1,y+5),(wx+3,y+5)],[C('block/red_wool',80),C('block/pink_wool',70),C('block/yellow_wool',70)][(i+y//8)%3])
    # terreo
    dx=x+2 if door[0]=='l' else x+w-7
    q.p(q.rect(dx-1,WY-9,6,9),T,-.03);q.p(q.rect(dx,WY-8,4,8),door[1],-.0,'v',.012);q.px([(dx+1,WY-7),(dx+2,WY-7)],H('97bfd8'));q.px([(dx+3,WY-4)],GO)
    sx=x+8 if door[0]=='l' else x+2;sw=w-10
    if sw>3: q.p(q.rect(sx-1,WY-8,sw+1,7),T,-.03);q.p(q.rect(sx,WY-7,sw-1,5),H('fece57'),-.02*(q.y-WY+7),'n',.02);
    if door[2] is not None and sw>3:
        a=q.rect(sx-2,WY-10,sw+3,3);q.p(a,door[2],0);q.p(a&((q.x-sx)%4<2),T)
Gn=C('block/green_wool',35);Bl=C('block/blue_wool',40);Rd=C('block/red_wool',45);Br=C('block/oak_log',35)
rt=C('block/bricks',10);rg=C('block/gray_wool',45)
hs(-4,20,17,H('d98c7a'),rg,'man',2,('r',Gn,None),0,Gn)
hs(16,15,14,H('e6c46a'),rt,'step',2,('l',Bl,None))
hs(31,18,20,H('7fb0cf'),rt,'tri',2,('l',Rd,C('block/red_wool',60)),0,T-[.05,0,0])
hs(49,14,12,H('ece6db'),rg,'sino',2,('r',Gn,None),-.04,Bl)
hs(63,19,18,H('c0584a'),rg,'man',3,('l',Br,C('block/green_wool',60)))
hs(82,14,15,H('a8c48a'),rt,'tri',2,('r',Rd,None),0,T-[.05,0,0])
hs(96,17,19,H('f0b48c'),rt,'step',2,('l',Gn,C('block/blue_wool',60)))
hs(113,18,14,H('8f86b8'),rg,'sino',2,('l',Br,None),.03)
# chamines
for x,y in((36,10),(87,5),(70,8)): q.p(q.rect(x,y,3,5),C('block/bricks',25),0,'h',.02);q.p(q.rect(x-1,y,5,1),C('block/bricks',10))
# cais
q.p(q.rect(0,WY,128,2),C('block/stone_bricks',60),0,'h',.012);q.p(q.rect(0,WY+2,128,4),C('block/stone_bricks',25),-.02,'h',.02)
for y,o in((WY+2,0),(WY+4,4)):
    q.dark(q.rect(0,y+1,128,1),.05);q.dark((q.y>=y)&(q.y<y+2)&((q.x+o)%8==0),.05)
# agua com reflexo
ref=np.zeros_like(q.l);w0=WY+6
W2=H('4c7ea8')
for y in range(w0,64):
    src=max(0,int(WY-1-(y-w0)*1.75));off=int(round(1.5*np.sin(y*1.7)))
    row=np.roll(q.l[src],off,0);row=sum(np.roll(row,k,0) for k in range(-2,3))/5;t=.6+.008*(y-w0)
    q.l[y]=row*(1-t)+W2*t;q.l[y,:,0]-=.05;q.l[y]+=0
q.l[w0:,:,0]+=q.grain('h',.014)[w0:]
q.p(q.rect(0,w0,128,1),H('2f4a68'),0,'h',.01,.6)
for i in range(46):
    x=q.r.integers(1,122);y=q.r.integers(w0+2,62);q.p(q.rect(x,y,q.r.integers(3,8),1),H('d8f1f3'),0,'n',0,.33)
# barcos
def boat(x,y,L,c,mast=0,sail=None,cab=False):
    q.p(q.rect(x+1,y+6,L-2,2),H('24415f'),0,'h',.01,.55)
    m=q.poly((x,y),(x+L,y-1),(x+L-4,y+5),(x+3,y+5));q.p(m,c,-.012*(q.y-y),'h',.012);q.p(m&(q.y<=y),T);q.p(m&(q.y>=y+4),Br,-.03)
    if cab:
        q.p(q.rect(x+5,y-5,9,5),C('block/birch_planks',70),0,'h',.012);q.p(q.rect(x+4,y-6,11,1),Rd);q.p(q.rect(x+6,y-4,2,2)|q.rect(x+10,y-4,2,2),H('4a6a86'))
    if mast:
        q.p(q.rect(x+L//2+2,y-mast,1,mast),Br)
        if sail is not None:
            s=q.poly((x+L//2+4,y-mast+2),(x+L-1,y-3),(x+L//2+4,y-3));q.p(s,sail,-.02*(q.x-x-L/2)/8,'v',.01);s=q.poly((x+L//2,y-mast+4),(x+3,y-3),(x+L//2,y-3));q.p(s,sail,-.05,'v',.01)
boat(6,50,25,C('block/red_wool',55),0,None,True)
boat(80,52,26,C('block/blue_wool',45),21,C('block/white_wool',70))
# remador e barquinho de madeira
x,y=47,54
q.p(q.rect(x+1,y+4,16,2),H('24415f'),0,'h',.01,.55);m=q.poly((x,y),(x+18,y),(x+15,y+4),(x+3,y+4));q.p(m,C('block/oak_planks',85),-.02*(q.y-y),'h',.014);q.p(m&(q.y<=y),C('block/oak_planks',40))
q.p(q.poly((x+7,y-1),(x+8,y-6),(x+11,y-6),(x+12,y-1)),T);q.p(q.rect(x+7,y-5,6,1)|q.rect(x+7,y-3,6,1),Bl);q.p(q.rect(x+8,y-10,4,4),H('d8a179'));q.p(q.rect(x+7,y-11,6,1),GO);q.p(q.rect(x+8,y-12,4,1),GO);q.px([(x+11,y-8)],H('2a1a10'));q.p(q.line([(x+11,y-4),(x+19,y+4)]),C('block/oak_log',80))
# patos
for x,y in((38,57),(34,59),(41,60)):
    q.p(q.rect(x,y,4,2),T);q.p(q.rect(x+3,y-2,2,2),T);q.px([(x+5,y-1)],C('block/orange_wool',60));q.px([(x+4,y-2)],H('2a1a10'))
# cais: gente, arvore, lampiao, bicicleta
def tree(x):
    q.p(q.rect(x,WY-8,2,9),Br);q.fol(x+.5,WY-13,5.5,6,C('block/moss_block',35),38,.12,1.8)
tree(47);tree(113)
def lamp(x):
    q.p(q.rect(x,WY-9,1,10),H('2c2c2c'));q.p(q.rect(x-1,WY-12,3,3),C('block/glowstone',95));q.p(q.rect(x-1,WY-13,3,1),H('2c2c2c'));q.glow(x,WY-11,5,C('block/glowstone',90),.3)
lamp(29);lamp(78)
def man(x,top,hair,leg,flip=0):
    q.p(q.rect(x,WY-3,1,4)|q.rect(x+2,WY-3,1,4),leg);q.p(q.rect(x,WY-7,3,4),top);q.p(q.rect(x,WY-10,3,3),H('d8a179'));q.p(q.rect(x,WY-11,3,1)|q.rect(x+(2 if flip else 0),WY-10,1,2),hair)
man(56,C('block/yellow_wool',50),H('4f2f16'),H('3f4a72'));man(60,C('block/pink_wool',45),H('b5512c'),H('6b3a20'),1)
man(119,C('block/green_wool',60),H('2a1a10'),H('3f4a72'))
q.p(q.rect(122,WY-2,4,2)|q.rect(125,WY-4,2,2),H('b5703f'));q.px([(122,WY),(125,WY)],H('b5703f'))
q.save('4x2_casinhas_no_canal')
