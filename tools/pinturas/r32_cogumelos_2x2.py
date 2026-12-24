# 2x2 "Cogumelos no musgo": bem de perto, na altura do chão, com uma joaninha. Cores: blocos de cogumelo, musgo, lãs e folhas da GM.
from base27 import *
t=Tela(64,64,51); X,Y=t.xx+.5,t.yy+.5; r=np.random.default_rng(8)
CM=ramp('block/brown_mushroom_block'); HA=ramp('block/mushroom_stem'); LAM=ramp('block/mushroom_block_inside'); MUS=ramp('block/moss_block'); VD=ramp('block/green_wool')*np.array([.8,.6,.6]); VM=ramp('block/red_wool'); MAD=ramp('block/spruce_planks')
def esc(rp,c,k=1.): m=rp.mean(0); o=np.tile(m,(7,1)); o[:,0]+=np.linspace(-c,c,7); o[:,1:]*=k; return o
CP=esc(CM,.16,1.25); HS=esc(HA,.11); LM=esc(LAM,.12)
# mata ao fundo, desfocada, com luz entrando
t.lab[:]=t.rampa_campo(['#C9D68A','#8FA85A','#5E7A3C','#3F5A30'],np.hypot(X-14,Y-4)/70); 
for _ in range(26):
    x,y,R=r.uniform(0,64),r.uniform(0,46),r.uniform(2,6); t.pintar(t.suave(t.elip(x,y,R,R),1),P(VD if r.uniform()<.6 else MUS,r.uniform(.2,.95)),.35)
for x,w in [(50,6),(60,5),(34,3)]: t.pintar(t.suave((np.abs(X-x)<w/2),1),P(MAD,.35),.45)
for x,y,R in [(9,8,3.4),(19,5,2.2),(24,13,1.7),(5,18,1.8),(40,6,1.5),(31,4,2)]: t.pintar(t.elip(x,y,R,R),H('#FEF0B8'),.5)
def cogu(cx,cy,rx,alt,base,incl,larg,anel=True):
    """visto de baixo: chapéu em domo, lâminas aparecendo, haste iluminada pela esquerda"""
    ry=rx*.30; bx=cx+incl
    q=np.clip((Y-cy)/(base-cy),0,1); ex=cx+(bx-cx)*q; w=larg*(.85+.45*q**2); m=(Y>=cy)&(Y<base)&(np.abs(X-ex)<=w/2); u=(X-ex)/w+.5
    gil=((X-cx)/(rx*.97))**2+((Y-cy)/ry)**2<=1
    an=np.arctan2((Y-cy)/ry,(X-cx)/rx); t.pintar(gil,P(LM,.62-.25*(X-cx)/rx-.25*(np.floor(an*rx*.9)%2)-.3*np.clip(1-np.hypot((X-cx)/rx,(Y-cy)/ry),0,1)))
    t.pintar(m,P(HS,.95-u*.75+.08*np.sin(Y*1.3+X*2.5))); t.pintar(m&(Y<cy+ry*1.5),P(LM,0),.45)
    if anel: ay=cy+(base-cy)*.36; ax=cx+(bx-cx)*.36; a=(np.abs(X-ax)<=larg*.8)&(Y>=ay-1)&(Y<ay+2-np.abs(X-ax)*.2+(np.floor(X)%2)); t.pintar(a,P(HS,.95-(X-ax+larg*.8)/(larg*1.6)*.5)); t.pintar(m&(Y>=ay+2)&(Y<ay+3.5),P(HS,0),.5)
    cap=(((X-cx)/rx)**2+((Y-cy)/alt)**2<=1)&(Y<cy+ry*.55*np.sqrt(np.clip(1-((X-cx)/rx)**2,0,1))*-.3+1)
    nx,ny=(X-cx)/rx,(Y-cy)/alt; nz=np.sqrt(np.clip(1-nx**2-ny**2,0,1)); l=np.clip(-nx*.55-ny*.62+nz*.45,0,1)
    t.pintar(cap,P(CP,.12+.86*l)); t.pintar(cap&(ny>-.13),P(CP,.95)*.45+P(LM,.8)*.55,.55)
    for _ in range(int(rx*1.3)):
        a=r.uniform(-1,1)*.8; b=-r.uniform(.2,.85)*math.sqrt(1-a*a); s=t.elip(cx+a*rx,cy+b*alt,max(.7,rx*.075),max(.6,rx*.05))&cap; t.pintar(s,P(CP,.98),.45)
def capim(x,b,h,d,v,rp=MUS):
    p=[(x+d*(i/8)**2,b-h*i/8) for i in range(9)]; t.pintar(t.linha(p),P(rp,v)); 
    t.pintar(t.linha([(x+1,b),(x+1+d*.1,b-h*.4)]),P(rp,v-.2))
def samambaia(x,b,h,d,v):
    N=int(h/1.6)
    for i in range(N):
        f=i/N; px,py=x+d*f**1.6,b-h*f; L=(1-f)*h*.30+1; a=math.atan2(-h,d*1.6*max(f,.05)**.6)
        for s in (-1,1): e=a+s*1.05; t.pintar(t.linha([(px,py),(px+math.cos(e)*L,py+math.sin(e)*L+L*.2)]),P(VD,v+(.12 if s<0 else -.12)+r.uniform(-.05,.05)))
    t.pintar(t.linha([(x+d*(i/8)**1.6,b-h*i/8) for i in range(9)]),P(VD,v+.25))
samambaia(58,54,40,-9,.55); samambaia(4,58,34,-3,.45)
t.pintar(Y>50+2*np.sin(X/8),P(MUS,.12))
cogu(52,36,8.5,8,56,-1.5,4,False)
cogu(28,27,20,19,57,3,8)
cogu(10,43,7.5,8.5,56,2,3.6,False)
cogu(43,49,5.2,6,57,0,2.8,False)
# musgo na frente
for _ in range(520):
    x=r.uniform(0,64); y=r.uniform(52,64)+1.6*math.sin(x/7); f=np.clip((y-50)/14,0,1); t.pintar(t.elip(x,y,1.5,1),P(MUS,np.clip(.92-.6*f-x/64*.2+.13*math.sin(x*.9+y*.7)+r.uniform(-.2,.2),0,1)))
for _ in range(34):
    x=r.uniform(1,63); capim(x,r.uniform(57,65),r.uniform(5,13),r.uniform(-4,4),r.uniform(.45,.95))
# joaninha subindo no chapéu
jx,jy=33,12
t.pintar(t.elip(jx+.5,jy+1.2,3.4,1.2),CP[0],.4)
for j,l in enumerate(["..rrr..",".Rrkrr.","kRkrrkr","kkrrkrr"]):
    for i,c in enumerate(l):
        if c!='.': t.pintar((np.floor(X)==jx-3+i)&(np.floor(Y)==jy-3+j),{'r':P(VM,.6),'R':P(VM,1),'k':H('#2A1A16')}[c])
# gotas de orvalho
for x,y in [(12,29),(46,29),(18,58),(55,55)]: t.pintar((np.floor(X)==x)&(np.floor(Y)>=y)&(np.floor(Y)<y+2),H('#DDEBF2'),.85); t.pintar((np.floor(X)==x)&(np.floor(Y)==y),H('#FFFFFF'))
fim(t,'cogumelos.png')
