# 4x2 "Arrozal ao amanhecer": terraços alagados espelhando o céu, cabana de palha, búfalo e lavradora.
# Cores: céu dos quadros aprovados, musgo, terra, feno, tábuas e lãs da GM.
from base27 import *
t=Tela(128,64,77); X,Y=t.xx,t.yy; r=np.random.default_rng(5)
def abre(c,a=.14,n=7):
    m=H(c) if isinstance(c,str) else c.mean(0); o=np.repeat(m[None],n,0); s=np.linspace(-1,1,n); o[:,0]+=a*s; o[:,2]+=.012*s; return o
GR=abre('#6B9A30',.17); FOL=abre(ramp('block/moss_block'),.15); TER=abre(ramp('block/dirt'),.13); PAL=abre(ramp('block/hay_block_side'),.15); PAL[:,1:]*=.72; MAD=abre(ramp('block/spruce_planks'),.15); TR=abre(ramp('block/oak_log'),.14); VM=abre(ramp('block/red_wool'),.14); BRA=ramp('block/white_wool'); CIN=abre(ramp('block/gray_wool'),.13); AZ=abre(ramp('block/blue_wool'),.13)
def R(x0,y0,x1,y1): return (X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)
HZ=H('#F8D8BC')
def hz(c,h):
    h=np.asarray(h)[...,None] if np.ndim(h)==2 else h
    return c*(1-h)+HZ*h
CEU=['#7FAFD0','#A9CBDD','#F3DFCB','#F8CFA8','#F9DB9C']
sol=(46,15)
t.lab[:]=t.rampa_campo(CEU,Y/22); t.brilho(t.elip(*sol,9,8),'#FEE98A',8,.85); t.pintar(t.elip(*sol,4.5,4.5),H('#FFF6D2'))
for cx,cy,rx in [(84,6,11),(95,8,9),(76,8,6),(18,9,9),(10,7,6),(112,12,8)]:
    t.pintar(t.suave(t.elip(cx,cy,rx,1.5),.5),H('#FFF1E2'),.8); t.pintar(t.elip(cx+1,cy+1.2,rx*.7,.7),H('#F2B99A'),.45)
# serras em camadas com neblina entre elas
for b,a,p,f,h,c in [(18,5,13,2.6,.60,.45),(22,3.2,9,2.2,.40,.45),(25,2,12,4.4,.22,.45)]:
    e=b+a*np.sin(X/p+f)+a*.4*np.sin(X/p*2.3+f*2); m=Y>e; t.pintar(m,hz(P(FOL,c+.1*np.cos(X/p+f)),np.clip(h+(Y-e)/16,0,.93)))
t.brilho(t.elip(*sol,7,6),'#FEE98A',7,.35)
# terraços: de trás para a frente
N=7; bas=[27,30.5,35,40.5,47,54.5,63]
def curva(k):
    a=1.+k*.5
    return bas[k]+a*np.sin(X/(15+k*1.7)+.9+k*.42)+a*.45*np.sin(X/(7+k)+k*1.3)+np.clip(X-84,0,99)**1.5*-.012*(1+k*.1)+np.clip(30-X,0,99)**1.5*-.012
def espelho(k):
    f=k/(N-1); c=t.rampa_campo(['#FBE3B0','#F8D0A6','#F3CDB8','#C3D3DC','#9CC2DA','#7FAFD0'],f*.95+.10*np.sin(X/19+k)+np.abs(X-sol[0])/330)
    return c
cs=[curva(k) for k in range(N)]
for k in range(N):
    c=cs[k]; f=k/(N-1); w=1+1.9*f; d=Y-c; h=.42*(1-f)**1.3
    if k==0: t.pintar(Y>c-3,hz(P(GR,.5),.35))
    t.pintar(d>=0,espelho(k))                                   # água do degrau de baixo
    # mudas de arroz em fileiras
    prox=cs[k+1] if k<N-1 else np.full_like(X,70); esp=prox-c
    par=(d>=0)&(d<w); lz=.60-.0030*np.abs(X-sol[0])
    t.pintar(par,hz(P(GR,lz-.1-.34*np.clip(d/w,0,1)+.07*np.sin(X*1.9+k)),h)); t.pintar(par&(d>w*.62),hz(P(TER,.38),h),.75)
    t.pintar((d>=-1.1)&(d<0),hz(P(GR,.93),h*.8))                 # beirada ao sol
    t.pintar((d>=w)&(d<w+1+f),P(FOL,.15),.38)                    # sombra e reflexo do barranco na água
# caminho do sol na água
AGUA=np.zeros((64,128),bool)
for k in range(N):
    c=cs[k]; w=1+1.9*k/(N-1); prox=cs[k+1]-1 if k<N-1 else np.full_like(X,64)
    ag=(Y>=c+w+.6)&(Y<prox); AGUA|=ag; g=np.exp(-((X-sol[0]-1.5*np.sin(Y*1.3))/(3+k*.9))**2); t.pintar(ag*g*.75,H('#FFF3C4'))
    # linhas de reflexo
    for _ in range(7):
        x=r.uniform(2,120); yy=int(r.integers(26,63)); t.pintar(R(int(x),yy,int(x+r.uniform(3,8)),yy+1)&ag,H('#FFFDF6'),.38)
    # mudas
    if k in (2,3,5):
        passo=3+k//2
        for x in np.arange(2+(k%2),126,passo):
            xi=int(x); y0=c[0,xi]+w+1.2; y1=prox[0,xi]
            for y in np.arange(y0+1.2,y1-.3,2.6+.3*k):
                if abs(x-sol[0])<5+k*.5 or r.uniform()<.1 or (k==3 and x>70) or (k==5 and x<60): continue
                yi=int(round(y)); al=1 if k<5 else 2
                t.pintar(R(xi,yi-al,xi+1,yi+1),P(GR,r.uniform(.35,.85))); t.pintar(R(xi,yi+1,xi+1,yi+2)&ag,P(FOL,.15),.3)
# capim nas beiradas da frente
for k in range(3,N):
    for _ in range(60):
        x=int(r.integers(1,126)); y=cs[k][0,x]; hh=r.uniform(1,1.3+k*.2); t.pintar(R(x,y-hh,x+1,y+1),P(GR,r.uniform(.55,1)))
# neblina deitada no fundo
for cx,cy,rx,al in [(22,25,17,.6),(74,26,20,.55),(112,20,15,.5),(50,29,12,.3)]: t.pintar(t.suave(t.elip(cx,cy,rx,1.6),1.1),H('#FFF1E2'),al)
# cabana de palha à direita
bx,by=96,35
t.pintar(t.suave(t.elip(bx+10,by+3,15,2),.8),P(FOL,.05),.5)
t.pintar(R(bx-4,by+1,bx+23,by+4)|t.elip(bx+9,by+3,15,2.6),P(GR,.62-.012*(X-bx)))
for x in (bx+1,bx+9,bx+17): t.pintar(R(x,by,x+2,by+3),P(MAD,.25))
t.pintar(R(bx,by-10,bx+19,by),P(MAD,np.where((X-bx)%3==2,.42,.78)-.016*(X-bx))); t.pintar(R(bx-1,by,bx+20,by+1),P(MAD,.95)); t.pintar(R(bx,by-10,bx+19,by-8),P(MAD,.05),.6)
t.pintar(R(bx+3,by-8,bx+8,by),P(MAD,.06)); t.pintar(R(bx+12,by-7,bx+16,by-3),P(MAD,.05)); t.pintar(R(bx+13,by-6,bx+16,by-3),H('#F0B45A'),.8)
tel=t.poly([(bx+5,by-21),(bx+14,by-21),(bx+24,by-8),(bx-5,by-8)]); t.pintar(tel,P(PAL,.80-.014*(X-bx)+.10*np.sin(X*2.3+Y*.4)-np.where((Y-by)%4==0,.22,0))); t.pintar(tel&(Y>=by-9),P(PAL,.12),.7); t.pintar(R(bx+4,by-22,bx+16,by-20),P(PAL,.98))
for x in range(bx-5,bx+25):
    if r.uniform()<.55: t.pintar(R(x,by-8,x+1,by-7),P(PAL,.45))
# fumacinha do café da manhã
for i in range(11): t.pintar(t.suave(t.elip(bx+15+i*.9+1.3*math.sin(i*.8),by-22-i*1.05,1.1+i*.16,1+i*.08),.5),H('#FFF6EA'),.62*(1-i/13))
# bananeira ao lado da cabana
t.pintar(t.linha([(92,38),(91,30),(90,23)],2),P(TR,.6)); 
for dx,dy in [(-11,0),(-8,-6),(-1,-9),(7,-6),(10,1),(-7,5),(6,5)]:
    L=[(90+dx*u,23+dy*u-3.0*math.sin(u*3.14)*.8) for u in np.linspace(0,1,8)]; t.pintar(t.linha(L,2),P(GR,.38 if dx>0 else .62)); t.pintar(t.linha([(a,b-.6) for a,b in L],1),P(GR,.95 if dx<4 else .7))
# búfalo com lavradora
B=["...................",
   "c..........c.......",
   "cc........cc.......",
   ".cc.bbbb.cc........",
   "..cbbbbbbc.........",
   ".eebbbbbbeebbbbbb..",
   "...bwbbwbbbbbbbbbb.",
   "...bbbbbbbbbbbbbbbb",
   "....bnnb.bbbbbbbbbd",
   "....nnnn.bbbbbbbbbd",
   ".........bbssssbbbd",
   ".........bb.bb.bb.d",
   ".........bb.bb.bb..",
   ".........bb.bb.bb.."]
def sprite(M,ox,oy,cor):
    for j,l in enumerate(M):
        for i,c in enumerate(l):
            if c!='.': t.pintar(R(ox+i,oy+j,ox+i+1,oy+j+1),cor(c,i,j))
BUF=abre('#6E625C',.15)
corb=lambda c,i,j:{'c':H('#E6DAC4'),'b':P(BUF,.72-.035*j+.012*i*(1 if i<12 else .3)),'e':P(BUF,.35),'w':H('#2B211C'),'n':P(BUF,.98),'s':P(BUF,.05),'d':P(BUF,.2)}[c]
def reflexo(ox,oy,w,h,al):   # espelha na água logo abaixo
    a=t.lab[oy-h:oy,ox:ox+w][::-1].copy(); H0=min(h,63-oy); a=a[:H0]; b=t.lab[oy:oy+H0,ox:ox+w]; g=al*AGUA[oy:oy+H0,ox:ox+w][...,None]; t.lab[oy:oy+H0,ox:ox+w]=b*(1-g)+a*g
sprite(B,58,38,corb); 
L_=["....pp....","..pppppp..","pppppppppp","...ffff...","..vvvvv...",".vvvvvvv..",".v.vvvv.v.",".v.vvvv..f","f..aaaa...","...aaaa...","...a..a...","...a..a..."]
corl=lambda c,i,j:{'p':P(PAL,1-.06*i),'f':H('#C98F68'),'v':P(VM,.85-.06*i),'a':P(AZ,.6-.06*i)}[c]
sprite(L_,22,41,corl)
t.pintar(t.linha([(31,49),(45,51),(60,46)],1),P(PAL,.35),.9)
reflexo(58,52,19,9,.42); reflexo(22,53,11,8,.42)
for a,b,y in [(64,79,52),(23,33,53)]: t.pintar(R(a,y,b,y+1)&AGUA,H('#FFFDF6'),.6); t.pintar(R(a+2,y,b-1,y+1)&~AGUA,P(FOL,.05),.6)
fim(t,'arrozal.png',.008)
