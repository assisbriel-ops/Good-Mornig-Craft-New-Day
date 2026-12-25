from eng import *
from math import sin,cos,pi
RED=C('block/red_wool',50);GO=C('block/gold_block',45);WH=C('block/white_wool',65);BL=C('block/blue_wool',50)
# ---- dragao dormindo no tesouro 128x96
q=Q(128,96,21)
st=H('5a5e78')
q.p(q.y>=0,st,-.12+.0*q.y,'m',.02)
# paredes da caverna em blocos de rocha
r=q.r
for i in range(130):
    x,y=r.integers(0,128),r.integers(0,70);w,h=r.uniform(5,12),r.uniform(3,7);d=np.hypot((x-64)/64,(y-30)/45)
    m=q.ell(x,y,w,h);q.p(m,st,-.13-.05*d+.05*(-(q.y-y)/h)*.6+r.normal(0,.012),'m',.012)
# abertura com luar
op=q.ell(30,22,20,17)|q.ell(38,27,15,13)|q.ell(20,27,12,12)
q.p(q.ell(30,22,22,19)|q.ell(38,27,17,15)|q.ell(20,27,14,14),st,.02,'m',.02)
sk=q.sky([(3,H('2c3a66')),(25,H('4f6496')),(40,H('93a6c8'))],op)
for i in range(22):
    x,y=r.integers(10,52),r.integers(6,30)
    if op[y,x]: q.l[y,x,0]+=r.uniform(.2,.45)
q.p(q.ell(35,17,6,6),H('fbf6e4'),0,'m',.01);q.p(q.ell(33,16,1.4,1.2)|q.ell(37,19,1.8,1.4)|q.ell(37,14,1,1),H('d9d3bd'));
q.p(op&(q.y>33+2*np.sin(q.x/4)),H('46587f'),0,'m',.01);q.p(op&(q.y>37+1.5*np.sin(q.x/3+1)),H('33456a'),0,'m',.012)
# estalactites
for x,h,w in((60,16,4),(68,24,5),(77,13,4),(92,20,5),(104,12,4),(116,22,5),(84,8,3),(52,8,3)):
    m=q.poly((x-w,0),(x+w,0),(x,h));q.p(m,st,-.04-.05*(q.x-x)/w,'v',.014)
# feixe de luar
q.p(q.poly((20,38),(46,30),(100,96),(40,96)),H('b9c8e8'),0,'n',0,.16*np.clip(1-(q.y-30)/80,0,1))
# tochas na parede
def torch(x,y):
    q.glow(x,y-3,26,C('block/fire_0',60),.5,1.7);q.p(q.rect(x-1,y,3,9),C('block/oak_log',50),0,'v');q.p(q.rect(x-2,y-1,5,2),C('block/gold_block',10));
    q.p(q.ell(x,y-4,2.6,4),C('block/fire_0',30));q.p(q.ell(x,y-3,1.7,2.8),C('block/fire_0',80));q.px([(x,y-9),(x,y-8)],C('block/fire_0',40))
torch(74,36);torch(118,38)
# monte de ouro
g0=C('block/gold_block',35);gd=C('block/gold_block',1);gb=C('block/gold_block',97)
def pile(top,c,dl,n,sd):
    m=q.y>=top;q.p(m,c,dl-.0035*(q.y-top),'n',.03)
    rr=np.random.default_rng(sd)
    for i in range(n):
        x=rr.integers(0,127);t=top[0,x] if top.shape[0]==1 else top[50,x];y=rr.integers(int(t),96)
        z=rr.choice([-.16,-.1,.05,.1]);k=dl+z
        q.p(q.rect(x,y,3,2),c,k+.03,'n',.01);q.p(q.rect(x,y+1,3,1),c,k-.08,'n',.01);
        if z>.08:q.px([(x,y)],gb+[.03,0,0])
base=64+10*((q.x-66)/66)**2-3*np.sin(q.x/9)
pile(66+ -8*np.exp(-((q.x-108)/16)**2)-10*np.exp(-((q.x-12)/14)**2)+1.2*np.sin(q.x/4),g0,-.05,220,1)
# taca, coroa, bau atras
def chest(x,y):
    W=C('block/oak_planks',55)
    q.p(q.poly((x,y-9),(x+2,y-14),(x+20,y-14),(x+22,y-9)),W,.01,'h',.014);q.p(q.rect(x+1,y-9,20,4),H('3a2412'))
    for i in range(18):
        a=r.integers(x+2,x+18);b=r.integers(y-10,y-5);q.p(q.rect(a,b,3,2),gb,r.choice([-.12,0,-.05]))
    q.p(q.rect(x,y-5,22,12),W,-.03-.008*(q.y-y),'h',.016);q.dark(q.rect(x,y,22,1),.06)
    for a in(x+2,x+18): q.p(q.rect(a,y-5,2,12),C('block/iron_block',5),-.12);q.p(q.rect(a,y-14,2,5),C('block/iron_block',5),-.05)
    q.p(q.rect(x+9,y-6,4,5),GO);q.px([(x+10,y-4),(x+11,y-4)],H('3a2412'))
chest(3,58)
def cup(x,y,c=GO):
    q.p(q.ell(x,y,4,4)&(q.y>=y-1),c,-.05*(q.x-x)/4,'n',.01);q.p(q.rect(x-4,y-2,9,1),c,.08);q.p(q.rect(x,y+4,1,3),c,-.06);q.p(q.rect(x-2,y+7,5,1),c,-.03);q.px([(x-1,y+1)],RED);q.px([(x+1,y+1)],BL)
cup(121,50)
# dragao: verde-agua, enrolado
dc=C('block/cyan_wool',35);dc=mix(dc,H('3f8a78'),.5);bel=C('block/birch_planks',85);wg=H('d9825a')
# corpo (grande monte)
def scal(m,cx,cy,amt=.035,st=5):
    yy=(q.y//3).astype(int);u=((q.x+(yy%2)*st/2)%st);v=q.y%3
    e=m&(v==2)&(u>0)&(u<st-1);q.l[...,0]-=np.where(e,amt,0)
cx,cy=80,62
m,sd,_=q.tube([(105,66),(116,72),(116,82),(100,88),(80,88),(58,89),(44,86),(34,88)],17,2.5)
b=q.ell(cx,cy,29,21)&(q.y<84)
q.p(b,dc,q.sph(b,cx,cy,29,21,.17),'n',.014);scal(b,cx,cy)
# espinhos do dorso
for i,a in enumerate(np.linspace(-2.45,-.25,10)):
    x=cx+29*cos(a);y=cy+21*sin(a);nx,ny=cos(a),sin(a);h=5.5
    q.p(q.poly((x-ny*2.6-nx,y+nx*2.6-ny),(x+ny*2.6-nx,y-nx*2.6-ny),(x+nx*h,y+ny*h)),wg,-.04*(q.x-x)/3+.03,'n',.012)
# asa dobrada
wing=q.poly((70,66),(76,46),(91,35),(108,46),(114,60),(106,58),(101,66),(94,60),(88,70),(81,62))
q.p(wing,wg,-.03-.004*(q.y-50),'n',.012)
for p in((108,46),(114,60),(101,66),(88,70)): q.p(q.line([(91,36),p],1),dc,-.04)
q.p(q.line([(70,66),(76,46),(91,35),(114,60)],2),dc,.05,'n',.01);q.p(q.poly((89,36),(91,30),(93,36)),bel)
# cauda na frente
q.p(m,dc,-.075*sd+.02,'n',.014);scal(m,0,0,.03,4);q.p(m&(sd>.5),bel,-.08,'h',.01)
q.p(q.poly((35,90),(24,84),(26,89),(22,94),(32,92)),wg,0,'n',.01)
for t in((112,72),(119,80),(110,79),(98,80),(86,81)): pass
# pata dianteira
m,sd,_=q.tube([(66,70),(58,77),(50,80)],12,8);q.p(m,dc,-.06*sd+.02,'n',.012)
for i in range(3): q.p(q.ell(47+i*4,83,2.4,2),dc,.05-.02*i);q.px([(45+i*4,84),(45+i*4,85)],H('f0eadf'))
# pescoco e cabeca descansando a esquerda
m,sd,_=q.tube([(68,56),(56,52),(48,60),(42,68)],17,12);q.p(m,dc,-.08*sd+.03,'n',.013);scal(m,0,0,.03,4)
for x,y,a in((63,48,-1.4),(56,46,-1.7),(50,50,-2.3)):
    nx,ny=cos(a),sin(a);q.p(q.poly((x-ny*2.3-nx,y+nx*2.3-ny),(x+ny*2.3-nx,y-nx*2.3-ny),(x+nx*5,y+ny*5)),wg,.02)
# chifres
for x0,y0,x1,y1,x2,y2,d in((44,64,50,58,54,49,-.08),(38,62,42,54,46,45,0)):
    m=q.tube([(x0,y0),(x1,y1),(x2,y2)],4.5,1.2)[0];q.p(m,bel,d+.0*q.x,'n',.012)
hd=q.ell(38,70,12,9.5)|q.ell(25,74,11,6.8)|q.poly((25,67),(37,61),(40,80),(24,80))
q.p(hd,dc,.13*(-(q.x-33)/20*.25-(q.y-71)/9*.5)+.05,'n',.012)
q.p(hd&(q.y>=77),bel,-.05,'h',.01);q.p(q.line([(16,76),(24,78),(36,77),(42,74)]),dc,-.16,'n',0)
q.p(q.line([(33,69),(36,71),(39,71),(42,69)]),H('1f3a34'));q.px([(35,72),(38,73),(41,71)],H('1f3a34'))
q.p(q.line([(33,65),(41,64)],2),dc,.13)
q.p(q.ell(18,70.5,1.6,1),H('1f3a34'));q.p(q.ell(44,75,3,2),H('e58a7a'),0,'n',.01,.5)
q.p(q.ell(48,68,5,3)&~q.ell(48,70,4,2.4),wg);
# fumacinha em espiral / coracao
for x,y,s,o in((12,69,1.6,.75),(8,67,2,.55)): q.p(q.ell(x,y,s,s*.8),H('dfe4ef'),0,'m',.01,o)
# gatinho laranja dormindo no lombo
kx,ky=70,41
kc=C('block/orange_wool',60)
q.p(q.ell(kx,ky,8,4.5),kc,-.015*(q.y-ky),'n',.012)
for a in(-3,0,3): q.p(q.line([(kx+a,ky-4),(kx+a+1,ky-1)]),kc,-.12)
q.ball(kx-7,ky+0,3.8,3.4,kc,.08);q.px([(kx-10,ky-4),(kx-10,ky-3),(kx-9,ky-3),(kx-5,ky-4),(kx-5,ky-3),(kx-6,ky-3)],kc+[0,0,0]);q.px([(kx-9,ky),(kx-8,ky),(kx-6,ky),(kx-5,ky)],H('4a2410'));q.px([(kx-7,ky+1)],H('c9546a'));q.p(q.ell(kx-7,ky+2.2,1.7,1),WH)
q.p(q.tube([(kx+7,ky+1),(kx+9,ky+4),(kx+3,ky+5),(kx-2,ky+4)],2.6,2.2)[0],kc,-.05);
# ouro da frente
top=84+ -5*np.exp(-((q.x-6)/12)**2)+3*np.cos((q.x-60)/24)+ -3*np.exp(-((q.x-124)/12)**2)+3
pile(top,g0,.0,150,7)
# joias
def gem(x,y,c):
    q.p(q.poly((x-3,y),(x-1,y-3),(x+2,y-3),(x+4,y),(x,y+4)),c,-.05*(q.x-x)/3,'n',.01);q.p(q.rect(x-1,y-3,3,1),c,.15);q.p(q.line([(x-3,y),(x+4,y)]),c,.1);q.px([(x-1,y-2)],WH)
gem(8,87,RED);gem(70,91,C('block/light_blue_wool',50));gem(103,91,C('block/lime_wool',60));gem(120,85,C('block/purple_wool',50));gem(48,92,C('block/red_wool',70))
# coroa
x,y=86,86
q.p(q.rect(x,y+3,13,4),GO,-.03*(q.x-x-6)/6);q.p(q.poly((x,y+3),(x,y-2),(x+3,y+1),(x+6,y-4),(x+9,y+1),(x+12,y-2),(x+12,y+3)),GO,.03);q.px([(x+2,y+5),(x+10,y+5)],BL);q.p(q.rect(x+5,y+4,3,2),RED);q.px([(x,y-3),(x+6,y-5),(x+12,y-3)],RED)
for x,y in((16,82),(58,86),(112,87),(30,91),(122,92),(94,78),(6,66),(120,62)):
    q.px([(x,y)],H('ffffff'));q.px([(x-1,y),(x+1,y),(x,y-1),(x,y+1)],gb+[.02,0,-.03])
q.save('4x3_dragao_dormindo_no_tesouro')

# ---- cozinha com forno a lenha 128x96
q=Q(128,96,31)
wl=H('ecdcb8');FL=74
q.p(q.y<FL,wl,-.0008*q.y-.04*np.abs(q.x-60)/64,'m',.012)
# vigas
wood=C('block/oak_log',55);wd=C('block/oak_log',20);pl=C('block/oak_planks',85)
q.p(q.rect(0,0,128,7),wd,.02,'h',.018);q.p(q.rect(0,6,128,1),wd,-.06)
for x in(14,52,90,122): q.p(q.rect(x,3,6,7),wood,q.cyl(x,6,.06),'v',.016)
# rodape de azulejo
az=q.rect(0,46,128,28);q.p(az,H('e8e4da'),0,'n',.008)
ti=((q.x//6+q.y//6)%2==0);q.p(az&ti,H('bcd3de'),0,'n',.01);q.dark(az&((q.x%6==0)|((q.y-46)%6==0)),.035);q.p(q.rect(0,45,128,1),pl)
# chao de lajota
fl=q.y>=FL;q.p(fl,C('block/bricks',20),0,'h',.016)
for y in(FL+5,FL+12,FL+20): q.dark(q.y.astype(int)==y,.06)
for j,(a,b) in enumerate(((FL,FL+5),(FL+5,FL+12),(FL+12,FL+22))):
    for k in range(-14,15):
        x0=64+(k+.5*(j%2))*(9+j*3.2);x1=64+(k+.5*(j%2))*(11.5+j*3.2);q.dark(q.line([(x0,a),(x1,b)])&(q.y>=a)&(q.y<b),.05)
# janela com vista
q.p(q.rect(47,14,30,27),pl,-.03,'h',.014);v=q.rect(49,16,26,22);q.sky([(16,H('97bfd8')),(38,H('f2deca'))],v)
q.p(v&q.ell(56,22,4,2.2),WH);q.p(v&q.ell(60,21,3,2),WH)
q.p(v&(q.y>31+2.5*np.sin(q.x/6)),H('a3b169'),0,'h',.012);q.p(v&(q.y>34+1.5*np.sin(q.x/5+2)),H('73a237'),0,'h',.014)
q.p(q.rect(67,27,5,5),WH,-.05);q.p(q.poly((65,27),(69,23),(73,27)),RED);q.p(v&q.ell(54,31,3,3.4),C('block/azalea_leaves',40));
q.p(q.rect(61,16,2,22)|q.rect(49,26,26,1),pl,0);q.p(q.rect(45,38,34,3),pl,.05,'h',.012);q.dark(q.rect(45,41,34,1),.08)
# cortina
for x0,sg in((46,1),(66,-1)):
    m=q.poly((x0,13),(x0+11,13),(x0+(4 if sg>0 else 11),30),(x0+(0 if sg>0 else 7),30));q.p(m,C('block/red_wool',62),.03*np.sin(q.x*1.6),'v',.01);q.p(m&((q.x+q.y)%4==0)&(q.x%2==0),WH,-.05)
q.p(q.rect(43,12,38,1),wd)
# torta esfriando na janela
q.p(q.rect(54,36,15,2),C('block/light_blue_wool',50));q.p(q.ell(61,35.5,7,3.4)&(q.y<37),H('d99a50'),-.02*(q.y-34),'n',.014);
for x in(57,60,63,66): q.p(q.line([(x,33),(x-2,36)]),H('b5512c'))
for x,ph in((58,0),(64,2)):
    for i in range(9): q.px([(x+round(1.4*sin(i*.8+ph)),31-i)],mix(q.l[31-i,x],WH,.65-.05*i))
# forno a lenha (esquerda)
bk=C('block/bricks',28)
def bricks(m,c,x0,y0,dl=0):
    q.p(m,c,dl,'n',.012);row=((q.y-y0)//3).astype(int);jj=((q.y-y0)%3==2)|((q.x-x0+(row%2)*3)%6==5);rr=np.random.default_rng(4).normal(0,.028,(60,40));
    q.l[...,0]+=np.where(m&~jj,rr[np.clip(row,0,59),np.clip(((q.x-x0+(row%2)*3)//6).astype(int),0,39)],0);q.p(m&jj,H('cdb9a0'),dl-.06,'n',.01)
hood=q.poly((12,7),(30,7),(41,34),(2,34));bricks(hood,bk,0,7,.0);q.dark(hood&(q.x>34-(34-q.y)*.35),.05)
bricks(q.rect(2,34,40,44),bk,2,34);q.p(q.rect(0,33,44,3),pl,.02,'h',.014);q.dark(q.rect(2,36,40,1),.08)
# arco
ar=(q.ell(22,55,14,14)|q.rect(8,55,29,12))&(q.y<67);q.p(q.ell(22,55,16.5,16.5)&(q.y<56)|q.rect(6,55,33,12),C('block/stone_bricks',60),.0,'n',.02);
an=np.arctan2(q.y-55,q.x-22);q.dark((q.ell(22,55,16.5,16.5)&~q.ell(22,55,14,14)&(q.y<56))&(((an*8).astype(int)-((an+.07)*8).astype(int))!=0),.1)
q.p(ar,H('3a1a10'),0,'m',.02);q.glow(22,64,17,C('block/fire_0',10),.75,1,None,ar)
for x,w,h,c in((22,8,15,5),(15,4,9,5),(29,4,10,5),(22,5.5,10.5,45),(16,2.6,5.5,45),(28,2.6,6,45),(22,3,6,97)):
    t=np.clip((65-q.y)/h,0,1);m=ar&(np.abs(q.x-x-1.2*np.sin(q.y/2.2)*t)<w*(1-t)**.7)&(q.y<=65)&(q.y>65-h);q.p(m,C('block/fire_0',c),0,'n',.012)
for x0,x1,y in((11,27,65),(17,34,64)): q.p(q.rect(x0,y,x1-x0,2),C('block/oak_log',35),0,'h',.02);q.px([(x1-1,y),(x1-1,y+1)],pl)
q.p(q.rect(2,67,42,3),C('block/stone_bricks',70),0,'h',.014);q.dark(q.rect(2,70,42,1),.1)
# lenha embaixo
q.p(q.rect(8,71,29,8),H('2c1a10'))
for j in range(2):
    for i in range(6+j): 
        x=11+i*4.6-j*2;y=76.5-j*3.8;q.p(q.ell(x,y,2.2,2),wood,.05);q.p(q.ell(x,y,1.2,1.1),pl,.08)
q.glow(22,72,46,C('block/fire_0',70),.2,1.2)
# prateleira do forno: potes
for x,c in((4,BL),(11,WH),(33,C('block/green_wool',60))):
    q.p(q.rect(x,26,6,7),c,q.cyl(x,6,.1));q.p(q.rect(x,25,6,1),c,-.1);q.px([(x+1,28)],WH+[0,0,0])
q.p(q.rect(19,24,1,9)|q.rect(24,24,1,9),wd);q.p(q.ell(22,27,5,4.6),C('block/copper_block',50),.0);q.ball(22,27,4.6,4.2,C('block/copper_block',70),.12);q.p(q.ell(22,27,3.4,3),H('f0eadf'));q.p(q.line([(22,27),(22,25)])|q.line([(22,27),(24,27)]),H('2a1a10'))
# prateleiras direita
def shelf(x,y,w): q.p(q.rect(x,y,w,2),pl,0,'h',.014);q.dark(q.rect(x,y+2,w,1),.09);q.p(q.rect(x+3,y+2,2,3)|q.rect(x+w-5,y+2,2,3),wood)
shelf(86,21,38);shelf(86,36,38)
for i,(c,w,h) in enumerate(((RED,6,7),(C('block/yellow_wool',50),6,8),(C('block/green_wool',50),6,6),(C('block/orange_wool',55),6,8),(C('block/purple_wool',45),6,7))):
    x=88+i*7;q.p(q.rect(x,21-h,w,h),c,q.cyl(x,w,.09),'n',.012);q.p(q.rect(x,21-h,w,1),H('d8f1f3'),-.05);q.p(q.rect(x+1,20-h,w-2,1),wood,.05);q.p(q.rect(x+1,21-h+3,w-2,2),H('f0eadf'));q.p(q.rect(x,21-h+1,1,h-2),WH,0,'n',0,.35)
for i in range(4):
    x=91+i*7.5;q.p(q.ell(x,31.5,4,4),(WH,C('block/light_blue_wool',70))[i%2],-.05);q.p(q.ell(x,31.5,2.4,2.4),(BL,WH)[i%2],0);
q.p(q.rect(118,28,5,8),C('block/orange_terracotta',55),q.cyl(118,5,.1))
# panelas penduradas
q.p(q.rect(86,44,38,1),H('3a3a3a'))
for x,r0,c in((91,4,C('block/copper_block',50)),(101,5,C('block/iron_block',5)),(112,4,C('block/copper_block',50)),(120,3,C('block/iron_block',5))):
    q.p(q.rect(x,45,1,7),c,-.12);q.ball(x,52+r0-1,r0,r0,c,.14);q.p(q.ell(x,52+r0-1,r0-1.6,r0-1.6),c,-.08)
# alho e ervas penduradas da viga
for x,c in((82,C('block/azalea_leaves',50)),):
    q.p(q.rect(x,7,1,4),wood);[q.p(q.line([(x,11),(x+d,20-abs(d))]),c,.03*d) for d in(-3,-2,-1,0,1,2,3)]
for i in range(5): q.ball(38+ (i%2)*2,11+i*3,2,1.9,WH,.1) if i<4 else None
q.p(q.rect(39,7,1,4),wood)
# mesa
q.p(q.rect(61,84,3,11)|q.rect(118,84,3,11),wood,-.05,'v');
q.p(q.poly((60,66),(118,66),(124,76),(54,76)),pl,.03,'h',.018);q.p(q.rect(54,76,71,3),wood,.02,'h',.014);q.p(q.rect(57,79,65,5),wood,-.05,'h',.014);q.p(q.rect(58,84,4,11)|q.rect(116,84,4,11),wood,-.03,'v',.014)
q.dark(q.poly((58,90),(122,90),(125,95),(54,95)),.05)
# pano xadrez
m=q.poly((80,66),(104,66),(108,76),(77,76))|q.rect(77,76,32,5);q.p(m,WH,-.01);q.p(m&(((q.x//3)%2==0)|((q.y//3)%2==0)),RED,0,'n',.01,.45);q.dark(m&(q.y>=76),.05)
# paes, farinha, ovos, rolo
bc=H('c9853f')
for x,y,rx in((86,68,6.5),(97,70,7.5)):
    q.ball(x,y,rx,4,bc,.14,'n',.014)
    for d in(-3,0,3): q.p(q.line([(x+d-1,y-2),(x+d+1,y)]),H('f0cf94'))
q.ball(113,67,4.5,4,C('block/light_blue_wool',45),.1);q.p(q.ell(113,64,4.5,1.4),H('f6efe0'));
for x in(111,113,115): q.p(q.ell(x,63.5,1.3,1.6),H('f0d9bd'))
q.p(q.poly((63,70),(76,70),(77,74),(61,74)),H('f3ead6'),0,'n',.01);q.ball(69,70,5,2.8,H('f0d9a8'),.08)
q.p(q.line([(58,73),(68,75)],2),C('block/birch_planks',85));q.px([(56,72),(57,72),(70,75),(71,75)],RED)
# vovo galinha? -> avo de coque com avental
x=70
q.p(q.poly((63,67),(64,53),(68,50),(75,50),(79,53),(80,67)),C('block/purple_wool',20),q.cyl(63,18,.08),'v',.014)
q.p(q.poly((67,67),(68,55),(75,55),(76,67)),WH,-.02,'v',.01);q.p(q.rect(67,50,2,6)|q.rect(74,50,2,6),WH,-.03)
q.p(q.line([(64,55),(62,62),(66,68)],3),C('block/purple_wool',30),-.02);q.p(q.line([(79,55),(80,62),(74,68)],3),C('block/purple_wool',30),-.05);q.p(q.rect(65,67,3,2)|q.rect(72,67,3,2),H('d8a179'))
q.ball(71.5,44,5.8,5.8,H('e0ad86'),.07);hr=H('dcdcdc');q.p(q.ell(71.5,42,6.4,5.4)&~(q.ell(71.5,45.5,4.9,4.6)),hr,-.02,'n',.015);q.ball(71.5,35.6,3,2.8,hr,.1)
q.art(66,43,['.ggg..ggg.','gwwgggwwwg','gwkg..gkwg','.ggg..ggg.'],{'g':C('block/gold_block',5),'w':H('f6fbff'),'k':H('2a1a10')})
q.px([(70,48),(71,49),(72,49),(73,48)],H('9a3f30'));q.px([(67,47),(76,47)],H('e58a7a'));q.px([(71,46),(72,46)],H('c98f6a'))
# gato no tapete em frente ao forno
rg=q.ell(27,88,20,5.5);q.p(rg,BL,0,'h',.012);q.p(rg&~q.ell(27,88,17,4.2)&q.ell(27,88,18.5,4.9),WH);q.p(q.ell(27,88,10,2.4)&~q.ell(27,88,8.5,1.7),WH)
gc=H('6f6f6f');q.ball(28,84.5,8,4.6,gc,.1);[q.p(q.line([(28+d,80.5),(29+d,84)]),gc,-.12) for d in(-2,1,4)]
q.ball(20,83,4,3.6,gc,.09);q.px([(17,79),(17,80),(18,80),(22,80),(23,80),(23,79)],gc);q.px([(18,83),(19,83),(21,83),(22,83)],H('2a2a2a'));q.px([(20,84)],H('e58a7a'));q.p(q.tube([(35,86),(33,90),(25,89)],2.4,2)[0],gc,-.05)
q.save('4x3_cozinha_com_forno_a_lenha')
