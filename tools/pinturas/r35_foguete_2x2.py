# 2x2 "Foguete no amanhecer", refeito: a base de lançamento ao longe, refletida no alagado. Vermelho e branco das lãs GM, céu da alameda e do navio.
from base27 import *
t=Tela(64,64,53); X,Y=t.xx+.5,t.yy+.5; r=np.random.default_rng(14); hz=46
def R(x0,y0,x1,y1): return (t.xx>=x0)&(t.xx<x1)&(t.yy>=y0)&(t.yy<y1)
def rc(c,f): return t.rampa_campo(c,f)
t.lab[:]=rc(['#2C498C','#4F74B4','#8FAFD0','#F0CDB4','#FFC98A'],Y/hz)
for _ in range(26):
    x,y=int(r.integers(2,62)),int(r.integers(2,19)); t.pintar((t.xx==x)&(t.yy==y),H('#FFF2DB'),r.uniform(.25,.8)*(1-y/26))
for cx,cy,rx in [(12,27,11),(20,29,9),(55,24,10),(48,33,12),(8,36,9)]: t.pintar(t.suave(t.elip(cx,cy,rx,1.3),.6),H('#F4B89A'),.6)
# fachos dos refletores
fx=36
for a,b in ((14,-3),(58,3)): t.pintar(t.suave(t.poly([(a,hz-1),(a+1,hz-1),(fx+b+7,4),(fx+b-7,4)]),1.4),H('#FFF6D8'),.20)
t.brilho(t.elip(fx,hz-3,16,5),'#FFE3B0',6,.6)
# mata distante
m=Y>hz-3-1.3*np.sin(X/3.1)-1.2*np.sin(X/1.7+2); t.pintar(m&((X<22)|(X>50)),H('#5B6B6B'),.9)
# torre de serviço em treliça
tx=45
t.pintar(R(tx,10,tx+1,hz)|R(tx+6,10,tx+7,hz),H('#5A4A46'))
for k,y in enumerate(range(10,hz,5)):
    t.pintar(R(tx,y,tx+7,y+1),H('#7A625A')); t.pintar(t.linha([(tx,y+5),(tx+6,y)] if k%2 else [(tx,y),(tx+6,y+5)],1)&(t.yy<hz),H('#6A554E'),.8)
t.pintar(R(tx+3,4,tx+4,10),H('#5A4A46')); t.pintar(R(tx+3,3,tx+4,4),H('#FF6A5A'))
for y in (17,28,37): t.pintar(R(fx+4,y,tx,y+2),H('#7A625A')); t.pintar(R(fx+4,y,tx,y+1),H('#C9A58E'))
# foguete em três estágios
def corpo(x0,x1,y0,y1,c): m=(X>=x0)&(X<x1)&(Y>=y0)&(Y<y1); t.pintar(m,rc(c,(X-x0)/(x1-x0))); return m
B=['#FFFFFF','#F0F0F0','#D3D3D3','#A3A3A8']; V=['#DD6A5C','#C43E3E','#A12525','#751C1E']
w=lambda y:np.where(y<13,np.clip((y-5)/8,0,1)**.62*4,4.)
m=(np.abs(X-fx)<=w(Y))&(Y>=5)&(Y<hz-3); t.pintar(m,rc(B,(X-fx+4)/8)); t.pintar(m&(Y<13),rc(V,(X-fx+4)/8)); t.pintar(R(fx,2,fx+1,6),H('#8C8C8C'))
for a,b in ((19,20),(30,32)): t.pintar(m&(Y>=a)&(Y<b),H('#383838'),.85)
t.pintar(m&(Y>=32)&(Y<35),rc(V,(X-fx+4)/8)); t.pintar(m&(Y>=13)&(Y<14),H('#383838'),.6)
t.pintar(m&(Y>=22)&(Y<28)&(X<fx+1)&(X>=fx-1),rc(V,(X-fx+4)/8)); t.pintar(R(fx-1,15,fx+1,17),H('#213A71'))
for s in (-1,1): 
    bo=(np.abs(X-(fx+s*5.6))<=1.6)&(Y>=26+np.abs(X-(fx+s*5.6))*1.4)&(Y<hz-2); t.pintar(bo,rc(B,(X-(fx+s*5.6)+1.6)/3.2+.12)); t.pintar(bo&(Y<30),rc(V,(X-(fx+s*5.6)+1.6)/3.2)); t.pintar(bo&(Y>=hz-5),H('#4A4A4A'))
t.pintar(R(fx-3,hz-3,fx+3,hz-1),H('#383838'))
# plataforma e vapor
t.pintar(R(22,hz-2,58,hz+1),rc(['#9A8A84','#5E524E'],(Y-hz+2)/3)); 
for x in range(24,58,5): t.pintar(R(x,hz-1,x+1,hz+1),H('#463C39'))
for x,y,a,b,al in [(26,hz-3,6,2.6,.9),(32,hz-2,5,2.2,.85),(43,hz-3,6,2.4,.85),(20,hz-1.5,6,1.8,.7),(50,hz-2,6,1.8,.7),(14,hz-1,6,1.3,.5),(29,hz-6,3,2,.55),(42,hz-6,3,2,.5)]:
    t.pintar(t.suave(t.elip(x,y,a,b),.7),rc(['#FFF9EE','#F4DCCB','#C9B4B8'],(Y-y+b)/(2*b)),al)
for a in (14,58): t.pintar(R(a,hz-2,a+1,hz),H('#FFFFF0'))
# alagado: reflexo com ondulação
ref=t.lab.copy()
for y in range(hz+1,64):
    d=y-hz; s=max(0,int(hz-1-d*1.9)); sh=int(round(1.3*math.sin(y*1.7)+.5*math.sin(y*.6)))
    ln=np.roll(ref[s],sh,0); f=.30+.012*d; t.lab[y]=ln*(1-f)+H('#3E5F8E')*f
for _ in range(46):
    y=int(r.integers(hz+2,63)); x=r.uniform(0,62); L=r.uniform(2,6); t.pintar(R(int(x),y,int(x+L),y+1),H('#FFE3C4' if r.uniform()<.6 else '#35527F'),.30)
t.pintar(t.yy==hz+1,H('#3A4650'),.6)
# juncos escuros na frente e duas garças
for x0,n in ((5,24),(60,15)):
    for _ in range(n):
        x=x0+r.normal(0,4.4); h=r.uniform(7,18); d=r.uniform(-2.5,2.5); t.pintar(t.linha([(x,65),(x+d*.4,65-h*.6),(x+d,65-h)],1),H(['#3F4A2A','#566236','#6F7A42'][int(r.integers(3))]))
        if r.uniform()<.3: t.pintar(R(int(x+d),int(63-h),int(x+d)+1,int(67-h)),H('#5E3D1B'))
def garca(x,y,s):
    for i,j in [(0,0),(0,1),(0,2),(s*-1,3),(s*-1,4),(0,4),(s*-2,4),(s*-3,5),(s*-1,5),(s*-2,5),(0,5)]: t.pintar((t.xx==x+i)&(t.yy==y+j),H('#F7F1E6'))
    t.pintar((t.xx==x+s)&(t.yy==y),H('#E1AD4C')); 
    for j in (6,7,8): t.pintar((t.xx==x-s)&(t.yy==y+j),H('#4A4038'))
garca(20,49,1); garca(27,51,-1)
fim(t,'foguete.png',.009)
