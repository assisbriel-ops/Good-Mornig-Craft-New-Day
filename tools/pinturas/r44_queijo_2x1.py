# 2x1 "Queijo e uvas na adega": natureza morta à moda antiga, luz da janela pela esquerda, fundo de pedra e barris.
# Cores: pedra, tábuas, mel, lãs, cobre e folhas da GM.
from base27 import *
t=Tela(64,32,19); X,Y=t.xx,t.yy; r=np.random.default_rng(12)
def abre(c,a=.14,n=7,k=1.):
    m=(H(c) if isinstance(c,str) else c.mean(0)).copy(); m[1:]*=k; o=np.repeat(m[None],n,0); s=np.linspace(-1,1,n); o[:,0]+=a*s; o[:,2]+=.012*s; return o
MAD=abre(ramp('block/spruce_planks'),.15); CAR=abre(ramp('block/oak_planks'),.16); QUE=abre('#E9B95A',.15); CAS=abre('#C98A3A',.13); UVA=abre(ramp('block/purple_wool'),.17,k=.62); UVA[:,1]+=.018; UVA[:,2]+=.012; UVA[:,0]-=.03; VD=abre('#A9B95C',.14); GR=abre('#6B8A3A',.16); COB=abre(ramp('block/copper_block'),.18); BRA=abre('#E6DDCF',.13); PAO=abre('#C08A4C',.16); VM=abre(ramp('block/red_wool'),.16,k=.9); PED=abre('#6E6258',.12); VID=abre('#3F5A3C',.13)
def R(x0,y0,x1,y1): return (X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)
# parede de pedra em penumbra, luz em diagonal
fil=np.floor(Y/5).astype(int); px=(X+fil%2*5)/10; tab=r.uniform(-.10,.10,(8,9)); pv=tab[np.clip(fil,0,7),np.clip(np.floor(px).astype(int),0,8)]
luz=np.clip(1-np.abs((X-14)*.55+(Y-6)*.9)/30,0,1)
t.pintar(Y>=0,P(PED,.26+pv+.55*luz-.16*((Y%5)<1)-.12*((px%1)<.1)))
# barril ao fundo, à direita
m=t.elip(56,11,10,10); t.pintar(t.suave(t.elip(57,12,11.5,11),.8),P(PED,0),.55); t.pintar(m,P(MAD,.62-.022*(X-46)-.22*((X%4)==0))); t.pintar(m&~t.elip(56,11,8.6,8.6),P(MAD,.18)); t.pintar(m&(np.abs(Y-11)<1.2),P(MAD,.35),.6); t.pintar(R(55,14,58,16),P(CAR,.9)); t.pintar(R(56,16,57,19),P(CAR,.55))
# mesa
t.pintar(Y>=22,P(CAR,.66-.035*(Y-22)-.006*X-.18*((Y==26)|(Y==30))+.05*np.sin(X/3+Y*2))); t.pintar(Y==22,P(CAR,.98-.007*X)); 
# tábua de corte
t.pintar(t.suave(R(3,27,38,31),.6),P(MAD,0),.55)
tb=t.poly([(5,21),(33,21),(37,27),(2,27)]); t.pintar(tb,P(PAO,.92-.012*X-.03*(Y-21)+.05*np.sin(Y*2.2+X/6))); t.pintar(R(2,28,38,30),P(PAO,.35-.006*X)); t.pintar(R(2,28,38,29),P(PAO,.55-.006*X))
def sombra(cx,cy,rx,ry): t.pintar(t.suave(t.elip(cx,cy,rx,ry),.6),P(MAD,0),.62)
# garrafa e jarra de cobre
sombra(44,24,6,1.3)
g=R(34,10,41,24)|R(35,9,40,10)|R(36,2,39,9); sombra(41,24,5,1.2); t.pintar(g,P(VID,.62-.10*(X-34))); t.pintar(R(35,11,36,22)|R(36,3,37,9),P(VID,1.)); t.pintar(R(34,14,41,20),P(BRA,.88-.075*(X-34))); t.pintar(R(36,16,39,18),P(VM,.55)); t.pintar(R(36,1,39,4),P(VM,.6-.12*(X-36)))
j=(t.elip(48.5,18.5,5.6,5.6)&(Y<24))|R(46,9,51,14)|R(45,8,52,10); t.pintar(j,P(COB,.72-.055*(X-44)-.012*(Y-10))); t.pintar(R(45,8,52,9),P(COB,1.)); t.pintar(t.elip(46,16.4,1,1.7),H('#FFE6C8'),.9); t.pintar(j&(Y==13),P(COB,.15),.6); al=(np.abs(np.hypot((X+.5-53.4)/1.,(Y+.5-14.5)/1.25)-3.3)<.6)&(X>=52); t.pintar(al,P(COB,.42)); t.pintar(R(43,8,45,9),P(COB,.9))
# queijo inteiro com uma fatia tirada
t.pintar(t.suave(t.elip(19,23.5,13,1.6),.6),P(PAO,.05),.6)
lat=(t.elip(17,20,11.5,3.8)|R(6,15,29,20))&(Y>=15); lat=lat&(X>=5.5)&(X<28.5)
t.pintar(lat,P(CAS,.90-.030*(X-6)-.03*(Y-15))); topo=t.elip(17,15,11.6,3.7); t.pintar(topo,P(QUE,.92-.012*(X-6))); t.pintar(topo&~t.elip(17,15.4,11,3.2),P(QUE,1.),.8)
fat=t.poly([(17,15),(27.5,14),(28.5,16),(28.5,22),(23,23.6),(17,21)]); t.pintar(t.poly([(17,15),(28.6,14.5),(29,23),(22,23)]),P(PAO,.30)); 
t.pintar(t.poly([(17,15),(22,18.4),(22,23.6),(17,20.6)]),P(QUE,.80)); t.pintar(t.poly([(17,15),(28,14),(28,18),(17,20)]),P(QUE,.42)); t.pintar(R(28,13,29,18),P(CAS,.3))
for x,y in [(18,17),(20,20),(19,19)]: t.pintar(R(x,y,x+1,y+1),P(QUE,.15))
for x,y in [(22,16),(25,17),(24,15)]: t.pintar(R(x,y,x+1,y+1),P(QUE,.05),.8)
# a fatia na mesa
sombra(29,27,6,1.2); t.pintar(t.poly([(23,25),(31,22),(34,24),(26,27)]),P(QUE,.95)); t.pintar(t.poly([(23,25),(26,27),(26,30),(23,28)]),P(QUE,.75)); t.pintar(t.poly([(26,27),(34,24),(34,27),(26,30)]),P(QUE,.55)); t.pintar(R(28,27,29,28)|R(31,26,32,27),P(QUE,.1)); t.pintar(R(34,24,35,27),P(CAS,.4))
# uvas escorrendo da mesa
sombra(43,28,9,1.6)
uv=[]
for k,(n,y) in enumerate([(4,21.5),(5,23.2),(5,25),(4,26.8),(3,28.4)]):
    for i in range(n): uv.append((39.5+k*.8+i*2.3+r.uniform(-.3,.3),y+r.uniform(-.3,.3)))
for x,y in uv: t.pintar(t.elip(x,y,1.55,1.5),P(UVA,.62-.28*((X+.5-x)+(Y+.5-y))/1.6)); t.pintar(R(int(x-.7),int(y-.8),int(x-.7)+1,int(y-.8)+1),H('#C9B4DC'),.8)
t.pintar(t.linha([(42,21),(45,18),(47,18)],1),P(MAD,.6)); t.pintar(t.poly([(40,20),(37,18),(38,22),(41,22)]),P(GR,.75)); t.pintar(t.linha([(38,19),(41,21)],1),P(GR,1.))
# figo/romã partida e pão
sombra(56,27,6,1.4); t.pintar(t.elip(55.5,24,4.,3.6),P(VM,.70-.09*(X-53)-.07*(Y-22))); t.pintar(R(54,19,57,21),P(VM,.45)); t.pintar(R(54,19,55,20)|R(56,19,57,20),P(VM,.8)); t.pintar(R(53,22,54,24),H('#F6C9B4'),.75)
t.pintar(t.elip(58.5,27.5,3.4,2.9),P(BRA,.85)); t.pintar(t.elip(58.5,27.5,2.6,2.1),P(VM,.45)); 
for x,y in [(57,26),(59,26),(58,28),(60,28),(57,28),(59,27)]: t.pintar(R(x,y,x+1,y+1),P(VM,1.))
# faca
t.pintar(R(5,26,15,27),H('#E4E8EA')); t.pintar(R(6,27,15,28),H('#8E979C'),.9); t.pintar(R(15,26,20,28),P(MAD,np.where(Y==26,.6,.25)))
# luz quente
q=np.exp(-(((X-14)/26)**2+((Y-14)/18)**2)); t.lab[...,0]+=.045*q-.03*(1-q); t.lab[...,2]+=.012*q
fim(t,'queijo.png',.007)
