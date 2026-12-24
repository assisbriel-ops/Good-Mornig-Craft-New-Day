# 2x1 "Bicicleta na ruazinha": parede caiada ao sol, janela azul, primavera em flor e a cestinha cheia.
# Cores: terracota branca e amarela, lãs azul, rosa e vermelha, pedra e tábuas da GM.
from base27 import *
t=Tela(64,32,37); X,Y=t.xx,t.yy; r=np.random.default_rng(9)
def abre(c,a=.14,n=7,k=1.):
    m=(H(c) if isinstance(c,str) else c.mean(0)).copy(); m[1:]*=k; o=np.repeat(m[None],n,0); s=np.linspace(-1,1,n); o[:,0]+=a*s; o[:,2]+=.012*s; return o
PAR=abre('#EBD6B4',.11); AZ=abre(ramp('block/blue_wool'),.14,k=.7); AZ[:,0]+=.08; ROS=abre(ramp('block/magenta_wool'),.16,k=.75); ROS[:,0]+=.08; GR=abre('#6B9A30',.17); VM=abre(ramp('block/red_wool'),.14,k=.95); PED=abre('#A79C90',.15); MAD=abre(ramp('block/spruce_planks'),.15); CAR=abre(ramp('block/oak_planks'),.15); BRA=ramp('block/white_wool'); TER=abre(ramp('block/terracotta'),.14); AM=abre(ramp('block/yellow_wool'),.12); TIJ=abre(ramp('block/bricks'),.14)
def R(x0,y0,x1,y1): return (X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)
a=np.random.default_rng(2).uniform(0,1,(8,12)); n1=np.array(Image.fromarray((a*255).astype(np.uint8)).resize((96,64),Image.BICUBIC))[:32,:64]/255.
t.pintar(Y>=0,P(PAR,.62+.35*(n1-.5)+.12*np.cos((X-24)/22)))
# reboco caído com tijolo
for cx,cy,w,h in [(3,20,4.5,2.6),(43,4,4,2)]:
    m=t.elip(cx,cy,w,h)&(n1>.1); t.pintar(m,P(TIJ,.62-.30*((Y%3)==0)-.22*(((X+(Y//3)*2)%5)==0))); t.pintar(np.roll(m,1,0)&~m,P(PAR,1.)); 
# barrado e calçada
t.pintar(R(0,24,64,26),P(TER,.60)); t.pintar(R(0,24,64,25),P(TER,.85))
t.pintar(Y>=26,P(PED,.66-.045*(Y-26))); 
for y,o in [(27,0),(29,3),(31,1)]: t.pintar((Y==y),P(PED,.18),.55); t.pintar((Y>y)&(Y<y+2)&((X+o)%7==0),P(PED,.18),.5)
for _ in range(14):
    x,y=int(r.integers(1,60)),int(r.choice([26,28,30])); t.pintar(R(x,y,x+int(r.integers(2,5)),y+1),P(PED,r.uniform(.6,1.)),.6)
t.pintar(Y==26,P(PED,.05),.5)
# janela com venezianas
t.pintar(R(6,4,18,18),P(PAR,.02),.35); t.pintar(R(7,4,17,17),P(BRA,.9)); t.pintar(R(8,5,16,16),t.rampa_campo(['#2F4B5C','#456B80','#7FA9BA'],(Y-5)/11)); t.pintar(R(8,5,9,14)|R(15,5,16,14),P(BRA,.85)); t.pintar((R(11,5,13,16)&(X==11))|R(8,10,16,11),P(BRA,.95))
for x,s in ((2,1),(17,0)): t.pintar(R(x,4,x+5,17),P(AZ,np.where(Y%2==0,.80,.45)-.03*(X-x))); t.pintar(R(x,4,x+1,17)|R(x+4,4,x+5,17)|R(x,4,x+5,5)|R(x,16,x+5,17),P(AZ,.68))
t.pintar(R(5,17,19,18),P(PED,.95)); t.pintar(R(5,18,19,19),P(PAR,0),.6)
# gerânios no peitoril
t.pintar(R(7,14,17,17),P(TER,.7-.04*(X-7))); t.pintar(R(7,14,17,15),P(TER,.95))
for x in range(6,18): h=int(r.integers(1,4)); t.pintar(R(x,14-h,x+1,14),P(GR,r.uniform(.25,.8)))
for x,y in [(7,11),(10,12),(12,10),(15,11)]: t.pintar(R(x,y,x+2,y+2),P(VM,.6)); t.pintar(R(x,y,x+1,y+1),P(VM,1))
# porta azul à direita
arc=lambda w:((np.abs(X+.5-53)<w)&(Y>=9)&(Y<26))|(t.elip(53,9,w,w*.9)&(Y<9))
t.pintar(arc(7),P(PED,.85-.03*(X-46)-.2*((Y%4)==0))); t.pintar(arc(5),P(AZ,.62-.03*(X-48)-.22*((X%3)==0))); t.pintar(arc(5)&((Y==12)|(Y==19)),P(AZ,.15),.7); t.pintar(R(50,15,51,17),P(AM,.9)); t.pintar(R(52,8,55,10),H('#2F4B5C')); t.pintar(R(46,25,60,27),P(PED,np.where(Y==25,1.,.45)))
# primavera caindo pelo canto
def flor(cx,cy,rx,ry,n):
    for _ in range(n):
        a,q=r.uniform(0,6.28),math.sqrt(r.uniform()); x=cx+rx*q*math.cos(a); y=cy+ry*q*math.sin(a); l=.62-.25*(x-cx)/rx-.25*(y-cy)/ry+r.uniform(-.2,.2); rp=GR if r.uniform()<.26 else ROS; t.pintar(t.elip(x,y,1.25,1.),P(rp,np.clip(l,0,1)))
t.pintar(t.suave(t.elip(48,5,15,6),1.),P(PAR,0),.35)
t.pintar(t.linha([(63,26),(62,14),(60,4)],2),P(MAD,.5))
flor(60,8,5,8,130); flor(50,2,14,3.2,190); flor(38,2,5,3,60); flor(35,5,1.5,3,16); flor(44,5,2,3,24); flor(61,18,3,4,40)
t.pintar(R(58,22,62,27)&~(R(58,26,59,27)|R(61,26,62,27)),P(TER,.72-.09*(X-58))); t.pintar(R(57,21,63,22),P(TER,.95))
for _ in range(22): t.pintar(t.elip(60+r.normal(0,1.7),19.5-abs(r.normal(0,1.6)),1,.9),P(GR,r.uniform(.2,1)))
# ---- bicicleta: rodas nos eixos (26,22) e (40.5,22) ----
A,B=(25.5,22.5),(40.5,22.5); Rr=5.2
def anel(c,rr,w=.55,dx=0,dy=0): return np.abs(np.hypot(X+.5-c[0]-dx,Y+.5-c[1]-dy)-rr)<w
quadro=[((40,22),(36,14)),((36,14),(30,14)),((30,15),(33,22)),((33,22),(36,15)),((25,22),(30,14)),((25,22),(33,22))]
somb=anel(A,Rr,.6,2,1)|anel(B,Rr,.6,2,1)
for a_,b_ in quadro: somb|=t.linha([(a_[0]+2,a_[1]+1),(b_[0]+2,b_[1]+1)],1)
t.pintar(somb&(Y<26),P(PAR,0)-np.array([.05,0,-.01]),.45); t.pintar(t.suave(t.elip(34,28,12,.9),.4),P(PED,0),.6)
for c in (A,B):
    for g in range(4): q=g*math.pi/4+.3; t.pintar(t.linha([(c[0]-.5-4*math.cos(q),c[1]-.5-4*math.sin(q)),(c[0]-.5+4*math.cos(q),c[1]-.5+4*math.sin(q))],1),H('#FFF6E4'),.55)
    t.pintar(anel(c,Rr,.62),H('#3A3638')); t.pintar(anel(c,Rr-1.1,.4),H('#D8D2C6'),.55); t.pintar(R(int(c[0]),int(c[1]),int(c[0])+1,int(c[1])+1),P(BRA,.6))
for a_,b_ in quadro: t.pintar(t.linha([a_,b_],1),P(VM,.68))
t.pintar(t.linha([(36,14),(30,14)],1),P(VM,.95)); t.pintar(R(32,21,35,24),P(PED,.25)); t.pintar(R(33,22,34,23),P(PED,.9)); t.pintar(R(34,24,37,25)|R(30,20,33,21),H('#3A3638'))
t.pintar(R(30,12,31,15),P(PED,.8)); t.pintar(R(28,11,33,12)|R(28,12,31,13),P(MAD,.55)); t.pintar(R(28,11,33,12),P(MAD,.85))
t.pintar(t.linha([(36,14),(35,10)],1),P(PED,.85)); t.pintar(R(33,9,37,10),P(PED,.95)); t.pintar(R(32,9,34,11),P(MAD,.5))
# cestinha com flores e pão
t.pintar(R(37,12,44,17)&~(R(37,16,38,17)|R(43,16,44,17)),P(CAR,np.where((X+Y)%2==0,.9,.5))); t.pintar(R(37,12,44,13),P(CAR,1.))
t.pintar(t.linha([(42,12),(45,6)],2),P(ramp('block/orange_terracotta'),.85)); t.pintar(t.linha([(42,12),(45,6)],1),P(CAR,1.))
for x,y,rp in [(37,10,AM),(39,9,VM),(38,8,ROS),(41,10,AM),(40,7,AM)]: t.pintar(R(x-1,y+1,x+2,y+3)&(Y<12),P(GR,.45)); 
for x,y,rp in [(37,10,AM),(39,9,VM),(37,8,BRA),(41,9,AM),(40,7,VM)]: t.pintar(R(x,y,x+2,y+2),P(rp,.65)); t.pintar(R(x,y,x+1,y+1),P(rp,1))
# vasos e pétalas no chão
for x,y in [(52,28),(58,30),(43,30),(61,27),(48,29),(37,30),(55,31),(20,29),(9,28)]: t.pintar(R(x,y,x+1,y+1),P(ROS,.8))
# luz da tarde em diagonal
s=np.clip((X*.55+Y-20)/22,0,1); t.lab[...,0]-=.05*s; t.lab[...,0]+=.03*(1-s); t.lab[...,2]+=.008*(1-s)
fim(t,'bicicleta.png',.007)
