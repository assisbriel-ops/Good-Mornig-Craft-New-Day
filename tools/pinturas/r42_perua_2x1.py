# 2x1 "Perua na beira do mar": parada de viagem, pranchas no teto, café na cadeira e o mar logo ali.
# Cores: lã azul-clara e branca, areia, prismarinho, bambu, carvalho e grama canônica da GM.
from base27 import *
t=Tela(64,32,23); X,Y=t.xx,t.yy; r=np.random.default_rng(4)
def abre(c,a=.14,n=7,k=1.):
    m=(H(c) if isinstance(c,str) else c.mean(0)).copy(); m[1:]*=k; o=np.repeat(m[None],n,0); s=np.linspace(-1,1,n); o[:,0]+=a*s; o[:,2]+=.012*s; return o
TUR=abre(ramp('block/cyan_wool'),.14,k=.8); TUR[:,0]+=.12; BRA=ramp('block/white_wool'); ARE=abre(ramp('block/sand'),.10); LAR=abre(ramp('block/orange_wool'),.13,k=.95); AM=abre(ramp('block/yellow_wool'),.12); VM=abre(ramp('block/red_wool'),.13,k=.9); MAD=abre(ramp('block/spruce_planks'),.15); CAR=abre(ramp('block/oak_planks'),.15); GR=abre('#6B9A30',.16); CIN=abre('#8A8F94',.16); COQ=abre(ramp('block/oak_log'),.14)
def R(x0,y0,x1,y1): return (X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)
t.lab[:]=t.rampa_campo(['#8DBAD6','#B4D3E2','#F1EDE2','#FBE8D2'],Y/15)
t.brilho(t.elip(9,8,4,4),'#FFF3C4',4,.8); t.pintar(t.elip(9,8,2.6,2.6),H('#FFF8DF'))
for cx,cy,s in [(24,5,2.2),(51,4,1.8)]:
    m=t.elip(cx,cy,s*1.2,s)|t.elip(cx-s*1.3,cy+s*.4,s,s*.6)|t.elip(cx+s*1.4,cy+s*.4,s*1.1,s*.6); t.pintar(t.suave(m,.4),H('#FFFDF6'),.9); t.pintar(m&(Y>cy+s*.4),H('#D5E0E8'),.6)
# ilha, mar e ondas
t.pintar(t.elip(37,14.5,9,4)&(Y<15),H('#8FB3A8'),.9); t.pintar(t.elip(33,14.5,5,2.4)&(Y<15),H('#7FA592'),.9)
mar=(Y>=14); t.pintar(mar,t.rampa_campo(['#7FB6CC','#5FA3BE','#6DBDC0','#A5DCD0'],(Y-14)/9))
for _ in range(26):
    x,y=int(r.integers(1,60)),int(r.integers(15,21)); t.pintar(R(x,y,x+int(r.integers(2,6)),y+1),H('#D9EFF0'),r.uniform(.3,.6))
for i in range(6): t.pintar(R(8-i%2,14+i,10+i%3,15+i),H('#FFF6DA'),.6)
c=21.5+.7*np.sin(X/5); t.pintar((Y>=c-1)&(Y<c+.3),H('#FFFDF6'),.9)
t.pintar(Y>=c,P(ARE,.80-.045*(Y-22)+.05*np.sin(X/4+Y))); t.pintar((Y>=c)&(Y<c+1),P(ARE,.25),.5)
# coqueiro inclinado
t.pintar(t.linha([(58,27),(57,18),(54,10),(52,6)],2),P(COQ,.55)); 
for y in range(8,27,2): t.pintar(t.linha([(58,27),(57,18),(54,10),(52,6)],2)&(Y==y),P(COQ,.15),.7)
for dx,dy in [(-9,0),(-7,-4),(-1,-5),(7,-4),(9,1),(-6,4),(6,5)]:
    L=[(52+dx*u,6.5+dy*u-2.0*math.sin(u*3.14)) for u in np.linspace(0,1,7)]; t.pintar(t.linha(L,2),P(GR,.30 if dx>0 else .5)); t.pintar(t.linha([(a,b-.7) for a,b in L],1),P(GR,.95 if dx<3 else .7))
t.pintar(t.elip(53,8.3,1.3,1.2),P(MAD,.7)); t.pintar(t.elip(50.6,8.4,1.2,1.1),P(MAD,.45))
# ---- perua ----
x0,x1=17,47; t.pintar(t.suave(t.elip(33,28.6,17,1.7),.6),P(ARE,0)-np.array([.14,0,0]),.75)
corpo=(R(x0,12,x1,27)&~(R(x0,12,x0+1,14)|R(x1-1,12,x1,13)|R(x0,12,x0+2,13)))|R(x0-1,18,x0,26)
t.pintar(corpo,P(TUR,.72-.045*(Y-17))); 
cima=corpo&(Y<18.5+ (X<x0+6)*np.clip((x0+6-X)*.75,0,5)); t.pintar(cima,P(BRA,.97-.03*(Y-12)-.004*(X-x0)))
t.pintar(corpo&(Y==12),P(BRA,1.)); t.pintar(corpo&~cima&np.roll(cima,1,0),P(CIN,.95)); t.pintar(corpo&(Y>=25),P(BRA,.6)); t.pintar(corpo&(X==x1-1),P(TUR,.1),.4)
# janelas com cortininha
vid=lambda m:t.pintar(m,t.rampa_campo(['#4F7488','#7FA9BA','#BFDCE2'],np.clip((Y-13)/5+(X%7)*.03,0,1)))
vid(R(x0+1,14,x0+3,18)); vid(R(x0+4,14,x0+9,18)); 
for a in (x0+11,x0+18): vid(R(a,14,a+6,18)); t.pintar(R(a,14,a+1,18)|R(a+5,14,a+6,18)|R(a,14,a+6,15),P(LAR,.72)); 
vid(R(x0+25,14,x0+29,18)); t.pintar(R(x0+5,15,x0+7,16)|R(x0+12,16,x0+14,17)|R(x0+26,15,x0+27,16),H('#EAF5F6'),.8)
# portas, maçanetas, farol, para-choque
for x in (x0+9,x0+17,x0+24): t.pintar(R(x,14,x+1,25)&~cima,P(TUR,.12),.6)
t.pintar(R(x0+7,20,x0+9,21)|R(x0+18,20,x0+20,21),P(CIN,1)); t.pintar(R(x0-1,20,x0+1,23),H('#FFF3C4')); t.pintar(R(x0-1,20,x0,21),H('#FFFFFF')); t.pintar(R(x1-1,20,x1,22),P(VM,.7)); t.pintar(R(x0-2,25,x0+3,26)|R(x1-3,25,x1+1,26),P(CIN,.95)); t.pintar(R(x0-2,26,x0+2,27),P(CIN,.3))
# flor pintada na lateral
for dx,dy in [(0,-1),(-1,0),(1,0),(0,1)]: t.pintar(R(x0+13+dx,21+dy,x0+14+dx,22+dy),H('#FFFDF6'))
t.pintar(R(x0+13,21,x0+14,22),P(AM,.8))
# rodas
for cx in (x0+6,x1-7):
    t.pintar(t.elip(cx+.5,26,4.1,4)&(Y<27),P(TUR,.0),.8); t.pintar(t.elip(cx+.5,26,3.3,3.3),H('#3A3A3E')); t.pintar(t.elip(cx+.5,26,1.9,1.9),P(BRA,.85)); t.pintar(R(cx,25,cx+1,27),P(CIN,.6))
# bagageiro: pranchas, mala
t.pintar(R(x0+4,10,x1-3,11),P(CIN,.45)); 
for x in (x0+5,x0+14,x1-5): t.pintar(R(x,10,x+1,12),P(CIN,.3))
for y,a,b,cc in [(8,x0+1,x0+21,LAR),(9,x0+3,x0+23,AM)]: t.pintar(R(a+1,y,b-1,y+1)|R(a,y,b,y+1),P(cc,.82-.012*(X-a))); t.pintar(R(a+3,y,a+5,y+1)|R(b-5,y,b-4,y+1),P(BRA,.95))
t.pintar(R(x1-8,6,x1-3,10),P(MAD,.75-.06*(X-x1+8))); t.pintar(R(x1-8,7,x1-3,8),P(MAD,.2)); t.pintar(R(x1-6,5,x1-4,6),P(MAD,.3))
# cadeira de praia, caneca e guarda-chuva não: só a cadeira e a mesinha
for i,xx in enumerate(range(4,8)): t.pintar(R(xx-0,20+i,xx+1,22+i),P(VM if i%2 else BRA,.8))
t.pintar(R(7,24,12,25),np.where((X%2==0)[...,None],P(VM,.75),P(BRA,.9))); t.pintar(t.linha([(7,25),(11,28)],1)|t.linha([(11,25),(7,28)],1),P(CAR,.4)); t.pintar(t.suave(t.elip(8.5,28.8,4,.8),.4),P(ARE,0),.6)
# areia: conchas, pegadas, capim
for x,y in [(24,30),(28,29),(48,30),(52,29),(14,29)]: t.pintar(R(x,y,x+2,y+1),P(ARE,.1),.5)
for _ in range(46):
    x=r.choice([r.uniform(47,63),r.uniform(0,5)]); y=r.uniform(27,31); h=r.uniform(1.5,3.5); t.pintar(R(int(x),y-h,int(x)+1,y+1),P(GR,r.uniform(.3,.95)))
t.pintar(R(38,30,40,31),P(ramp('block/pink_wool'),.8)); t.pintar(R(19,30,20,31),P(BRA,1))
fim(t,'perua.png',.006)
