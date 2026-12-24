# 4x4 "Casa no morro" (pointer): a casinha azul de olhos redondos da GM original, no alto do morro, acima das nuvens, de manhã.
# Cores: céu, telhado, parede e grama vêm do quadro canônico; pedra, madeira, lã e folhas são blocos da GM.
from base27 import *
t=Tela(128,128,50); X,Y=t.xx,t.yy; r=np.random.default_rng(21)
def abre(c,a=.14,n=7,frio=.0):
    m=H(c); o=np.repeat(m[None],n,0); s=np.linspace(-1,1,n); o[:,0]+=a*s; o[:,2]+=.012*s; o[:,1]-=.004*s*0; return o
GR=abre('#6B9A30',.17); TEL=abre('#A33A3E',.15); PAR=abre('#A9CBDD',.13); 
MAD=ramp('block/spruce_planks'); CAR=ramp('block/oak_planks'); PED=abre('#8E8E8E',.17); CAL=ramp('block/calcite'); TR=ramp('block/oak_log'); TER=ramp('block/dirt_path_top'); BRA=ramp('block/white_wool'); VM=ramp('block/red_wool'); AM=ramp('block/yellow_wool'); ROS=ramp('block/pink_wool'); AZ=ramp('block/light_blue_wool'); FOL=ramp('block/moss_block'); TIJ=ramp('block/bricks')
def R(x0,y0,x1,y1): return (X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)
HZ=H('#DCE9EE')
def hz(c,h):
    h=np.asarray(h)[...,None] if np.ndim(h)==2 else h
    return c*(1-h)+HZ*h
# céu da manhã
t.lab[:]=t.rampa_campo(['#8DBAD6','#A9CBDD','#C6DDE8','#F1EDE2','#FBE8D2'],Y/100)
def nuvem(cx,cy,s,al=.95,sombra='#BFD3E0'):
    bolas=[(-1.7,.15,.75),(-.9,-.35,1.),(.1,-.75,1.25),(1.05,-.3,1.),(1.9,.2,.7)]
    m=np.zeros_like(X,bool)
    for a,b,q in bolas: m|=t.elip(cx+a*s,cy+b*s,q*s,q*s*.8)
    m&=Y<cy+s*.55
    f=np.clip((Y-(cy-s*1.6))/(s*2.2),0,1); c=t.rampa_campo(['#FFFDF6','#FFFDF6','#EEF3F5',sombra],f*1.0)
    t.pintar(t.suave(m,.55)*al,c)
nuvem(17,28,8); nuvem(112,17,6.5,.9); nuvem(118,48,8,.95); nuvem(4,57,5,.7)
# serras ao longe e vale
for base,amp,per,fase,cor,h in [(84,7,15,0,PED,.72),(91,5,11,2,FOL,.62),(98,4,17,4,GR,.48)]:
    m=Y>base+amp*np.sin(X/per+fase)+amp*.35*np.sin(X/per*2.7+fase); d=np.clip((Y-base+amp)/22,0,1); t.pintar(m,hz(P(cor,.55-.1*np.cos(X/per+fase)),np.clip(h+.18*d,0,1)))
# vila pequenina no vale
for x,y in [(5,97),(12,100),(115,97),(119,101)]:
    t.pintar(R(x,y,x+5,y+4),hz(P(CAL,.85),.2)); t.pintar(R(x+3,y,x+5,y+4),hz(P(CAL,.3),.25)); t.pintar(R(x-1,y-1,x+6,y)|R(x,y-2,x+5,y-1)|R(x+1,y-3,x+4,y-2),hz(P(TEL,.6),.3)); t.pintar(R(x+1,y+2,x+2,y+4),hz(P(MAD,.4),.2))
for _ in range(26):
    x=r.choice([r.uniform(1,27),r.uniform(101,127)]); y=r.uniform(100,110); t.pintar(t.elip(x,y,1.8,1.5),hz(P(FOL,r.uniform(.2,.6)),.3))
# mar de nuvens atrás do morro
for cx,cy,s in [(3,116,6),(20,119,6.5),(108,119,6.5),(125,115,6)]: nuvem(cx,cy,s,.96,'#B4CCDB')
# ---- morro ----
ys=np.arange(128)
def lado(y,k): 
    f=np.clip((y-56)/72,0,1); return (30-20*f**1.5-3.2*np.sin(np.pi*np.clip((y-56)/9,0,.5))+1.1*np.sin(y/5.)+.8*np.sin(y/2.3) if k<0 else 97+17*f**1.4+3.2*np.sin(np.pi*np.clip((y-56)/9,0,.5))+1.1*np.sin(y/4.+2)+.8*np.sin(y/2.1))
E_,D_=lado(Y,-1),lado(Y,1)
topo=56+1.2*np.sin(X/9)+np.clip(np.abs(X-64)-28,0,99)**2*.045
morro=(Y>=topo)&(X>=E_)&(X<D_); u=np.clip((X-E_)/(D_-E_),0,1)
luzm=.74-.5*u**1.5-.10*np.clip((Y-60)/68,0,1)
t.pintar(morro,P(GR,luzm))
# pedras aflorando no lado da sombra e no pé
def rocha(cx,cy,w,h):
    A=(cx-w*.95,cy+h*.9);B=(cx-w*.8,cy-h*.2);C=(cx-w*.2,cy-h);D=(cx+w*.55,cy-h*.75);E=(cx+w,cy+h*.1);F=(cx+w*.85,cy+h*.9);M=(cx+w*.05,cy-h*.25);N=(cx+w*.25,cy+h*.9)
    for q,v in [([A,B,M,N],.62),([B,C,D,M],.92),([M,D,E,F,N],.30)]:
        t.pintar(t.poly(q)&morro,P(PED,np.clip(v+.10*np.sin(X*1.3+Y*.6)-.14*(Y-cy)/h,0,1)))
    t.pintar(t.linha([M,N],1)&morro,P(PED,.12),.6)
# tufos de grama, de trás pra frente
tuf=[]
for _ in range(1500):
    y=r.uniform(58,130); x=r.uniform(8,118); tuf.append((y,x))
def tufos(lista,k=1.):
    for y,x in sorted(lista):
        yi,xi=int(np.clip(y,0,127)),int(np.clip(x,0,127))
        if not morro[yi,xi]: continue
        f=(y-56)/72; h=1.5+2*f; b=luzm[yi,xi]+r.uniform(-.13,.13)
        m=R(int(x),int(y-h),int(x)+1,int(y)+1)|R(int(x)+1,int(y-h*.55),int(x)+2,int(y)+1)
        t.pintar(m&(morro|(Y>50)),P(GR,b+.10),.8*k); t.pintar(R(int(x),int(y)+1,int(x)+2,int(y)+2)&morro,P(GR,b-.2),.55*k)
tufos(tuf)
for a in [(101,80,7,7),(106,106,8,8),(20,104,7,6),(27,72,4,4),(95,121,6,5)]: rocha(*a)
tufos([(cy+h*.9+r.uniform(0,2.5),cx+r.uniform(-w,w)) for cx,cy,w,h in [(101,80,7,7),(106,106,8,8),(20,104,7,6),(27,72,4,4),(95,121,6,5)] for _ in range(int(w*5))])
# ---- caminho de degraus em zigue-zague ----
pts=[(64,58),(64,62),(56,67),(46,73),(43,78),(50,84),(64,89),(78,94),(83,100),(76,107),(60,113),(50,119),(52,128)]
cam=[]
for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
    n=max(2,int(math.hypot(x1-x0,y1-y0)/(3.2+2.6*max(0,(y0-56)/72)))); cam+=[(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n) for i in range(n)]
for x,y in cam:
    f=(y-56)/72; w=4+4*f; h=1.4+1.3*f
    t.pintar(t.elip(x+1,y+h*.9,w+1.2,h+.8),P(GR,.05),.5)
for x,y in cam:
    f=(y-56)/72; w=3.6+4*f; h=1.2+1.1*f; b=.78-.28*(x-40)/50+r.uniform(-.08,.08)
    t.pintar(t.elip(x,y+1.2,w,h),P(CAL,.02)-np.array([.22,0,-.02])); m=t.elip(x,y,w,h); t.pintar(m,P(CAL,b)-np.array([.03,0,-.015])); t.pintar(m&(Y<y-h*.3),P(CAL,1.),.6)
# ---- casa ----
x0,x1,yb,yt=40,88,58,30
t.pintar(t.suave(t.poly([(84,57),(97,57),(99,63),(70,63)]),1.)*morro,P(GR,0),.6)
# chaminé atrás do telhado
m=R(74,9,81,26); t.pintar(m,P(TIJ,.8-(X-74)/7*.5-np.where((Y-9)%3==2,.2,0)+np.where((X+((Y//3)%2)*2)%4==0,-.1,0))); t.pintar(R(73,8,82,10),P(PED,.8-(X-73)*.05))
for i in range(12):
    f=i/12; t.pintar(t.suave(t.elip(78+i*1.9+1.5*math.sin(i*.9),6.5-i*.42,1.5+f*2.6,1.3+f*1.7),.6),H('#FFFDF6'),.75*(1-f*.8))
par=R(x0,yt-2,x1,yb); un=(X-x0)/(x1-x0)
tb=(Y-yt)%4
t.pintar(par,P(PAR,.80-.42*un+np.where(tb==3,-.20,0)+np.where(tb==0,.08,0)))
# alicerce de pedra
t.pintar(R(x0-1,yb-3,x1+1,yb+1),P(PED,.72-.4*un+np.where((X+((Y//2)%2)*3)%6==0,-.25,0)+np.where(Y==yb-3,.15,0)))
t.pintar(R(x0,yt-2,x0+2,yb-3),P(BRA,.85)); t.pintar(R(x1-2,yt-2,x1,yb-3),P(BRA,.15))
# telhado: água larga com ponta, igual ao canônico, telhas em escama
cx=64
hw=lambda y: 3+31*np.clip((y-10)/20,0,1)**1.12
tel=(Y>=10)&(Y<30)&(np.abs(X+.5-cx)<hw(Y)); fil=((Y-9)//3).astype(int); yy=(Y-9)%3; col=(X+fil*2)%4
tab=r.uniform(-.09,.09,(12,40)); v=tab[np.clip(fil,0,11),np.clip(((X+fil*2)//4).astype(int),0,39)]
t.pintar(tel,P(TEL,.68-.40*np.clip((X-cx+30)/60,0,1)+v+np.where(yy==0,.13,0)-np.where(yy==2,.17,0)-np.where(col==3,.12,0)))
t.pintar((Y>=29)&(Y<31)&(np.abs(X+.5-cx)<34),P(BRA,np.where(Y==29,.75,.2)-.3*un))
t.pintar(R(x0,31,x1,34),P(PAR,0),.55); t.pintar(R(x0,34,x1,35),P(PAR,0),.25)
# cata-vento de galo no alto
t.pintar(R(63,7,64,11),P(MAD,.1)); 
for j,l in enumerate(["....a","g..gg","gggg.",".gg.."]):
    for i,c in enumerate(l):
        if c!='.': t.pintar(R(61+i,3+j,62+i,4+j),P(VM if c=='a' else AM,.55))
# janelas redondas (os olhos da casa)
def janela(cx,cy):
    t.pintar(t.elip(cx+.6,cy+.8,7.5,7.5)&par,P(PAR,0),.55)
    a=t.elip(cx,cy,7,7); t.pintar(a,P(BRA,.88-.045*((X-cx)+(Y-cy)))) 
    g=t.elip(cx,cy,5.4,5.4); f=np.clip((Y-cy+6)/12,0,1); t.pintar(g,t.rampa_campo(['#2F4B5C','#456B80','#86AFC4'],f))
    # cortinas, reflexo e caixilho
    t.pintar(g&(np.abs(X+.5-cx)>6.6-(cy+6-Y)*.28)&(Y<cy+3),P(BRA,.8-.04*np.abs(X-cx)))
    t.pintar(g&(np.abs((X-cx)+(Y-cy)+3.5)<1.1),H('#DDEEF5'),.6)
    t.pintar(g&((np.abs(X+.5-cx)<1)|(np.abs(Y+.5-cy)<1)),P(BRA,.92)); t.pintar(g&(~t.elip(cx+.5,cy+.7,5.1,5.1)),H('#22323D'),.5)
for c in (50,78): janela(c,41)
# floreiras
for c in (50,78):
    t.pintar(R(c-6,51,c+6,54),P(CAR,.7-.3*(c>64)-np.where(Y==53,.25,0)))
    for x in range(c-6,c+6):
        h=int(r.integers(1,4)); t.pintar(R(x,51-h,x+1,51),P(FOL,r.uniform(.35,.9)))
    for x,rp in [(c-5,VM),(c-2,AM),(c+1,ROS),(c+4,VM)]:
        y=48+int(r.integers(0,2)); t.pintar(R(x,y,x+2,y+2),P(rp,.65)); t.pintar(R(x,y,x+1,y+1),P(rp,.95))
# porta de arco
arc=lambda w,top:((np.abs(X+.5-64)<w)&(Y>=top+w)&(Y<yb))|(t.elip(64,top+w,w,w)&(Y<top+w))
t.pintar(arc(6,37),P(BRA,.85-.05*(X-58))); por=arc(5,38.); t.pintar(por,P(MAD,.72-.05*(X-59)+np.where((X-59)%3==2,-.25,0)))
t.pintar(por&((Y==46)|(Y==54)),P(MAD,.05),.6); t.pintar(R(62,42,66,45),H('#86AFC4')); t.pintar(R(62,42,63,43),H('#DDEEF5')); t.pintar(R(67,49,68,51),P(AM,.9))
t.pintar(R(57,yb-1,71,yb+1),P(CAL,.7-.03*(X-57))); t.pintar(R(57,yb+1,71,yb+2),P(PED,.1),.7)
# arbustos no pé da casa
def moita(cx,cy,w,h,rp,n):
    for _ in range(n):
        a,q=r.uniform(0,6.28),math.sqrt(r.uniform()); x=cx+w*q*math.cos(a); y=cy+h*q*math.sin(a)
        t.pintar(t.elip(x,y,1.5,1.2),P(rp,np.clip(.52-.25*(x-cx)/w-.32*(y-cy)/h+r.uniform(-.14,.14),0,1)))
moita(39,56,5,4,FOL,60); moita(90,57,3.5,3,FOL,40)
for x,y in [(36,54),(39,53),(41,56),(38,57)]: t.pintar(R(x,y,x+2,y+2),P(ROS,.7)); t.pintar(R(x,y,x+1,y+1),P(ROS,1))
# macieira torta na beirada e varal
for w,p in [(4,[(99,60),(99,53)]),(3,[(99,54),(103,45),(105,39)]),(2,[(102,47),(97,41)])]: t.pintar(t.linha(p,w),P(TR,.45)); 
t.pintar(t.linha([(98,60),(98,53),(101,46)],1),P(TR,.85))
for a in [(105,37,9,7),(98,40,6,5),(109,42,6,4.5)]: moita(*a,FOL if 0 else GR,130)
for x,y in [(100,35),(107,33),(111,39),(96,41),(104,41),(108,45)]: t.pintar(R(x,y,x+2,y+2),P(VM,.5)); t.pintar(R(x,y,x+1,y+1),P(VM,.95))
# caixa de correio e cerquinha
t.pintar(R(34,64,35,71),P(MAD,.3)); t.pintar(R(31,60,38,65),P(VM,.75-.06*(X-31)-np.where(Y==64,.2,0))); t.pintar(R(32,60,37,61),P(VM,1)); t.pintar(R(36,57,37,61)|R(37,57,39,59),P(AM,.8)); t.pintar(R(29,62,33,64),P(BRA,.95))
# cabrinha pastando na encosta
CAB=["d.d..........",".dd..........","bbb..........","bkbb.........","bbbbbbbbbbb.b","bbbbbbbbbbbb.",".sbbbbbbbbbb.","..bbbbbbbbbs.","..bbsssssbbs.","..b.b...b.s..","..b.b...b.s..","..d.d...d.d.."]
def bicho(M,ox,oy,flip=False):
    for j,l in enumerate(M):
        for i,c in enumerate(l[::-1] if flip else l):
            if c!='.': t.pintar(R(ox+i,oy+j,ox+i+1,oy+j+1),{'b':H('#FFFDF6')-np.array([.012*j+.008*i,0,0]),'s':H('#C9BFB4'),'d':P(MAD,.25),'k':H('#22323D')}[c])
t.pintar(t.elip(73,81,8,1.6),P(GR,0),.55); bicho(CAB,67,70)
# florzinhas na encosta
for _ in range(90):
    y=r.uniform(64,125); x=r.uniform(14,112)
    if not morro[int(y),int(x)] or min(math.hypot((x-a)*.6,(y-b)) for a,b in cam)<4.5 or (64<x<82 and 68<y<84) or any(abs(x-a)<w+1 and abs(y-b)<h+1 for a,b,w,h in [(101,80,7,7),(106,106,8,8),(20,104,7,6),(95,121,6,5)]): continue
    rp=[BRA,AM,BRA,ROS][int(r.integers(4))]; t.pintar(R(int(x),int(y),int(x)+(2 if y>85 else 1),int(y)+1),P(rp,.92-.3*(x/128)))
# nuvens abraçando o pé do morro
nuvem(9,126,8,.96,'#A9C4D6'); nuvem(119,126,8.5,.96,'#A9C4D6'); nuvem(29,130,6.5,.93,'#A9C4D6'); nuvem(100,131,6.5,.93,'#A9C4D6')
# passarinhos
for x,y in [(20,44),(27,40),(14,40)]:
    for a,b in [(0,0),(1,1),(2,1),(3,0),(4,1),(-1,1)][:5]: t.pintar(R(x+a,y+b,x+a+1,y+b+1),H('#456B80'))
fim(t,'casa_morro.png',.009)
