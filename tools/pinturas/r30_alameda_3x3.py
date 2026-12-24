# 3x3 "Alameda no outono": fim de tarde no parque. Copas nas lãs laranja, amarela e vermelha, troncos e banco nas tábuas da GM.
from base27 import *
t=Tela(96,96,31); X,Y=t.xx,t.yy; r=np.random.default_rng(12)
LA=ramp('block/orange_wool'); AM=ramp('block/yellow_wool'); VM=ramp('block/red_wool'); MEL=ramp('block/honey_block_top'); MAD=ramp('block/spruce_planks'); TR=ramp('block/oak_log'); CAR=ramp('block/oak_planks')
TE=ramp('block/dirt_path_top'); PED=ramp('block/stone'); MUS=ramp('block/moss_block'); PR=ramp('block/black_wool')
def R(x0,y0,x1,y1): return (X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)
vx,vy=52,50; HZ=H('#FBE3B4')
def hz(c,h): return c*(1-h)+HZ*h
t.lab[:]=t.rampa_campo(['#A9CFE6','#FEEDD7','#FEE9B0','#F8D3A4'],Y/54)
t.brilho(t.elip(vx,vy-8,12,12),'#FEE98A',9,.8)
def folhas(cx,cy,rx,ry,n,rp,h=0,tam=1.4,esc=0):
    pts=[(r.uniform(0,2*math.pi),math.sqrt(r.uniform(0,1))) for _ in range(n)]; pts.sort(key=lambda p:-p[1])
    for a,q in pts:
        x=cx+rx*q*math.cos(a); y=cy+ry*q*math.sin(a); l=.55-esc-.22*(x-cx)/rx*(1 if cx<vx else -1)*-1-.25*(y-cy)/ry+r.uniform(-.2,.2)
        c=rp[int(r.integers(len(rp)))]; t.pintar(t.elip(x,y,tam*r.uniform(.8,1.2),tam*.8),hz(P(c,np.clip(l,0,1)),h))
# bosque ao fundo
for x in range(0,97,7): folhas(x,40+r.uniform(-3,3),7,9,45,[LA,AM,MEL],.55,1.6)
t.pintar(Y>=vy,hz(P(MUS,.6),.25))
# gramado coberto de folhas
g=np.clip((Y-vy)/46,0,1); t.pintar(Y>=vy,P(MUS,.62-.25*g),1); t.pintar(Y>=vy,HZ,.0); s=np.clip(1-(Y-vy)/14,0,1)*.45; t.pintar(np.where(Y>=vy,s,0),HZ)
# caminho
lx=vx-3-(Y-vy)*.62; rx_=vx+3+(Y-vy)*.70; cam=(Y>=vy)&(X>=lx)&(X<rx_)
t.pintar(cam,hz(P(TE,.72-.3*g),0)); t.pintar(cam&((X<lx+1+g*2)|(X>=rx_-1-g*2)),P(TE,.1),.55); t.pintar(np.where(cam,s,0),HZ)
for _ in range(620):
    v=r.uniform(0,1)**.75; y=vy+2+v*46; x=r.uniform(-2,98); dentro=lx[min(95,int(y)),0]<x<rx_[min(95,int(y)),0]
    if dentro and r.uniform()<.62: continue
    c=[LA,AM,VM,MEL][int(r.integers(4))]; k=.6+v*1.1; t.pintar(t.elip(x,y,k,k*.55),hz(P(c,r.uniform(.25,.95)),.4*(1-v)))
# sombras compridas das árvores vindo em nossa direção
def arvore(x,base,w,h,rp,topo,rxc,ryc,cy,n):
    lado=1 if x<vx else -1
    sx=x+(x-vx)*.55; t.pintar(t.suave(t.poly([(x-w/2,base-1),(x+w/2,base-1),(sx+w,97),(sx-w,97)])&(Y>=base-1),.8),P(MAD,.05),.30*(1-h))
    m=(Y>=topo)&(Y<base)&(np.abs(X+.5-x-np.sin(Y/9+x)*w*.10)<w/2+np.clip(Y-base+4,0,4)*w*.09); u=(X+.5-x)/w+.5
    lz=(u if lado>0 else 1-u); t.pintar(m,hz(P(TR,.12+.6*lz+((np.sin(X*2.1+np.sin(Y/5)*2)+np.sin(Y*.9+X))*.05)),h))
    for d in (-1,1): t.pintar(t.linha([(x,cy+ryc*.75),(x+d*rxc*.55,cy)],max(1,int(w*.35))),hz(P(TR,.3),h))
    folhas(x,cy,rxc,ryc,n,rp,h,1.2+w*.09,.06); 
arvore(41,55,2.2,.42,[AM,MEL],30,8,9,30,60); arvore(63,55,2.2,.42,[LA,MEL],30,8,9,30,60)
arvore(32,62,4,.24,[LA,LA,MEL],22,12,12,24,120); arvore(73,62,4,.24,[AM,MEL],22,12,12,23,120)
# poste de luz
t.pintar(R(26,40,27,71),P(PR,.35)); t.pintar(R(25,69,28,72),P(PR,.25)); t.brilho(t.elip(26.5,37.5,3,3),'#FEC249',3,.75); t.pintar(R(25,35,28,40),H('#FEE98A')); t.pintar(R(24,34,29,35)|R(25,40,28,41)|R(26,33,27,34),P(PR,.3))
arvore(13,78,8,.05,[VM,LA,LA],8,22,17,15,260); arvore(88,80,9,.05,[LA,AM,LA],8,22,18,14,280)
folhas(50,0,34,9,170,[LA,VM,MEL],.05,1.9,.1)
# banco
bx,by=66,68
t.pintar(t.elip(bx+7,by+9,9,1.4),P(MAD,0),.4)
for i,v in [(0,.85),(3,.7)]: t.pintar(R(bx,by-4+i,bx+15,by-2+i),P(CAR,v)); t.pintar(R(bx,by-3+i,bx+15,by-2+i),P(CAR,v-.35),.7)
t.pintar(R(bx-1,by+2,bx+16,by+4),P(CAR,.95)); t.pintar(R(bx-1,by+4,bx+16,by+5),P(CAR,.25))
for x in (bx+1,bx+13): t.pintar(R(x,by-5,x+1,by+3)|R(x,by+5,x+1,by+9),P(PR,.35))
# livro e cachecol esquecidos no banco
t.pintar(R(bx+3,by,bx+7,by+2),P(ramp('block/blue_wool'),.6)); t.pintar(R(bx+3,by+1,bx+7,by+2),P(ramp('block/white_wool'),.8))
t.pintar(R(bx+10,by-5,bx+12,by+3),P(VM,.75)); t.pintar(R(bx+10,by-3,bx+12,by-2)|R(bx+10,by+1,bx+12,by+2),P(ramp('block/white_wool'),.85))
# folhas caindo
for x,y in [(47,26),(57,34),(44,43),(60,20),(52,58),(37,48),(56,46),(48,36)]:
    c=[LA,VM,AM][(x+y)%3]; t.pintar(R(x,y,x+2,y+1)|R(x+(y%2),y+1,x+1+(y%2),y+2),P(c,.7))
fim(t,'outono.png')
