# 2x2 "Capivara na fonte termal": neve caindo, água quente soltando vapor, yuzu na cabeça e um passarinho de carona.
# Cores: neve, pedra, bambu, prismarinho, abóbora e tábuas da GM; pelo no tronco de pinheiro e no carvalho.
from base27 import *
t=Tela(64,64,41); X,Y=t.xx,t.yy; r=np.random.default_rng(6)
def abre(c,a=.14,n=7,k=1.):
    m=(H(c) if isinstance(c,str) else c.mean(0)).copy(); m[1:]*=k; o=np.repeat(m[None],n,0); s=np.linspace(-1,1,n); o[:,0]+=a*s; o[:,2]+=.012*s; return o
PEL=abre('#94683F',.17); PED=abre('#7D858C',.16); NEV=abre('#DCE6EE',.09); MAD=abre(ramp('block/spruce_planks'),.15); PIN=abre('#4A6A50',.15); BAM=abre(ramp('block/bamboo_block'),.14); LAR=abre(ramp('block/orange_wool'),.14); VM=abre(ramp('block/red_wool'),.14,k=.9); BRA=ramp('block/white_wool')
def R(x0,y0,x1,y1): return (X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)
# tarde de neve
t.lab[:]=t.rampa_campo(['#A9BFCF','#C6D3DC','#EBDDD2','#F3E1CF'],Y/30)
for x in range(-2,68,5):
    h=r.uniform(8,15); b=27; 
    m=t.poly([(x,b-h),(x+4.5,b),(x-4.5,b)]); t.pintar(m,H('#A8BBC4'),.75)
def pinheiro(x,b,h,w,z):
    t.pintar(R(int(x),b-2,int(x)+2,b+2),P(MAD,.3))
    for k in range(5):
        y0=b-h+k*h/5.6; ww=w*(k+1.6)/6.2; m=t.poly([(x+.5,y0),(x+ww,y0+h/3.3),(x-ww+1,y0+h/3.3)]); t.pintar(m,mixn(P(PIN,.62-.02*(X-x)-.10*((Y-y0)/(h/3.3))),z)); t.pintar(m&(Y<y0+h/3.3-1.5-.8*np.sin(X*2.1+k))&(Y>y0+h/3.3-4)&(np.abs(X-x)<ww*.9),mixn(P(NEV,.85-.012*(X-x)),z*.5))
def mixn(c,h): return c*(1-h)+H('#D5DEE4')*h
pinheiro(8,30,25,9,.12); pinheiro(55,30,27,10,.08); pinheiro(22,28,14,5,.4); pinheiro(42,28,13,5,.42)
# barranco nevado
e=25+1.6*np.sin(X/8+1); t.pintar(Y>e,P(NEV,.92-.5*np.clip((Y-e)/12,0,1)))
# água
AGT=lambda f:t.rampa_campo(['#BFE0DC','#8FC6C6','#66A6AE','#4C8898'],f)
ag=t.elip(32,50,36,17.5); 
def pedra(cx,cy,w,h,nev=True):
    t.pintar(t.elip(cx+.6,cy+h*.5,w*1.05,h*.8),P(PED,0),.5)
    m=t.elip(cx,cy,w,h); t.pintar(m,P(PED,.62-.30*(X-cx)/w-.38*(Y-cy)/h+.05*np.sin(X*1.7+Y)))
    if nev: t.pintar(m&(Y<cy-h*.25+.6*np.sin(X*1.3)),P(NEV,.95-.03*(X-cx)))
for a in [(6,34,6,4.5),(16,32,5.5,4),(27,31.5,6,3.8),(39,31.5,6,3.8),(50,32,6,4.2),(60,35,6,5)]: pedra(*a)
t.pintar(ag&(Y>34),AGT(np.clip((Y-34)/28,0,1)))
t.pintar(ag&(Y>=34)&(Y<36),H('#E9F5F0'),.45)
# bica de bambu com lanterninha
t.pintar(t.linha([(63,28),(56,31)],3),P(BAM,.62)); t.pintar(t.linha([(63,27),(56,30)],1),P(BAM,.95)); t.pintar(R(60,28,61,32),P(BAM,.12)); t.pintar(R(55,30,56,33),P(BAM,.15))
for x,a in ((54,.95),(55,.75)): t.pintar(R(x,32,x+1,44),H('#E9F5F0'),a)
for q in (2.5,4.8): t.pintar((np.abs(np.hypot((X+.5-55)/1.8,Y+.5-44)-q*.55)<.45),H('#E9F5F0'),.75)
# ---- capivara, de três quartos, olhando para a esquerda ----
SH=t.suave(t.elip(30,49,19,4),1.); t.pintar(SH,H('#3E7484'),.5)
costas=t.elip(37,40,14.5,11.5)&(Y<48); cab=(t.poly([(12,31),(15,27),(24,24.5),(32,25),(34,33),(32,42),(24,44),(14,43),(11,40)]))
def pelo(m,b,n,x0,x1,y0,y1,ang):
    for _ in range(n):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1); l=t.linha([(x,y),(x+ang[0],y+ang[1])],1)&m; t.pintar(l,P(PEL,np.clip(b(x,y)+r.choice([-.17,.15]),0,1)),.6)
bc=lambda x,y:np.clip(.62-.022*(y-30)-.012*(x-36),0,1)
t.pintar(costas,P(PEL,bc(X,Y))); pelo(costas,bc,150,24,52,28,48,(2.2,1.2)); t.pintar(costas&~t.elip(36.3,41,14,11.6),P(PEL,.95),.55)
t.pintar(t.suave(t.elip(34.5,37,3.2,9),.9)*costas,P(PEL,0),.8)
hc=lambda x,y:np.clip(.80-.026*(y-25)-.006*(x-20),0,1)
t.pintar(cab,P(PEL,hc(X,Y))); pelo(cab,hc,90,13,34,25,42,(1.8,.5)); t.pintar(cab&~np.roll(cab,1,0),P(PEL,1.),.7)
# focinho quadrado, nariz, boca, bochecha
t.pintar(t.suave(t.poly([(11,32),(18,30),(19,43),(12,43)]),.8)*cab,P(PEL,.30),.55)
t.pintar(R(11,32,14,34)|R(12,34,13,35),H('#3B2A24')); t.pintar(R(12,32,13,33),H('#6B5048'))
t.pintar(t.linha([(12,39),(16,40),(20,38)],1),H('#4A3226'),.85)
t.pintar(t.suave(t.elip(23,37,2.6,1.8),.7),H('#D98E76'),.45)
# olho fechado, bem relaxado
t.pintar(R(21,31,22,32)|R(22,32,25,33)|R(25,31,26,32),H('#33231D')); t.pintar(R(21,29,26,30),P(PEL,.98),.7)
# orelhas
for x,y,v in [(32.5,26,.45),(26.5,24.6,.6)]: t.pintar(t.elip(x,y,2.3,2.5),P(PEL,v)); t.pintar(t.elip(x-.2,y+.5,1.2,1.4),H('#6B4530')); 
# yuzu na cabeça
t.pintar(t.elip(21,21.8,4.1,3.6),P(LAR,.95-.075*(X-18)-.07*(Y-19))); t.pintar(R(19,19,20,21),H('#FFF1D0'),.8); t.pintar(R(21,17,22,19),P(MAD,.4)); t.pintar(R(22,16,25,18)&~R(24,16,25,17),P(PIN,.75)); t.pintar(R(18,25,24,26),P(PEL,.3),.5)
# passarinho nas costas
for j,l in enumerate(["..ooo...",".okoooo.","yooooooo",".wwoosss",".wwwossc","..www..."]):
    for i,c in enumerate(l):
        if c!='.': t.pintar(R(39+i,24+j,40+i,25+j),{'o':P(VM,.82-.05*i),'k':H('#2E2320'),'y':H('#E8B04A'),'w':H('#FBEFE0'),'s':P(MAD,.55),'c':P(MAD,.25)}[c])
# água na frente do corpo: reflexo e anéis
dentro=ag&(Y>=44); refl=t.lab.copy()
for y in range(44,58):
    ys=int(44-(y-44)*1.0)-1; sh=int(round(math.sin(y*1.9))); ln=np.roll(refl[ys],sh,0); al=.42*(1-(y-44)/15); m=dentro[y]&(np.arange(64)>10)&(np.arange(64)<53); a0=AGT(np.clip((Y-34)/28,0,1))[y]
    t.lab[y][m]=(a0*(1-al)+ln*al)[m]
t.pintar(R(12,43,34,44)|R(31,44,52,45),H('#EEF7F2'),.8); 
for x0,x1,y in [(7,12,45),(52,57,46),(16,30,48),(36,48,50),(8,16,54),(27,41,56),(46,54,55)]: t.pintar(R(x0,y,x1,y+1)&ag,H('#E3F2EE'),.42)
# yuzus boiando
for x,y,a in [(9,50,2.6),(47,53,3.),(24,58,2.4)]:
    t.pintar(t.elip(x+.3,y+a*.9,a*1.1,a*.6),H('#3E7484'),.5); t.pintar(t.elip(x,y,a,a*.88)&(Y<int(y+a*.55)+1),P(LAR,.95-.10*(X-x+a*.5)-.09*(Y-y+a*.5))); t.pintar(R(int(x-1),int(y-1.6),int(x),int(y-.6)),H('#FFF1D0'),.8); t.pintar(R(int(x)+1,int(y-a*.9),int(x)+2,int(y-a*.9)+1),P(PIN,.5)); t.pintar(R(int(x-a),int(y+a*.55),int(x+a)+1,int(y+a*.55)+1),H('#D8EDE8'),.5)
# pedras da frente com neve
for a in [(3,61,7,5),(17,64,7,3.6),(47,64,8,3.8),(61,60,7,6)]: pedra(*a)
# vapor e neve
for cx,cy,rx,ry,a in [(10,38,6,1.6,.5),(57,41,4,1.6,.35),(33,47,9,1.,.28),(7,30,3.5,2.2,.42),(47,22,4,2,.0),(53,33,3.5,2.5,.4),(12,22,3,2.4,.25),(56,24,3,3,.25)]: t.pintar(t.suave(t.elip(cx,cy,rx,ry),1.4),H('#FFFDF8'),a)
for _ in range(52):
    x,y=int(r.integers(1,63)),int(r.integers(1,62)); 
    if 18<x<28 and 27<y<36: continue
    t.pintar(R(x,y,x+1,y+1),H('#FFFFFF'),r.uniform(.6,1))
for x,y in [(5,10),(34,8),(47,15),(60,8),(28,16),(14,5)]: t.pintar(R(x,y,x+2,y+2),H('#FFFFFF'),.85)
fim(t,'capivara.png',.008)
