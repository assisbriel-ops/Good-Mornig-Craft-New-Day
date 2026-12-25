from eng import *
# ---- mergulhador e o polvo 96x128
q=Q(96,128,3)
S='P/3x4_farol_na_rocha'
W=C('block/white_wool',90)
q.sky([(0,H('a9c8da')),(17,H('f2deca'))])
q.cloud(76,9,.8);q.cloud(24,6,.55)
deep=[(17,H('77aae8')),(30,H('558bd1')),(60,H('4464ab')),(95,H('3d5c98')),(128,H('2f4a80'))]
wm=q.y>=17+np.round(.8*np.sin(q.x/5))
q.sky(deep,wm,'h',.007)
# raios
for x0,x1,w,o in((18,2,7,.16),(34,24,9,.2),(58,64,8,.2),(76,98,9,.15)):
    m=q.poly((x0,18),(x0+w,18),(x1+w*2.1,104),(x1,104))
    q.p(m&wm,H('97bfd8'),0,'h',.004,o*np.clip(1-(q.y-18)/88,0,1))
q.px([(x,18+(x%7==0)) for x in range(2,94) if (x//4)%3],H('d8f1f3'))
# barco
hull=q.poly((29,12),(65,12),(60,21),(34,21))
q.p(hull,C('block/red_wool',50),-.01*(q.y-12),'h',.012);q.p(hull&(q.y<14),W,0,'h',.006);q.p(hull&(q.y>=18),C('block/oak_log',50),-.02*(q.y-18),'h',.012)
q.p(q.rect(52,6,9,6),C('block/birch_planks',70),0,'h',.012);q.p(q.rect(51,5,11,1),C('block/red_wool',60),0);q.p(q.rect(54,8,2,2),H('5a84a0'));q.p(q.rect(58,8,2,2),H('5a84a0'))
q.p(q.rect(41,3,1,9),C('block/oak_log',40));q.p(q.poly((42,3),(47,5),(42,6)),C('block/yellow_wool',60))
# areia e pedras ao fundo
far=q.y>96+3*np.sin(q.x/9+1)+2*np.sin(q.x/4)
q.p(far&(q.y>90),H('3d5c98'),-.03,'m',.01)
for x,y,rx,ry in((8,100,12,16),(22,106,9,10),(90,96,10,20)):
    m=q.ell(x,y,rx,ry);q.p(m,H('3c4560'),q.sph(m,x,y,rx,ry,.1),'m',.014)
sand=q.y>110+2*np.sin(q.x/11+.6)
q.p(sand,mix(C('block/sand',50),H('5c7098'),.18),-.03-.006*(q.y-112),'h',.012)
for i in range(9):
    x=q.r.integers(4,88);y=q.r.integers(114,124);q.dark(q.rect(x,y,q.r.integers(4,9),1),.03)
mk=q.ell(40,113,24,10.5)&(q.y>102);q.p(mk,H('66748f'),q.sph(mk,40,113,24,10.5,.12),'m',.016);q.dark(q.line([(28,108),(36,111),(40,117)]),.05);q.dark(q.line([(50,107),(54,112)]),.05);q.p(q.ell(27,106,3,1.2)|q.ell(52,105,3,1),C('block/moss_block',30),-.04)
# corais e algas
def coral(x,y,h,c,sd):
    r=np.random.default_rng(sd)
    def br(x,y,a,l,w):
        x2=x+np.sin(a)*l;y2=y-np.cos(a)*l
        m=q.line([(x,y),(x2,y2)],w);q.p(m,c,.05*np.clip((y-q.y)/h,0,1)+.0,'n',.012);q.rim(m,1,0,.035)
        if w>1:
            for d in(-.55,.5):br(x2,y2,a+d*r.uniform(.7,1.2),l*.72,w-1)
    br(x,y,r.uniform(-.1,.1),h*.42,3)
coral(9,116,24,C('block/red_wool',68),2);coral(88,112,20,C('block/orange_wool',60),5);coral(22,121,13,C('block/pink_wool',45),9)
for x,h,ph in((2,34,0),(17,26,1),(93,42,2),(79,18,3)):
    pts=[(x+2.2*np.sin(i/2.1+ph),118-i*h/9) for i in range(10)]
    m,sd,_=q.tube(pts,3,1.4);q.p(m,C('block/green_wool',45),.04*(118-q.y)/h-.03*sd,'v',.012)
    for i in range(1,9):
        px,py=pts[i];sg=1 if i%2 else -1;mm=q.line([(px,py),(px+sg*3,py-2)],1);q.p(mm,C('block/green_wool',70),0)
# mangueira
hose=q.tube([(46,21),(45,30),(50,40),(41,48),(40,53)],1.6,1.6)[0];q.p(hose,C('block/orange_wool',75),0,'n',.01)
# mergulhador
cv=C('block/birch_planks',62);cop=C('block/copper_block',45,0,.8);cop2=C('block/gold_block',40);dk=C('block/spruce_planks',30)
# pernas
for x0,x1,xf in((35,33,30),(43,45,46)):
    m,sd,_=q.tube([(x0,82),(x1,90),(x1-(1 if x0<40 else -1),98)],9,7);q.p(m,cv,-.07*((q.x-x1)/5)-.03-(x0>40)*.02,'v',.012)
    x1+=(-1 if x0<40 else 3);b=q.poly((x1-5,97),(x1+4,97),(x1+5,103),(x1-6,103));q.p(b,C('block/gray_wool',30),-.02*(q.y-99),'h',.012);q.rim(b,0,1,.08);q.dark(q.rect(x1-6,103,12,1),.08)
# tronco
t=q.poly((31,66),(49,66),(50,84),(30,84));q.p(t,cv,q.cyl(30,21,.13),'v',.012)
q.dark(q.line([(36,72),(33,77)]),.05);q.dark(q.line([(45,71),(47,78)]),.05)
q.p(q.rect(30,79,21,3),dk,q.cyl(30,21,.08),'h',.01);q.p(q.rect(38,78,5,5),cop2,0);q.p(q.rect(39,79,3,3),C('block/gold_block',5),-.05)
# braco esq com lampiao
m,sd,_=q.tube([(32,69),(25,74),(20,80)],8,6);q.p(m,cv,-.05*sd-.02,'v',.012)
q.ball(19,82,3.2,3,C('block/gray_wool',40),.1)
# lampiao
q.glow(17,92,20,C('block/glowstone',80),.5,1.5)
q.p(q.rect(16,85,2,3),dk);q.p(q.rect(13,88,8,2),cop,.02);q.p(q.rect(14,90,6,7),C('block/glowstone',96),-.03*abs(q.x-16.5));q.p(q.rect(13,97,8,2),cop,-.04);q.p(q.rect(13,90,1,7),cop,-.06);q.p(q.rect(20,90,1,7),cop,-.06)
# gola e capacete
q.p(q.poly((31,64),(49,64),(52,70),(28,70)),cop,q.cyl(28,25,.14),'n',.012)
for x in(31,37,43,49): q.px([(x,68)],C('block/gold_block',95))
q.ball(40,55,11.5,11,cop,.17,'n',.012)
q.p(q.rect(37,43,7,2),cop2,0);q.p(q.rect(38,42,5,1),cop2,-.08)
q.ball(43,56,7,7,cop2,.12);gl=q.ell(43,56,5.2,5.2);q.p(gl,H('2f4a68'),0,'n',.005)
# rosto na escotilha
sk=H('d8a179');f=q.ell(43,57.4,3.8,3.9);q.p(f,sk,-.02*(q.y-56));q.p(gl&q.rect(38,51,11,3)&~q.rect(38,54,11,1),C('block/red_wool',45));q.px([(42,57),(46,57)],H('2a1a10'));q.px([(43,60),(44,60),(45,60)],H('8a4a38'));q.px([(41,58),(47,58)],H('d8846c'))
q.px([(39,53),(40,52),(39,54)],H('e8f4fa'))
m=q.ell(30,56,2,4);q.p(m,cop2,-.04);
# polvo
oc=C('block/purple_wool',50);oc2=C('block/purple_wool',90);oc=mix(H('c9546a'),C('block/pink_wool',30),.35)
def tent(pts,w0,w1,dl=0,suck=1):
    m,sd,o=q.tube(pts,w0,w1);q.p(m,oc,dl-.075*sd-.01,'n',.012)
    if suck:
        k=(m&(sd>.45));q.p(k,C('block/pink_wool',80),dl-.04,'n',.01)
        for i in range(8,len(o)-8,9):
            pass
    return m
tent([(76,96),(87,101),(91,110),(86,117),(82,113)],8,2.5,-.07)
tent([(66,97),(60,106),(52,108),(48,114),(53,118)],8,2.2,-.06)
tent([(74,99),(77,110),(73,120),(80,124),(85,121)],8,2.2,-.02)
tent([(68,99),(66,111),(60,120),(66,125),(70,121)],8.5,2.4,0)
# cabeca
m=q.ell(72,78,13.5,15)|q.ell(71,92,11.5,9)
q.p(m,oc,.16*(-(q.x-72)/14*.45-(q.y-80)/16*.55)-.05*((q.x-72)/14)**2+.03,'n',.012)
for x,y,r in((78,70,1.6),(80,75,1),(74,66,1),(82,80,1.4),(66,68,.9)): q.p(q.ell(x,y,r),oc,-.07)
q.p(q.ell(66,71,2.2,3.4),oc,.13,'n',.008)
# olhos calmos
for x in(65,76):
    q.p(q.ell(x,87,3.1,3.1),C('block/white_wool',85),-.02);q.p(q.ell(x-.8,87.6,1.9,2.2),H('2a2230'));q.px([(x-1,86)],W);q.p(q.rect(x-3,84,7,1),oc,-.1)
for x in(61,80): q.p(q.rect(x-1,92,3,2),C('block/red_wool',85),.03,'n',.01,.6)
q.px([(68,93),(69,94),(70,94),(71,94),(72,93)],H('6b2434'))
# chapeuzinho de marinheiro
# braco do mergulhador dando a mao e tentaculo com perola
m,sd,_=q.tube([(48,69),(54,74),(57,80)],8,6);q.p(m,cv,-.05*sd-.02,'v',.012)
tent([(64,97),(58,97),(53,92),(55,86),(59,83)],7,3.2,.03)
q.ball(58,81,3.2,3,C('block/gray_wool',40),.1)
# concha com perola oferecida
tent([(79,96),(88,94),(91,85),(88,78),(85,77)],7,2.6,.02)
q.glow(85,72,9,W,.4)
q.ball(85,72,3,3,W,.1)
# bolhas
for x,y,r in((52,44,2),(55,37,1.5),(52,31,1),(56,27,1),(60,50,1),(12,60,1.6),(15,53,1),(11,47,1)):
    x=int(x);y=int(y);m=q.ell(x,y,r+.8);i=q.ell(x,y,max(r-.3,.9));q.p(m&~i,H('b9dcef'),0,'n',0,.75);q.px([(int(x-r*.4),int(y-r*.4))],H('eef9fd'))
# cardume
for x,y in((70,36),(79,41),(69,46),(80,51),(86,34),(60,41)):
    c=C('block/gold_block',45);q.art(x,y,['..oo..d','oooood.','ewwoodd','..ww..d'],{'o':c,'w':c+[.07,-.0,-.03],'d':C('block/orange_wool',60),'e':H('3a2a18')})
# estrela e bau meio enterrado
q.art(33,119,['...o...','..ooo..','ooooooo','.ooooo.','.oo.oo.'],{'o':C('block/orange_wool',70)})
q.save('3x4_mergulhador_e_o_polvo')

# ---- arvore de natal na praca
q=Q(96,128,5)
q.sky([(0,H('2c3a66')),(35,H('4a5a8c')),(62,H('8d86a8')),(85,H('d8a99a'))],None,'m',.009)
for i in range(40):
    x,y=q.r.integers(3,93),q.r.integers(3,45);q.l[y,x,0]+=q.r.uniform(.12,.4)
sn=C('block/snow',70);snb=mix(sn,H('8fa6cf'),.4)
glw=C('block/glowstone',88)
def house(x,w,top,rh,wall,roof,base=92,wins=(),door=None,dl=-.1,gab=True):
    q.p(q.rect(x,top,w,base-top),wall,dl-.06*(q.x-x)/w,'h',.012)
    if gab:
        r=q.poly((x-2,top),(x+w/2,top-rh),(x+w+1,top));q.p(r,roof,dl,'h',.014)
        sm=r&(~sh(r,0,3));q.p(sm,snb,.02,'n',.008)
    else:
        r=q.poly((x-2,top),(x+3,top-rh),(x+w-4,top-rh),(x+w+1,top));q.p(r,roof,dl,'h',.014);sm=r&(~sh(r,0,4)|((q.y<top-rh+4+(q.x%5)//2)));q.p(sm,snb,.02,'n',.008)
    q.p(q.rect(x-2,top,w+4,1),snb,.03)
    for a,b,c,d in wins:
        q.p(q.rect(x+a-1,top+b-1,c+2,d+2),C('block/dark_oak_planks',60));q.p(q.rect(x+a,top+b,c,d),glw,-.03*(q.y-top-b)/d*3+.02,'n',.02)
        q.p(q.rect(x+a+c//2,top+b,1,d),C('block/dark_oak_planks',70));q.p(q.rect(x+a,top+b+d//2,c,1),C('block/dark_oak_planks',70));q.p(q.rect(x+a-1,top+b+d+1,c+2,1),snb,.03)
        q.glow(x+a+c/2,top+b+d/2,8,glw,.22)
    if door:
        a,wd,h=door;q.p(q.rect(x+a-1,base-h-1,wd+2,h+1),C('block/snow',10),-.15);q.p(q.rect(x+a,base-h,wd,h),C('block/green_wool',35),-.06,'v',.012);q.px([(x+a+wd-2,base-h//2)],C('block/gold_block',60))
        q.p(q.ell(x+a+(wd-1)/2,base-h+3,2,2)&~q.ell(x+a+(wd-1)/2,base-h+3,.8),C('block/green_wool',80));q.px([(x+a+wd//2,base-h+5)],C('block/red_wool',70))
# torre da igreja ao longe
q.p(q.rect(28,42,10,40),H('7a7896'),-.04,'h',.01);q.p(q.poly((26,42),(33,24),(39,42)),H('5c6488'),0,'h',.01);q.p(q.poly((31,30),(33,24),(35,30)),snb,-.05);q.p(q.ell(33,49,3),glw,-.02);q.px([(33,47),(33,48),(33,49),(34,49)],H('3a2a18'))
# neve no chao
house(-3,25,56,17,C('block/bricks',30),C('block/gray_wool',30),94,((5,6,5,7),(15,6,5,7),(5,21,5,8)),(14,7,14))
house(24,18,64,13,C('block/yellow_terracotta',50),C('block/red_wool',20),94,((3,6,4,6),(11,6,4,6)),None,-.12)
house(56,18,62,14,C('block/light_blue_terracotta',50),C('block/brown_wool',20),94,((3,6,4,6),(11,6,4,6)),None,-.12)
house(74,26,52,18,C('block/birch_planks',50),C('block/red_wool',25),94,((3,7,5,7),(13,7,5,7),(12,24,6,9)),(2,7,15))
# chamine e fumaca
q.p(q.rect(82,33,5,9),C('block/bricks',20),-.08,'h');q.p(q.rect(81,32,7,2),snb,.03)
for i in range(7): q.p(q.ell(85+1.2*i,29-3.2*i,2+.45*i,1.6+.35*i),H('b9b4c8'),0,'m',.01,.5-.05*i)
gr=q.y>91+1.3*np.sin(q.x/13)
q.p(gr,sn,-.05-.0*(q.y),'m',.008)
q.p(gr,H('8fa6cf'),0,'h',.004,np.clip(.42-.007*(q.y-90)+.1*np.sin(q.x/9+q.y/5),0,1))
# sombra e brilho quente
q.glow(48,112,46,C('block/glowstone',80),.38,1.2,16,gr)
# caminho
# arvore
cx=48
q.p(q.rect(44,104,8,10),C('block/oak_log',35),q.cyl(44,8,.12),'v',.014)
gc=C('block/spruce_leaves',30);tiers=[(17,36,9),(28,51,14.5),(41,66,20),(55,83,26),(70,103,32.5)]
for a,b,w in tiers[::-1]:
    t=(q.y-a)/(b-a);ed=w*np.clip(t,0,1)**.85+1.6*np.sin(q.x*1.7+b)
    bot=b-2.5*((q.x-cx)/w)**2+1.6*np.abs(((q.x+b)%8)-4)/2-1.5
    m=(np.abs(q.x-cx)<ed)&(q.y>=a)&(q.y<=bot)
    q.p(m,gc,.06-.15*t-.05*(q.x-cx)/w,'v',.028)
    # ramos: tracos claros
    for i in range(int(w*2.4)):
        tt=q.r.uniform(.15,.95);y=a+tt*(b-a);x=cx+q.r.uniform(-1,1)*w*tt**.85*.9;s=1 if x>cx else -1
        q.p(q.line([(x,y),(x+s*2.5,y+1.6)])&m,gc,.12-.12*tt-.03*s,'n',.01)
    e=m&~sh(m,0,1);q.p(e&(q.r.random((128,96))<.5)&(np.abs(q.x-cx)>2),sn,-.03)
# cordao de luzes em curvas
cols=[C('block/glowstone',92),C('block/red_wool',85),C('block/light_blue_wool',80),C('block/gold_block',70),C('block/pink_wool',80)]
k=0
for y0,w in((31,6),(43,10),(56,14.5),(70,19.5),(85,25),(98,29)):
    pts=[(cx+u*w,y0+4.5*(1-u*u)-2) for u in np.linspace(-1,1,40)]
    q.p(q.line(pts),C('block/gold_block',30),-.02)
    n=max(3,int(w/3.4))
    for u in np.linspace(-.88,.88,n):
        x=cx+u*w;y=y0+4.5*(1-u*u)-2;c=cols[k%5];k+=1
        q.glow(x,y+1,5.5,c,.5);q.p(q.rect(round(x),round(y)+1,2,2),c,.03);q.px([(round(x),round(y)+1)],c+[.09,0,0])
for x,y,c in((44,48,0),(55,62,1),(38,64,2),(47,76,3),(62,78,0),(33,80,1),(56,93,2),(40,93,0),(70,97,3),(26,97,1)):
    c=(C('block/red_wool',55),C('block/gold_block',50),C('block/light_blue_wool',50),C('block/white_wool',60))[c]
    q.ball(x,y,2.3,2.3,c,.14);q.px([(x-1,y-1)],c+[.18,0,0])
q.glow(48,14,17,C('block/glowstone',90),.65)
st=C('block/gold_block',85);q.art(42,7,['......o......','......o......','.....ooo.....','.....oOo.....','ooooooOoooooo','..oooOOOooo..','....ooOoo....','....ooooo....','...ooo.ooo...','...oo...oo...'],{'o':st,'O':st+[.06,0,0]})
# presentes
def gift(x,y,w,h,c,f):
    q.p(q.rect(x,y,w,h),c,-.05*(q.x-x)/w,'n',.01);q.p(q.rect(x-1,y,w+2,2),c,.04);q.p(q.rect(x+w//2-1,y,2,h),f);q.px([(x+w//2-2,y-1),(x+w//2+1,y-1),(x+w//2-3,y-2),(x+w//2+2,y-2),(x+w//2-1,y-1),(x+w//2,y-1)],f);q.p(q.rect(x-1,y+h,w+2,1),H('6f7ea6'),0,'n',0,.6)
gift(66,107,8,6,C('block/red_wool',50),C('block/gold_block',60));gift(56,103,11,10,C('block/light_blue_wool',45),C('block/white_wool',70));gift(51,109,7,6,C('block/green_wool',75),C('block/red_wool',60));gift(39,109,8,5,C('block/yellow_wool',65),C('block/red_wool',50))
# boneco de neve
def sball(x,y,r): q.ball(x,y,r,r*.95,sn,.1)
q.p(q.ell(80,122,10,2),H('6f7ea6'),0,'n',0,.5)
sball(80,115,7.5);sball(80,104.5,5.6);sball(80,96.5,4.4)
q.p(q.rect(76,99,9,2),C('block/red_wool',50),0);q.p(q.rect(83,100,2,6),C('block/red_wool',40),0)
q.px([(78,95),(82,95),(80,104),(80,107),(80,113)],H('2c2c2c'));q.p(q.rect(79,97,4,1),C('block/orange_wool',60));
q.p(q.rect(75,92,11,1),H('2c2c2c'));q.p(q.rect(77,86,7,6),H('333333'),q.cyl(77,7,.08));q.p(q.rect(77,90,7,1),C('block/red_wool',50))
q.p(q.line([(73,104),(68,99)]),C('block/oak_log',30));q.p(q.line([(86,104),(91,100)]),C('block/oak_log',30));q.px([(68,101),(70,99),(91,102)],C('block/oak_log',30))
# crianca de costas + cachorro caramelo
q.p(q.ell(19,124,9,1.6),H('6f7ea6'),0,'n',0,.55);q.p(q.ell(32,124,7,1.4),H('6f7ea6'),0,'n',0,.5)
q.p(q.rect(15,117,3,6),H('3f4a72'),0,'v');q.p(q.rect(20,117,3,6),H('3f4a72'),-.02,'v');q.p(q.rect(14,122,4,2),H('4f2f16'));q.p(q.rect(20,122,4,2),H('4f2f16'))
c=C('block/yellow_wool',50);m=q.poly((14,105),(23,105),(25,118),(12,118));q.p(m,c,-.05*(q.x-18)/6,'v',.014);q.dark(q.rect(12,117,14,1),.06)
q.p(q.line([(13,107),(10,114)],3),c,-.02);q.p(q.line([(24,107),(28,112)],3),c,-.05);q.p(q.rect(9,114,2,2),C('block/red_wool',50));q.p(q.rect(28,112,2,2),C('block/red_wool',50))
q.ball(18.5,100,4.4,4.4,H('d8a179'),.08);q.p((q.ell(18.5,99,5,5)&(q.y<101)),C('block/red_wool',50),-.03*(q.x-18)/5,'h',.014);q.p(q.rect(14,100,10,2),C('block/white_wool',60),0);q.ball(18.5,93.4,2,2,C('block/white_wool',70),.08);q.p(q.rect(14,104,10,2),C('block/white_wool',40),0);q.p(q.rect(21,105,2,7),C('block/white_wool',35))
d=H('b5703f');m=q.ell(32,117,3.6,5.5);q.p(m,d,-.05*(q.x-32)/4,'v',.016);q.ball(32,109,3.5,3.2,d,.08);q.p(q.rect(28,107,2,5),d,-.09);q.p(q.rect(35,107,2,5),d,-.09);q.p(q.rect(29,112,7,1),C('block/red_wool',55));q.p(q.line([(35,121),(39,118),(39,115)],2),d,.02);q.p(q.rect(29,121,3,3),d,.04);q.p(q.rect(33,121,3,3),d,.0)
# pegadas
for x,y in((40,121),(45,119),(51,122),(56,120),(62,122),(8,120),(5,117)): q.p(q.rect(x,y,2,1),H('8fa6cf'),-.03,'n',0,.7)
# flocos
for i in range(75):
    x,y=q.r.integers(2,93),q.r.integers(2,125);q.l[y,x]=mix(q.l[y,x],sn,.8);
    if i%5==0: q.l[y,x+1]=mix(q.l[y,x+1],sn,.8)
q.save('3x4_arvore_de_natal_na_praca')
