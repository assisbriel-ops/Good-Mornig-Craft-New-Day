from eng import *
from math import sin,cos,pi
RED=C('block/red_wool',50);GO=C('block/gold_block',45);WH=C('block/white_wool',65);BL=C('block/blue_wool',50);SK=H('d8a179')
brs=C('block/gold_block',12);wood=C('block/oak_log',55);wd=C('block/oak_log',20);pl=C('block/oak_planks',85);cop=C('block/copper_block',45,0,.8);glw=C('block/glowstone',92)
# ---- observatorio 128x128
q=Q(128,128,41);r=q.r
dome=H('3f5a72')
q.p(q.y>=0,H('4a3a4e'),0,'m',.012)
# cupula por dentro: gomos
cx=64;hy=86
m=q.y<hy
u=(q.x-cx)/np.sqrt(np.clip(1-((q.y-hy)/118)**2,.05,1));q.p(m,dome,-.05-.07*(np.abs(u)/64)**2+.0006*q.y,'m',.013)
for k in range(-6,7):
    if k==0: continue
    a=k*12.5
    pts=[(cx+a*np.sqrt(max(0,1-((y-hy)/118)**2))*1.0,y) for y in range(-2,hy)]
    q.p(q.line(pts),C('block/oxidized_copper',20),-.12);q.p(sh(q.line(pts),1,0),dome,.03)
for y in(18,42,64):
    q.p(q.line([(x,y-6*(1-((x-cx)/64)**2)+3) for x in range(0,128)]),C('block/oxidized_copper',20),-.14)
# fenda aberta com a via lactea
def edge(y): return 26-6*((hy-y)/118)**2
sl=(np.abs(q.x-cx-6)<edge(q.y))&(q.y<74)
fr=(np.abs(q.x-cx-6)<edge(q.y)+3)&(q.y<76);q.p(fr,brs,-.12+.03*(q.x<cx),'v',.014)
q.sky([(0,H('1f2a52')),(40,H('32437a')),(74,H('6a70a8'))],sl,'m',.008)
ax=(q.x-70)+(q.y-36)*.62;nb=np.exp(-(ax/9.5)**2);wob=.6+.4*np.sin(q.x/5+q.y/8)*np.sin(q.y/6-q.x/11)
o=nb*wob*.62;q.p(sl,H('b79ad0'),0,'m',.02,o);q.p(sl,H('f0c0c8'),0,'m',.02,np.exp(-((ax+1)/4.5)**2)*wob*.55);q.p(sl,H('26305c'),0,'m',.02,np.exp(-((ax-2.5-2*np.sin(q.y/6))/1.7)**2)*.45)
for i in range(190):
    x,y=r.integers(40,97),r.integers(2,73)
    if sl[y,x]: q.l[y,x]=mix(q.l[y,x],H(('fff6dc','dfe9ff','ffffff','ffd9b0')[i%4]),r.uniform(.25,1))
for x,y in((52,14),(84,60),(88,18),(56,52)): q.px([(x,y)],H('ffffff'));q.px([(x-1,y),(x+1,y),(x,y-1),(x,y+1)],mix(H('32437a'),H('ffffff'),.6))
q.p(q.line([(47,30),(54,26)])&sl,H('ffffff'),0,'n',0,.45);q.p(q.line([(53,27),(55,25)]),H('ffffff'))
# saturno
q.ball(60,37,3.6,3.6,H('e8b878'),.1);q.p(q.line([(53,40),(67,34)]),H('f6dcae'));q.px([(59,36),(60,36),(61,36),(58,36)],H('f0cf94'))
# parede redonda, faixa e estantes
q.p((q.y>=74)&(q.y<108),wd,.03,'h',.016)
q.p(q.rect(0,73,128,3),pl,-.03,'h',.012);q.p(q.rect(0,76,128,1),wd,-.05)
def shelf(x,w):
    q.p(q.rect(x,78,w,29),H('24140a'))
    cs=[RED,BL,C('block/green_wool',40),GO,C('block/purple_wool',40),C('block/brown_wool',45),C('block/cyan_wool',30),H('d8c8a4'),C('block/orange_wool',30)]
    for y in(86,95,104):
        a=x+1
        while a<x+w-2:
            z=r.integers(0,12)
            if z==0: a+=2;continue
            bw=r.integers(2,4);bh=r.integers(5,8);c=cs[r.integers(0,9)];bw=min(bw,x+w-1-a)
            q.p(q.rect(a,y-bh,bw,bh),c,-.06-.03*(q.x-a),'n',.01)
            if bw>1:q.p(q.rect(a,y-bh+1,bw,1),c,.08)
            a+=bw
        q.p(q.rect(x,y,w,2),wood,.04,'h',.012)
    q.p(q.rect(x-1,77,2,31)|q.rect(x+w-1,77,2,31),wood,0,'v',.014)
q.p(q.rect(2,77,34,30),C('block/birch_planks',45),-.03,'v',.014)
for x in(10,19,28): q.dark(q.rect(x,77,1,30),.06)
q.p(q.rect(2,104,34,3),wood);q.p(q.rect(35,77,2,30),wood)
shelf(95,31)
# mapa estelar na parede do meio
q.p(q.rect(66,79,26,20),pl);q.p(q.rect(67,80,24,18),H('2c3a66'),0,'n',.01)
q.p(q.ell(79,89,8,8)&~q.ell(79,89,7,7),GO,-.05);
for a,b in(((74,86),(78,84)),((78,84),(82,87)),((82,87),(80,92)),((80,92),(75,91))): q.p(q.line([a,b]),H('8fa6cf'))
q.px([(74,86),(78,84),(82,87),(80,92),(75,91),(69,82),(89,83),(88,95),(70,95)],H('fff6dc'))
# chao
q.p(q.y>=107,C('block/spruce_planks',85),.0,'h',.018)
for y in(112,118,124): q.dark(q.y.astype(int)==y,.05)
for y0,o in((107,0),(113,9),(119,4),(125,12)):
    for x in range(o,128,19): q.dark(q.rect(x,y0,1,5),.05)
rg=q.ell(62,117,46,8.5);q.p(rg,H('2c3a66'),.02,'h',.012);q.p(rg&~q.ell(62,117,43.5,7.3),GO,-.06)
for x,y in((30,117),(40,121),(86,120),(95,116),(72,122),(56,122),(24,114),(80,113)): q.px([(x,y),(x-1,y),(x+1,y),(x,y-1),(x,y+1)],GO)
# luneta
q.p(q.ell(63,118,17,3),H('1a1f3a'),0,'n',0,.5)
q.p(q.poly((58,82),(68,82),(74,117),(52,117)),wood,q.cyl(52,23,.08),'v',.016)
for y in(90,103): q.p(q.rect(54,y,18,2),brs,q.cyl(54,18,.1))
q.p(q.poly((58,82),(68,82),(74,117),(52,117))&(q.x>60)&(q.x<65)&(q.y>94)&(q.y<101),wd,-.03)
q.p(q.rect(50,115,26,4),wd,.04,'h',.014)
A=np.array([33,97.]);B=np.array([92,30.]);d=(B-A)/np.hypot(*(B-A));nn=np.array([-d[1],d[0]])
def seg(t0,t1,w0,w1,c,dl=0):
    a=A+d*t0;b=A+d*t1;m=q.poly(tuple(a+nn*w0),tuple(b+nn*w1),tuple(b-nn*w1),tuple(a-nn*w0))
    s=((q.x-A[0])*nn[0]+(q.y-A[1])*nn[1])/((w0+w1)/2);  # -1..1 (para baixo/direita positivo)
    q.p(m,c,dl-.075*s-.09*s*s+.06*np.exp(-((s+.45)/.18)**2),'n',.01);return m
L=np.hypot(*(B-A))
q.p(q.ell(63,79,8,8),wood,0,'n',.014)
seg(4,16,2.2,2.2,C('block/gray_wool',30));seg(0,5,3.2,3.2,brs)
seg(15,42,5,5.6,C('block/red_wool',30),.02);seg(14,17,6,6,brs,.05);seg(40,44,7,7,brs,.05)
seg(43,L-6,7,8.6,C('block/red_wool',35),.02);seg(62,65,8.6,8.6,brs,.05);seg(L-8,L,10.2,10.6,brs,.06)
a=B+d*0
# lente
q.p(q.poly(tuple(B+nn*10),tuple(B+d*2+nn*9),tuple(B+d*2-nn*9),tuple(B-nn*10)),H('a9d4ea'),0,'n',.01)
# buscadora
f=A+d*30-nn*9;g=A+d*50-nn*11.5;q.p(q.line([tuple(f),tuple(g)],3),brs,.0);q.px([tuple(np.rint(f))],H('2a1a10'))
# engrenagem do suporte
q.ball(63,80,7,7,brs,.13);q.p(q.ell(63,80,4.4,4.4),brs,-.12);q.ball(63,80,2.2,2.2,brs,.1)
for k in range(10): q.p(q.rect(round(63+7.6*cos(k*pi/5)),round(80+7.6*sin(k*pi/5)),2,2),brs,-.03)
# banquinho e astronoma
q.p(q.rect(14,108,14,2),pl,0,'h');q.p(q.line([(16,110),(14,121)],2)|q.line([(24,110),(26,121)],2),pl);q.p(q.rect(15,115,11,1),wd)
sk=H('8a5a3a');dr=C('block/yellow_wool',45)
q.p(q.poly((14,94),(24,94),(27,109),(13,109)),dr,q.cyl(13,14,.08),'v',.014)
q.p(q.tube([(21,107),(31,108),(32,117)],6.5,4.5)[0],H('3f4a72'),0,'v',.012);q.p(q.rect(29,117,8,3),C('block/oak_log',40));q.p(q.rect(28,111,7,1),H('2c3658'))
q.p(q.line([(21,97),(28,101),(33,98)],3),dr,-.05,'n',.01);q.p(q.rect(32,96,3,3),sk)
q.ball(21,86.5,5.6,5.8,sk,.07);hr=H('33231a')
q.p(q.ell(18.5,84.5,6.8,6.2)&~q.poly((21,84),(30,82),(30,94),(21,92)),hr,.03,'m',.022);q.ball(13,80,4.2,4,hr,.09,'m',.02);q.p(q.rect(15,81,4,2),RED)
q.px([(24,86),(25,86)],H('1a100a'));q.p(q.rect(26,87,2,2),sk,.03);q.px([(24,90),(25,90)],H('5a2c20'));q.p(q.rect(14,93,10,3),C('block/red_wool',55),0,'h');q.p(q.rect(14,95,3,8),C('block/red_wool',40),0,'v')
# escrivaninha a direita: globo, vela, papeis
q.p(q.rect(90,101,35,3),pl,.02,'h',.014);q.p(q.rect(92,104,31,4),wood,0,'h',.014);q.p(q.rect(92,108,3,13)|q.rect(120,108,3,13),wood,-.03,'v');q.p(q.rect(104,105,8,2),wd);q.px([(108,106)],GO)
q.p(q.rect(97,98,10,3),H('f0eadf'),0,'n',.012);q.p(q.poly((96,100),(109,100),(107,97),(98,97)),H('f0eadf'),-.01);q.px([(99,98),(100,98),(102,98),(103,98),(100,99),(104,99),(105,99)],H('6a6a8a'))
q.ball(116,92,5.6,5.6,BL,.14);gb=q.ell(116,92,5.4,5.4);q.p(gb&(q.ell(113,90,2.6,2)|q.ell(118,94,2.6,2)|q.ell(118,88,1.6,1)),C('block/green_wool',75),-.01);q.p(q.ell(116,92,7,7)&~q.ell(116,92,6,6)&(q.x>=116),brs);q.p(q.rect(115,98,2,2),brs);q.p(q.rect(113,100,7,1),brs)
q.p(q.rect(92,95,3,6),WH,-.04);q.p(q.rect(91,100,5,1),brs);q.glow(93.5,92,22,glw,.5,1.6);q.p(q.ell(93.3,92.4,1.2,2.4),glw,.03)
# planetario pendurado a esquerda
q.p(q.rect(20,0,1,28),brs,-.1)
q.p(q.ell(20,32,17,5.5)&~q.ell(20,32,16,4.6),brs,.03);q.p(q.ell(20,32,11,3.4)&~q.ell(20,32,10,2.6),brs,-.02)
q.glow(20,31,15,glw,.45);q.ball(20,31,4,4,GO,.1)
for x,y,rr,c in((4.5,33,2.3,C('block/red_wool',70)),(34,29.5,2.8,C('block/light_blue_wool',55)),(12,35,1.7,C('block/green_wool',75)),(29,35,2,C('block/orange_wool',65))): q.ball(x,y,rr,rr,c,.13)
# lampiao da direita e coruja no trilho
q.p(q.rect(110,0,1,30),brs,-.1);q.glow(110,36,24,glw,.45,1.6);q.p(q.poly((105,33),(110,29),(116,33)),brs);q.p(q.rect(106,34,9,8),glw,-.02*np.abs(q.x-110)/3);q.p(q.rect(106,34,1,8)|q.rect(114,34,1,8)|q.rect(110,34,1,8),brs,-.1);q.p(q.rect(105,42,11,2),brs,-.05)
ox,oy=108,66;oc=C('block/brown_wool',70)
q.p(q.ell(ox,oy,5.5,7),oc,q.sph(0,ox,oy,5.5,7,.1),'v',.016);q.p(q.ell(ox,oy+2.4,3.4,4.2),H('ecdcb8'),-.02,'n',.01);q.px([(ox-1,oy+1),(ox+1,oy+2),(ox-1,oy+3),(ox+1,oy+5),(ox,oy+4)],oc)
for s in(-1,1): q.p(q.ell(ox+s*2.4,oy-3,2.3,2.3),H('f6efe0'));q.p(q.rect(ox+s*2+(0 if s>0 else -1),oy-4,2,2),H('2a1a10'))
q.px([(ox-5,oy-8),(ox-4,oy-7),(ox-4,oy-8),(ox+5,oy-8),(ox+4,oy-7),(ox+4,oy-8)],oc);q.px([(ox,oy-2),(ox,oy-1)],C('block/orange_wool',60));q.px([(ox-2,oy+7),(ox+2,oy+7),(ox-1,oy+7),(ox+1,oy+7)],C('block/orange_wool',50))
# livros no chao
for y,c,x,w in((119,BL,100,14),(116,RED,102,12),(113,C('block/green_wool',50),101,11)): q.p(q.rect(x,y,w,3),c,-.0,'h',.01);q.p(q.rect(x+1,y+1,w-1,1),H('f0eadf'),-.05)
q.save('4x4_observatorio_das_estrelas')

# ---- estufa 128x128
q=Q(128,128,52);r=q.r
FL=88;cx=64
q.sky([(0,H('8eb9d3')),(50,H('c4dbe6')),(FL,H('eef0dc'))])
q.cloud(30,22,1.1);q.cloud(98,30,1.2);q.cloud(66,52,.8)
# jardim la fora
q.p(q.y>66+4*np.sin(q.x/11)+2*np.sin(q.x/4),H('b7cf9a'),0,'m',.012);q.p(q.y>76+2*np.sin(q.x/6+1),H('9fc27a'),0,'m',.014)
ir=H('eef2ee');irs=H('a9b8b4')
# telhado em abobada: costelas em perspectiva
def arch(w,top,base,th,dl=0,op=1):
    a=q.ell(cx,base-(base-top)*0,1,1)
    yy=np.clip((base-q.y)/(base-top),0,1);hw=w*np.sqrt(np.clip(1-yy**2.4,0,1))
    m=(np.abs(q.x-cx)<=hw)&(q.y>=top);hw2=hw-th
    return m,(m&~((np.abs(q.x-cx)<=(w-th)*np.sqrt(np.clip(1-np.clip((base-q.y)/(base-top-th),0,1.01)**2.4,0,1)))&(q.y>=top+th)))
# paredao do fundo
mb,eb=arch(34,30,72,2)
# linhas de fuga (tercas)
for ang in np.linspace(0,1,9):
    t=ang*2-1;yy=1-abs(t)**1.0
    hwb=34*np.sqrt(max(0,1-yy**2.4));xb=cx+np.sign(t)*hwb;yb=72-42*yy
    hwf=92*np.sqrt(max(0,1-yy**2.4));xf=cx+np.sign(t)*hwf;yf=78-100*yy
    q.p(q.line([(xb,yb),(xf,yf)],1),ir,-.03)
for x in(-1,1):
    for yb,yf in((79,87),(72,78)): q.p(q.line([(cx+x*34,yb),(cx+x*92,yf)],1),ir,-.05)
for w,t,b,th in((44,14,73,2),(60,-8,75,2)):
    m,e=arch(w,t,b,th);q.p(e,ir,-.02*(q.x>cx),'n',.008);q.p(sh(e,0,1)&~e&m,irs,0,'n',0,.6)
    for s in(-1,1): q.p(q.rect(cx+s*w-(1 if s>0 else 0),b,2,FL-b+4),ir,-.02)
q.p(mb&~eb,H('dbeef2'),0,'n',0,.25)
for x in range(-28,29,7): q.p((mb&(q.x.astype(int)==cx+x)),ir)
for y in(42,55): q.p(mb&(q.y.astype(int)==y),ir)
q.p(eb,ir);q.p(q.rect(cx-34,72,2,16)|q.rect(cx+33,72,2,16),ir);
q.p(q.rect(cx-34,64,69,2),ir,-.02)
for x in range(-28,29,7): q.p(q.rect(cx+x,65,1,20),ir)
# porta
q.p(q.rect(cx-9,64,19,24),C('block/oxidized_copper',30),-.03,'v',.01);q.p(q.rect(cx-7,66,7,15)|q.rect(cx+1,66,7,15),H('cfe6da'));q.p(q.rect(cx-7,73,15,1),C('block/oxidized_copper',30));q.px([(cx-1,78),(cx+1,78)],GO)
q.p(q.rect(cx-34,82,25,6)|q.rect(cx+10,82,25,6),C('block/stone_bricks',60),0,'h',.012)
# reflexos no vidro
for x0 in(12,20,96): q.p(q.poly((x0,40),(x0+4,40),(x0-10,64),(x0-14,64)),WH,0,'n',0,.28)
# chao xadrez em perspectiva
q.p(q.y>=FL,H('e6dcc4'),-.02,'h',.012)
vy=66
for j,(a,b) in enumerate(((88,91),(91,95),(95,100),(100,107),(107,116),(116,128))):
    yc=np.maximum(q.y-vy,1);u=(q.x-cx)/yc*3.0;q.p((q.y>=a)&(q.y<b)&((np.floor(u*1.6+.5)+j)%2==0),C('block/bricks',35),.05,'h',.014)
# canteiros laterais com pedra
def bed(s):
    m=q.poly((cx+s*34,87),(cx+s*66,87),(cx+s*66,128),(cx+s*58,128));q.p(m,C('block/stone_bricks',55),-.01,'h',.016)
    m2=q.poly((cx+s*37,86),(cx+s*66,86),(cx+s*66,116));q.p(m2,H('5a3d28'),0,'m',.02);e=q.line([(cx+s*34,87),(cx+s*58,128)],2);q.p(e,ir,-.05)
bed(-1);bed(1)
g1=C('block/azalea_leaves',50);g2=C('block/green_wool',55);g3=C('block/moss_block',50);g4=C('block/spruce_leaves',45);g5=C('block/lime_wool',35)
def frond(x,y,a,l,c,w=2,droop=.6,dl=0):
    x1=x+cos(a)*l*.55;y1=y+sin(a)*l*.55-2;x2=x+cos(a)*l;y2=y+sin(a)*l+droop*l*.6
    p0,p1,p2=np.array([x,y]),np.array([x1,y1]),np.array([x2,y2])
    for t in np.linspace(0,1,int(l*1.1)):
        p=(1-t)**2*p0+2*t*(1-t)*p1+t*t*p2;h=w*2.4*sin(pi*min(1,.12+t*.88))**.7
        q.p(q.line([tuple(p),(p[0]+(-.35 if x2>x else .35)*h,p[1]+h)]),c,dl-.05*t,'n',.012)
        if h>2.5: q.p(q.line([tuple(p),(p[0]+(.4 if x2>x else -.4)*h*.5,p[1]-h*.35)]),c,dl+.04,'n',.012)
    q.p(q.curve(p0,p1,p2),c,dl+.11,'n',.008)
def palm(x,y,h,c,s,sd):
    rr=np.random.default_rng(sd);m,sdv,_=q.tube([(x,y),(x+s*2,y-h/2),(x+s*1,y-h)],5,3.4);q.p(m,C('block/oak_log',80),-.05*(q.x-x)/2.5-.02,'n',.014);q.dark(m&(q.y.astype(int)%3==0),.05)
    for i,a in enumerate((-2.9,-.25,-2.45,-.7,-2.0,-1.15,-1.57,.1,3.0)): frond(x+s,y-h,a+rr.uniform(-.1,.1),rr.uniform(17,22),c,2.1,.75,-.05+.012*i)
palm(16,98,50,g2,1,3);palm(112,100,44,g1,-1,4)
def leafy(x,y,n,L,c,sd,w=2.8):
    rr=np.random.default_rng(sd)
    for i in range(n):
        a=-pi/2+(i-(n-1)/2)*2.3/n;l=L*rr.uniform(.8,1.1);x2=x+cos(a)*l;y2=y+sin(a)*l
        q.p(q.line([(x,y),(x2,y2)]),c,-.1);
        al=np.arctan2(y2-y,x2-x);dx=q.x-x2;dy=q.y-y2;uu=dx*cos(al)+dy*sin(al);vv=-dx*sin(al)+dy*cos(al)
        m=(uu/(w*1.7))**2+(vv/(w*(1-.25*uu/(w*1.7))))**2<=1;dd=rr.uniform(-.04,.05);q.p(m,c,dd-.025*(vv/w),'n',.012);q.p(m&(np.abs(vv)<.5),c,dd+.09)
leafy(6,102,7,16,g3,1,3.4);leafy(28,95,6,11,g1,2,2.4);leafy(120,104,7,17,g2,3,3.6);leafy(100,95,6,11,g3,4,2.4)
# flores
def bush(x,y,c,fc,n,sd,rx=6,ry=4.5):
    q.fol(x,y,rx,ry,c,26,.12,1.7);rr=np.random.default_rng(sd)
    for i in range(n):
        a,b=x+rr.uniform(-1,1)*rx*.85,y+rr.uniform(-1,.7)*ry*.85;a,b=int(a),int(b);q.px([(a-1,b),(a+1,b),(a,b-1),(a,b+1)],fc);q.px([(a,b)],C('block/yellow_wool',70))
bush(33,99,g4,C('block/pink_wool',60),5,1);bush(18,108,g1,C('block/red_wool',75),6,2,7,6);bush(95,101,g4,C('block/white_wool',70),5,3);bush(110,111,g2,C('block/orange_wool',70),6,4,7,6);bush(6,119,g3,C('block/magenta_wool',60),6,5,8,6.5);bush(122,121,g4,C('block/yellow_wool',75),6,6,8,6)
# vasos pendurados
def hang(x,y,c,fc=None,L=11):
    q.p(q.line([(x,0),(x,y-7)]),irs,-.1);q.p(q.line([(x,y-7),(x-4,y)])|q.line([(x,y-7),(x+4,y)]),irs,-.1)
    for i,dx in enumerate((-5,-3,-1,1,3,5)):
        l=L*(.6+.4*sin(i*2.1+x));q.p(q.line([(x+dx*.8,y),(x+dx,y+l)]),c,.03*(i%2))
        for k in range(1,int(l),2): q.px([(x+dx+(1 if k%4<2 else -1),y+k)],c+[.05,0,0]);
        if fc is not None:q.px([(x+dx,int(y+l)),(x+dx,int(y+l*.6))],fc)
    q.fol(x,y-1,5.5,2.6,c,16,.1,1.5);q.p(q.ell(x,y+1,4.4,3.6)&(q.y>=y+1),C('block/bricks',25),-.04*(q.x-x)/4,'n',.012)
hang(42,28,g3,None,12);hang(86,25,g1,C('block/pink_wool',80),13);hang(64,16,g2,C('block/red_wool',80),9)
# lago com fonte
q.p(q.ell(64,111,28,9.5),H('6b5a48'),0,'n',0,.3);q.p(q.ell(64,108,27,9.3),C('block/stone_bricks',65),0,'h',.014);bx=q.ell(64,108,27,9.3)&~q.ell(64,105.5,27,9.3);q.p(bx,C('block/stone_bricks',45),-.04,'h',.014);q.dark(bx&(q.x.astype(int)%6==0),.06)
wt=q.ell(64,105.5,24,7.4);q.p(wt,H('4c93b8'),.006*(q.y-105),'h',.014);q.p(wt&~sh(wt,0,2),H('2f5f80'),0,'h',.01)
for x,y,w in((48,104,6),(74,109,7),(56,110,5),(78,102,5)): q.p(q.rect(x,y,w,1),H('b9dcef'),0,'n',0,.8)
q.p(q.rect(62,92,5,14),C('block/stone_bricks',70),q.cyl(62,5,.12),'n',.01);q.p(q.ell(64,92,9,2.8),C('block/stone_bricks',75),-.02*(q.y-91),'n',.01);q.p(q.ell(64,91.2,7.4,1.6),H('77b4d4'));q.p(q.rect(63,85,3,6),C('block/stone_bricks',70));q.ball(64.2,84,2.2,2,C('block/stone_bricks',80),.08)
for s in(-1,1):
    q.p(q.curve((64,83),(64+s*5,78),(64+s*6,90)),H('d8f1f3'),0,'n',.01,.9);q.p(q.curve((64+s*8,92),(64+s*12,93),(64+s*12,104)),H('d8f1f3'),0,'n',.01,.85);q.px([(64+s*12-1,104),(64+s*12+2,104),(64+s*13,103)],WH)
for x,y,rx,f in((47,107,4,1),(80,106,4.4,1),(57,111,3.4,0),(72,111.5,3,0),(43,103.5,2.6,0)):
    m=q.ell(x,y,rx,rx*.42);q.p(m&~q.poly((x,y),(x+rx,y-1.4),(x+rx,y+.2)),g2,.03,'n',.012)
    if f: q.px([(x-1,y-1),(x+1,y-1),(x,y-1)],C('block/pink_wool',70));q.px([(x,y-2),(x-2,y-2),(x+2,y-2)],C('block/pink_wool',90));q.px([(x,y-1)],GO)
for x,y,c in((66,108,C('block/orange_wool',60)),(52,105.0,WH)): q.p(q.ell(x,y,2.4,.9),c);q.px([(x+3,int(y)),(x+4,int(y)-1)],c)
# jardineiro ruivo? -> jardineiro de chapeu de palha regando
x=100;dn=C('block/blue_wool',35);sh_=C('block/red_wool',55)
q.p(q.ell(x+1,124.5,9,1.6),H('6b4a38'),0,'n',0,.4)
q.p(q.rect(x-4,111,4,12)|q.rect(x+1,111,4,12),dn,-.03*(q.x>x),'v',.014);q.p(q.rect(x-6,121,6,4)|q.rect(x+1,121,5,4),C('block/green_wool',25),0)
q.p(q.rect(x-5,98,11,14),sh_,q.cyl(x-5,11,.08),'v',.014);q.dark(q.rect(x-5,98,11,14)&((q.x.astype(int)%4==0)|(q.y.astype(int)%4==0)),.05)
q.p(q.rect(x-3,103,7,9)|q.rect(x-3,98,2,6)|q.rect(x+2,98,2,6),dn,.02,'v',.012);q.px([(x-3,103),(x+3,103)],GO)
q.p(q.line([(x+5,100),(x+8,106),(x+3,110)],3),sh_,-.05)
q.ball(x,91.5,5.4,5.4,SK,.07);q.p(q.ell(x,95,4.6,3)&(q.y>=94),H('8a5a34'),0,'n',.02);q.px([(x-3,91),(x+1,91)],H('2a1a10'));q.p(q.rect(x-2,92,2,2),H('c98a62'));q.px([(x-4,93),(x+3,93)],H('e58a7a'));q.p(q.rect(x-2,95,3,1),H('b0503c'))
st=C('block/hay_block_side',60) if os.path.exists(R+'assets/minecraft/textures/block/hay_block_side.png') else GO
q.p(q.ell(x,88,9.5,1.9),st,-.02,'h',.016);q.p(q.ell(x,86.5,5.6,4.6)&(q.y<88),st,.02,'h',.016);q.p(q.rect(x-5,86,11,2),RED)
q.p(q.line([(x-5,100),(x-10,104),(x-14,103)],3),sh_,.0);q.p(q.rect(x-16,102,3,3),SK)
wc=C('block/copper_block',50)
q.p(q.rect(x-21,105,9,8),wc,q.cyl(x-21,9,.13),'n',.01);q.p(q.rect(x-21,105,9,1),wc,.08);q.p(q.line([(x-21,110),(x-27,104)],2),wc,-.04);q.p(q.line([(x-29,105),(x-27,102)],2),wc,.04);q.p((q.ell(x-15,104.5,3.6,3)&~q.ell(x-15,104.5,2.6,2))&(q.y<105),wc,-.05)
for i,(a,b) in enumerate(((-30,107),(-31,109),(-30,111),(-32,112),(-29,109))): q.px([(x+a,b)],H('d8f1f3'))
# banco com vasinhos a esquerda
q.p(q.rect(24,108,24,2),pl,.02,'h',.014);q.dark(q.rect(24,110,24,1),.08);q.p(q.rect(26,110,2,14)|q.rect(44,110,2,14),wood,0,'v');q.p(q.rect(26,118,20,2),pl,-.04,'h',.012)
def pot(x,y,w,h,c): q.p(q.poly((x,y),(x+w-1,y),(x+w-2,y+h-1),(x+1,y+h-1)),c,q.cyl(x,w,.1),'n',.01);q.p(q.rect(x-0,y,w,1),c,.06)
tc=C('block/bricks',25)
pot(25,103,6,5,tc);q.ball(27.8,99,2.6,4,C('block/green_wool',50),.12);q.p(q.rect(30,97,2,3),C('block/green_wool',50));q.px([(27,94),(28,94),(28,93)],C('block/pink_wool',75));q.px([(26,98),(28,100),(29,97),(27,102)],WH)
pot(34,103,6,5,C('block/light_blue_wool',45));leafy(36.5,103,5,7,g5,8,1.5)
pot(42,103,5,5,WH);q.p(q.curve((44,103),(44,94),(49,92)),g1);[q.ball(a,b,1.5,1.4,C('block/magenta_wool',70),.08) for a,b in((49,92),(46.5,93),(50,95),(44.6,96))]
pot(28,113,7,5,tc);leafy(31,113,4,4,g2,9,1.4);q.p(q.rect(37,114,7,4),C('block/oak_planks',95),0,'h');q.px([(38,113),(40,113),(42,113)],g5)
# borboletas
def bf(x,y,c): q.px([(x-2,y-1),(x-1,y),(x-2,y),(x-1,y-1),(x+1,y-1),(x+2,y-1),(x+1,y),(x+2,y)],c);q.px([(x-1,y+1),(x+1,y+1)],c-[.07,0,0]);q.px([(x,y),(x,y+1)],H('2a1a10'))
bf(52,58,C('block/orange_wool',70));bf(76,72,C('block/yellow_wool',75));bf(80,48,C('block/light_blue_wool',60))
# raio de sol
q.p(q.poly((84,2),(104,2),(66,128),(20,128)),H('fff2c8'),0,'n',0,.13*np.clip(1.15-q.y/150,0,1))
q.save('4x4_estufa_de_vidro')
