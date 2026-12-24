# 4x2 "Telhados de manhã": a vila acordando, sol nascendo atrás. Cores: terracota, tijolo, calcita, lã e madeira da GM.
from base27 import *
t=Tela(128,64,7); X,Y=t.xx,t.yy
T1=ramp('block/terracotta'); T2=ramp('block/bricks'); T3=ramp('block/red_terracotta'); T4=ramp('block/orange_terracotta')
CAL=ramp('block/calcite'); BR=ramp('block/white_terracotta'); AM=ramp('block/yellow_terracotta'); RO=ramp('block/pink_terracotta')
MAD=ramp('block/spruce_planks'); PED=ramp('block/stone'); FOL=ramp('block/moss_block'); AZ=ramp('block/light_blue_wool'); VM=ramp('block/red_wool'); CIN=ramp('block/gray_wool')
def abre(r,c,dl=.0,kc=1.):   # mesma cor da GM, com mais distância entre luz e sombra para a telha aparecer
    m=r.mean(0); o=np.array([m+0*m for _ in range(7)]); o[:,0]=m[0]+dl+np.linspace(-c,c,7); o[:,1:]*=kc; return o
T1=abre(T1,.13,-.03,1.25); T2=abre(ramp('block/bricks',hi=.7),.13,0,1.1); T3=abre(T3,.12,-.02); T4=abre(T4,.12)
CREME=H('#FEEDD7'); LUZ=H('#FEE98A'); ROSA=H('#F4C6B0')
sol=(43,17)
# céu
t.lab[:]=t.rampa_campo(['#7FB8E0','#A9CFE6','#FEEDD7','#F8D3B4','#F4C6B0'],Y/34)
t.brilho(t.elip(*sol,9,9),'#FEE98A',9,.85); t.pintar(t.elip(*sol,5.5,5.5),H('#FFF3C4'))
for cx,cy,rx in [(88,8,11),(97,10,9),(80,10,8),(14,9,9),(22,11,7)]:
    t.pintar(t.elip(cx,cy,rx,1.8),H('#FFF6EA'),.7)
HAZ=H('#F6D2B8')
def haze(c,h): return c*(1-h)+HAZ*h
# morros
m=Y>23+3*np.sin(X/17)+1.5*np.sin(X/7+1); t.pintar(m,haze(P(FOL,.6),.62)); m=Y>28+2*np.sin(X/11+2); t.pintar(m,haze(P(FOL,.5),.45))
def janela(x,y,w,h,acesa,hz,veneziana=None):
    # vidro de dia: reflexo calmo do céu, mais claro embaixo; 'acesa' agora = cortina clara aberta
    m=(X>=x)&(X<x+w)&(Y>=y)&(Y<y+h)
    f=np.clip((Y-y)/max(1,h-1),0,1)[...,None]; vid=(P(AZ,.12)*(1-f)+P(AZ,.6)*f)*np.array([.9,.36,.36]); t.pintar(m,haze(vid,hz*.7))
    if False: t.pintar(m&((X==x)|(X==x+w-1))&(Y<y+h-1),haze(P(BR,.8),hz))
    if h>=5:
        t.pintar(m&(Y==y+h//2),haze(P(BR,.95),hz)); 
        if w>=4: t.pintar(m&(X==x+w//2),haze(P(BR,.95),hz))
    t.pintar((X>=x-1)&(X<x+w+1)&(Y==y+h),haze(P(BR,.95),hz)); 
    if veneziana is not None:
        for a in (x-2,x+w): 
            n=(X>=a)&(X<a+2)&(Y>=y)&(Y<y+h); t.pintar(n,haze(P(veneziana,np.where(Y%2==0,.65,.35)),hz))
def telhas(m,r,x0,y0,hz,luz):
    fil=((Y-y0)//3).astype(int); col=(X-x0+fil*2)%4; yy=(Y-y0)%3
    # variação telha a telha
    rng=np.random.default_rng(int(abs(x0*31+y0))); tab=rng.uniform(-.13,.13,(60,80))
    v=tab[np.clip(fil,0,59),np.clip(((X-x0+fil*2)//4).astype(int)+20,0,79)]
    s=luz+v+np.where(yy==0,.16,0)-np.where(yy==2,.22,0)-np.where(col==3,.14,0)
    t.pintar(m,haze(P(r,s),hz))
def casa_lado(x0,x1,yc,yb,rec,rt,rp,hz,luz=.6):
    """cumeeira horizontal: telhado em trapézio, parede embaixo"""
    par=(X>=x0+1)&(X<x1-1)&(Y>=yb); t.pintar(par,haze(P(rp,.72-(X-x0)/(x1-x0)*.3),hz)); t.pintar(par&(Y<yb+2),haze(P(rp,.12),hz),.55)
    tel=t.poly([(x0+rec,yc),(x1-rec-1,yc),(x1,yb-1),(x0-1,yb-1)]); telhas(tel,rt,x0,yc,hz,luz)
    t.pintar((X>=x0+rec)&(X<x1-rec)&(Y==yc),haze(P(rt,1),hz))
def casa_frente(x0,x1,yc,yb,rt,rp,hz):
    """empena de frente: água esquerda pega o sol"""
    c=(x0+x1)/2; par=t.poly([(x0+1,yb),(c,yc+1),(x1-2,yb),(x1-2,64),(x0+1,64)]); t.pintar(par,haze(P(rp,.8-(X-x0)/(x1-x0)*.25),hz))
    inc=(yb-yc)/((x1-x0)/2); d=Y-(yc+np.abs(X+.5-c)*inc); esp=max(2,inc*2.2)
    be=(d>=0)&(d<esp)&(X>=x0-2)&(X<x1+2); t.pintar(be&(X<c),haze(P(rt,.95),hz)); t.pintar(be&(X>=c),haze(P(rt,.45),hz))
    t.pintar((d>=esp)&(d<esp+1.6)&(X>=x0+1)&(X<x1-1),haze(P(rp,.1),hz),.6)
def chamine(x,y,h,w,hz,r=T2):
    m=(X>=x)&(X<x+w)&(Y>=y)&(Y<y+h); t.pintar(m,haze(P(r,.75-(X-x)/w*.45+np.where((Y-y)%3==2,-.2,0)),hz))
    t.pintar((X>=x-1)&(X<x+w+1)&(Y>=y)&(Y<y+1.5),haze(P(PED,.75),hz))
def fumaca(x,y,n,s=1,al=.6):
    for i in range(n):
        f=i/n; m=t.elip(x+ (i*1.5+2.2*math.sin(i*.8))*s, y-i*1.55*s, (1.3+f*2.8)*s,(1.1+f*1.9)*s); t.pintar(t.suave(m,.6),H('#FFF6EA'),al*(1-f*.8))
# longe
for a in [(2,15,24,31,2,T1,CAL),(26,40,25,31,2,T3,BR),(52,66,24,30,2,T2,AM),(68,80,26,32,2,T1,CAL),(108,124,25,31,3,T3,BR)]: casa_lado(*a,.5)
for a in [(14,25,22,30,T2,BR),(40,52,23,31,T1,CAL),(80,90,23,31,T3,AM)]: casa_frente(*a,.5)
for x,y in [(6,33),(10,33),(18,31),(30,33),(35,33),(45,32),(56,32),(61,32),(72,34),(84,32),(114,33),(119,33)]: janela(x,y,2,2,x%4==2,.45)
# torre do sino
tw=(X>=96)&(X<106)&(Y>=17); t.pintar(tw,haze(P(CAL,.95-(X-96)/10*.65),.22))
t.pintar((X>=95)&(X<107)&((Y==17)|(Y==29)),haze(P(BR,.9),.2))
t.pintar(((X>=98)&(X<104)&(Y>=21)&(Y<28))|t.elip(101,21,3,2.5),haze(P(MAD,.1),.2))
t.pintar(t.elip(101,24,2,2.2)|((X>=99)&(X<103)&(Y==26)),haze(H('#B98A45'),.12)); t.pintar((X==100)&(Y>=22)&(Y<26),H('#DDBB78'),.8)
tel=t.poly([(101,4),(107,16),(94,16)]); telhas(tel,T4,94,4,.18,.6); t.pintar(tel&(X>101),haze(P(T4,.1),.2),.35)
t.pintar((X==101)&(Y>=2)&(Y<5),haze(P(MAD,.2),.2))
# meio
casa_lado(-6,22,32,41,4,T2,AM,.2); casa_lado(44,72,31,40,4,T3,CAL,.2); casa_lado(86,112,33,42,4,T1,BR,.2)
casa_frente(22,44,29,41,T4,BR,.2); casa_frente(70,88,30,42,T2,RO,.2); casa_frente(110,130,30,42,T3,CAL,.2)
chamine(14,27,7,4,.18); chamine(62,26,7,4,.18)
fumaca(16,25,9,.9); fumaca(64,24,11,.9)
for x,y,a,v in [(31,37,1,AZ),(77,38,0,FOL),(118,37,1,AZ),(48,41,1,None)]: janela(x,y,5,5,a,.15,v)
for x in (3,11): janela(x,42,4,3,0,.15)
# varal entre as casas
for x in range(44,72):
    pass
# frente: três telhados grandes cortados pela borda
casa_lado(-14,42,46,66,9,T1,CAL,0,.62); casa_lado(82,140,47,67,9,T2,CAL,0,.55)
casa_frente(40,84,42,60,T3,BR,0)
# janela da empena com floreira
t.pintar((X>=57)&(X<68)&(Y>=52)&(Y<62),P(MAD,.75)); janela(58,53,9,8,1,0); t.pintar((X==62)&(Y>=53)&(Y<61),P(BR,.95))
for a in (51,69):
    n=(X>=a)&(X<a+5)&(Y>=52)&(Y<62); t.pintar(n,P(AZ,np.where(Y%2==0,.55,.25)*1.0)*np.array([.88,.62,.62]))
t.pintar((X>=54)&(X<71)&(Y>=60),P(MAD,.35))
r=np.random.default_rng(4)
for x in range(54,71):
    h=r.integers(1,4); t.pintar((X==x)&(Y>=60-h)&(Y<61),P(FOL,r.uniform(.3,.9)))
for x,y,c in [(55,57,VM),(58,58,RO),(61,57,VM),(64,58,VM),(67,57,RO)]:
    t.pintar((X>=x)&(X<x+2)&(Y>=y)&(Y<y+2),P(c,.85))
# claraboia aberta à esquerda
t.pintar(t.poly([(4,52),(14,52),(14,60),(4,60)]),P(MAD,.7)); janela(5,53,9,7,0,0); t.pintar((Y==60)&(X>=4)&(X<15),P(MAD,.7)); 
chamine(20,38,11,6,0); fumaca(23,36,13,1.15,.85)
chamine(107,39,11,6,0)
# gato na cumeeira, de costas, olhando o sol
G=ramp('block/orange_wool')
GATO=["o.....o....","oo...oo....","ooooooo....","ommmooo....","ooooooo....",".ooooo.....",".oommo.....","ooooooo....","oommmoo....","ooooooo..oo","oommmoo...o","ooooooo..oo","ooooooooooo",".ooooooooo."]
for j,l in enumerate(GATO):
    for i,c in enumerate(l):
        if c!='.': t.pintar((X==92+i)&(Y==34+j),P(G,.08 if c=='m' else .85-i*.075))
fim(t,'telhados.png')
