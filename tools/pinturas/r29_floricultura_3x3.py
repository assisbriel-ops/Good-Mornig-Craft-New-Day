# 3x3 "Floricultura": a lojinha abrindo de manhã. Cores: lãs, terracotas, tábuas, calcita e musgo da GM.
from base27 import *
t=Tela(96,96,21); X,Y=t.xx,t.yy; r=np.random.default_rng(9)
CAL=ramp('block/calcite'); VD=ramp('block/green_wool'); MUS=ramp('block/moss_block'); MAD=ramp('block/spruce_planks'); CAR=ramp('block/oak_planks')
PED=ramp('block/stone'); TER=ramp('block/terracotta'); VM=ramp('block/red_wool'); RO=ramp('block/pink_wool'); BR=ramp('block/white_wool'); AM=ramp('block/yellow_wool')
LA=ramp('block/orange_wool'); RX=ramp('block/purple_wool'); AZ=ramp('block/light_blue_wool'); TIJ=ramp('block/bricks',hi=.7); CI=ramp('block/light_gray_wool')
def R(x0,y0,x1,y1): return (X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)
TER=TER*np.array([1,1.7,1.7]); BAR=TER.mean(0)+np.linspace(-.12,.1,7)[:,None]*np.array([1,0,0])
VJ=VD*np.array([.80,.55,.55])       # verde da lã, mais fundo e calmo: madeira pintada
def faixa(r_,c): m=r_.mean(0); o=np.tile(m,(7,1)); o[:,0]+=np.linspace(-c,c,7); return o
VJ=faixa(VJ,.09); TJ=faixa(TIJ,.09)
# parede de tijolo
fil=(Y//4).astype(int); col=((X+(fil%2)*4)//8).astype(int); tab=r.uniform(-.2,.2,(30,20))
t.lab[:]=P(TJ,.5+tab[fil,col]+(.5-X/96)*.35)
j=(Y%4==3)|((X+(fil%2)*4)%8==7); t.pintar(j,P(TER,.75)+np.array([.1,-.02,-.02]),.6)
# hera descendo do canto
def hera(cx,cy,rx,ry,n,rp=MUS):
    for _ in range(n):
        a=r.uniform(0,2*math.pi); q=math.sqrt(r.uniform(0,1)); x=cx+rx*q*math.cos(a); y=cy+ry*q*math.sin(a)
        l=.55-.35*(x-cx)/rx*.6-.4*(y-cy)/ry*.6+r.uniform(-.18,.18); t.pintar(t.elip(x,y,1.5,1.1),P(rp,l))
# fachada de madeira pintada
t.pintar(R(4,30,92,88),P(VJ,.55)); t.pintar(R(4,30,92,88)&(X%6==0),P(VJ,.25),.6)
# vitrine
t.pintar(R(8,34,58,64),P(CAL,.8)); g=R(10,36,56,62); t.pintar(g,t.rampa_campo(['#FEE98A','#F4C98B','#C98A55'],np.hypot(X-33,Y-38)/34)*np.array([.93,.8,.8]))
for x in (14,24,44,51):      # plantas penduradas lá dentro
    h=int(r.integers(5,9)); t.pintar((X==x)&(Y>=36)&(Y<40),P(MAD,.3)); hera(x,41,3.4,3.2,16,VJ+np.array([.03,0,.02]))
t.pintar(R(10,51,56,52),P(CAR,.5))
for x,c in [(12,VM),(17,TER),(28,AZ),(33,TER),(38,RO),(48,TER)]:
    t.pintar(R(x,47,x+4,51),P(c,.6)-np.array([.06,0,0])); hera(x+2,45,2.6,2,8,VJ+np.array([.04,0,.02]))
for x in (25,41): t.pintar(R(x,36,x+1,62),P(CAL,.75))
for k in range(26): t.pintar(R(12+k//2,60-k,14+k//2,61-k)|R(17+k//2,60-k,18+k//2,61-k),H('#FFF6EA'),.22)
# porta
t.pintar(R(63,34,87,88),P(CAL,.8)); t.pintar(R(65,36,85,88),P(VJ,.85)); t.pintar(R(68,39,82,68),t.rampa_campo(['#FEE98A','#E9B878','#B27A4B'],(Y-36)/36)*np.array([.93,.8,.8]))
t.pintar(R(74,39,76,68)|R(68,53,82,54),P(VJ,.85)); t.pintar(R(68,72,82,84),P(VJ,.5)); t.pintar(R(69,73,81,83),P(VJ,.7)); t.pintar(R(82,63,84,67),H('#FEC249'))
for x,y,a in [(71,44,1),(79,45,1)]: hera(x,y,2.4,4,12,VJ)
t.pintar(R(70,56,80,61),P(CAL,.95)); t.pintar(R(72,58,78,59),P(VM,.5)); t.pintar(t.linha([(71,55),(75,52),(79,55)]),P(MAD,.2),.8)
# toldo listrado
y0,y1=17,31; f=np.clip((Y-y0)/(y1-y0),0,1); xa=8-6*f; xb=88+6*f; u=(X+.5-xa)/(xb-xa)*12; m=(Y>=y0)&(Y<y1)&(u>=0)&(u<12)
lis=np.floor(u)%2==0; lz=.95-.32*f
t.pintar(m&lis,P(RO,lz)); t.pintar(m&~lis,P(BR,lz+.05)); t.pintar(m&(Y==y0),P(BR,1),.35)
for k in range(12):          # barrado em ondas
    a=2+k*92/12; w=92/12; q=(((X+.5-a-w/2)/(w/2))**2+((Y+.5-31)/4.6)**2<=1)&(Y>=31); t.pintar(q,P(RO if k%2==0 else BR,.55 if k%2==0 else .62))
som=(Y>=33)&(Y<41)&(X>=4)&(X<92); t.pintar(som&~((Y<36)&(t.lab[...,0]>.84)),P(VJ,.0),.0)
s=np.zeros((96,96)); s[35:43,4:92]=np.linspace(.42,0,8)[:,None]; t.pintar(s,P(MAD,.05))
# placa com uma flor entalhada
t.pintar(R(32,4,64,15),P(MAD,.35)); t.pintar(R(33,5,63,14),P(CAR,.62)+(.06-(Y-5)*.01)[...,None]*np.array([1,0,0])); t.pintar(R(33,9,63,10),P(CAR,.35),.5)
for q in range(6): a=q*math.pi/3; t.pintar(t.elip(48+2.7*math.cos(a),9.5+2.7*math.sin(a),1.7,1.7),P(BR,.95))
t.pintar(t.elip(48,9.5,1.5,1.5),H('#FEC249'))
for d in (-1,1): t.pintar(t.elip(48+d*8,9.8,3,1.4)|t.elip(48+d*11.5,8.8,1.8,1),P(MUS,.6))
hera(4,8,9,9,75); hera(8,22,4,9,34); hera(93,5,8,6,45); hera(94,16,3,8,20)
# calçada
t.pintar(R(0,86,96,96),P(PED,.62+(n:=r.uniform(-.1,.1,(4,12)))[np.clip(((Y-86)//5).astype(int),0,3),np.clip(((X+((Y-86)//5%2)*6)//12).astype(int),0,11)]))
t.pintar(R(0,86,96,96)&(((Y-86)%5==4)|((X+((Y-86)//5%2)*6)%12==11)),P(PED,0)-np.array([.1,0,0]),.6); t.pintar(R(0,86,96,87),P(PED,.95))
# degraus de madeira
def caixa(x0,x1,y,h):
    t.pintar(R(x0,y,x1,y+h),P(CAR,.4)); t.pintar(R(x0,y,x1,y+1),P(CAR,.9)); t.pintar(R(x0,y+1,x1,y+2),P(CAR,.1),.6)
    t.pintar(R(x0,y+h//2,x1,y+h//2+1),P(CAR,.15),.5)
caixa(6,58,70,9); 
def balde(cx,y,w,h,rp):
    for yy in range(h):
        ww=w-yy*w*.05; q=(np.abs(X+.5-cx)<=ww/2)&(Y==y+yy); t.pintar(q,P(rp,np.clip(.95-((X+.5-cx)/ww+.5)*.75,0,1)-(.18 if yy==1 else 0)))
def ramo(cx,y,w,h,cores,tipo,n):
    hera(cx,y-h*.35,w*.5,h*.5,int(w*h*.45))
    pts=[]
    for _ in range(400):
        a=r.uniform(0,2*math.pi); q=math.sqrt(r.uniform(0,1)); x=cx+w*.52*q*math.cos(a); yy=y-h*.6+h*.48*q*math.sin(a)
        if all(math.hypot(x-a_,(yy-b_))>=(3.1 if tipo!='haste' else 2.2) for a_,b_ in pts): pts.append((x,yy))
        if len(pts)>=n: break
    for x,yy in sorted(pts,key=lambda p:p[1]):
        c=cores[int(r.integers(len(cores)))]; x,yy=int(round(x)),int(round(yy)); l=r.uniform(-.08,.08)
        def p(dx,dy,v,cc=c): t.pintar((X==x+dx)&(Y==yy+dy),P(cc,np.clip(v+l,0,1)))
        if tipo=='tulipa':
            for dx,dy,v in [(-1,-1,.95),(1,-1,.6),(-1,0,.9),(0,0,.75),(1,0,.5),(0,1,.4),(0,-1,.45),(-1,1,.55),(1,1,.25)]: p(dx,dy,v)
        elif tipo=='marg':
            for dx,dy,v in [(-1,0,1),(1,0,.8),(0,-1,1),(0,1,.75)]: p(dx,dy,v)
            p(0,0,.6,AM)
        elif tipo=='peonia':
            for dx,dy,v in [(-1,-1,.9),(0,-1,1),(1,-1,.8),(-1,0,.95),(0,0,.45),(1,0,.7),(-1,1,.6),(0,1,.65),(1,1,.35),(0,-2,.85),(-2,0,.8)]: p(dx,dy,v)
        else:
            for dy in range(-3,3): p(0,dy,.95-(dy+3)*.12)
            p(1,-1,.5); p(-1,0,.8); p(1,1,.4)
# fileira de trás (em cima do degrau)
for cx,w,c,tp,n,b in [(13,11,[VM,VM,LA],'tulipa',9,CI),(26,11,[BR],'marg',11,BAR),(39,11,[RX],'haste',13,CI),(51,11,[AM,LA],'tulipa',9,BAR)]:
    balde(cx,64,8,6,b); ramo(cx,65,w,10,c,tp,n)
# fileira da frente
for cx,w,c,tp,n,b in [(9,14,[RO,RO,BR],'peonia',9,BAR),(24,13,[AZ],'marg',12,CI),(39,14,[BR,RO],'tulipa',11,BAR),(54,13,[VM],'peonia',8,CI)]:
    t.pintar(t.elip(cx+1.5,91,6.5,1.6),P(PED,0),.45); balde(cx,81,10,9,b); ramo(cx,83,w,12,c,tp,n)
# vaso com arbusto podado do outro lado da porta
t.pintar(t.elip(90,92,7,1.6),P(PED,0),.45); balde(89,82,10,9,BAR); t.pintar(R(88,74,90,83),P(MAD,.45)); t.pintar(t.elip(89,69,5.5,5.5),P(MUS,.4)); hera(89,69,6.5,6.5,130)
for x,y,c in [(66,90,RO),(71,93,RO),(77,89,BR),(62,93,VM),(80,93,RO)]: t.pintar(R(x,y,x+2,y+1),P(c,.8))
fim(t,'flores.png')
