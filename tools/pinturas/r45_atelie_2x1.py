# 2x1 "Mesa do ateliê": pincéis, tintas e o quadro da casa no morro ainda secando no cavalete, luz de manhã.
# Cores: terracota branca, tábuas, lãs e a própria casa no morro da GM.
from base27 import *
t=Tela(64,32,29); X,Y=t.xx,t.yy; r=np.random.default_rng(3)
def abre(c,a=.14,n=7,k=1.):
    m=(H(c) if isinstance(c,str) else c.mean(0)).copy(); m[1:]*=k; o=np.repeat(m[None],n,0); s=np.linspace(-1,1,n); o[:,0]+=a*s; o[:,2]+=.012*s; return o
MAD=abre(ramp('block/spruce_planks'),.15); CAR=abre(ramp('block/oak_planks'),.15); BRA=abre('#EDE6DA',.12); PAR=abre('#C9D2C6',.10); AZ=abre(ramp('block/blue_wool'),.15,k=.8); VM=abre(ramp('block/red_wool'),.15); AM=abre(ramp('block/yellow_wool'),.14); GR=abre('#6B9A30',.16); LAR=abre(ramp('block/orange_wool'),.14); TER=abre(ramp('block/terracotta'),.14); MET=abre('#A7ADB2',.17); VID=abre('#A9CBDD',.12)
def R(x0,y0,x1,y1): return (X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)
t.pintar(Y>=0,P(PAR,.60+.10*np.cos((X-10)/18)-.01*Y))
# quadrado de sol da janela na parede, com a sombra do caixilho
sol=t.poly([(23,1),(43,1),(49,17),(29,17)]); t.pintar(sol,H('#FFF1C9'),.62); t.pintar(t.linha([(33,1),(39,17)],1)|t.linha([(26,8),(46,8)],1),P(PAR,.45),.8)
# mesa manchada de tinta
t.pintar(Y>=22,P(CAR,.72-.03*(Y-22)-.20*((Y==25)|(Y==29))+.05*np.sin(X/4+Y))); t.pintar(Y==22,P(CAR,1.))
for x,y,rp in [(8,28,AZ),(31,30,VM),(59,25,GR),(22,24,LAR),(49,30,AZ)]: t.pintar(R(x,y,x+2,y+1)|R(x+1,y+1,x+2,y+2),P(rp,.6),.8)
def sombra(cx,cy,rx,ry): t.pintar(t.suave(t.elip(cx,cy,rx,ry),.6),P(MAD,.05),.5)
# cavaletinho com a casa no morro
sombra(13,24,11,1.4)
t.pintar(t.linha([(4,25),(8,3)],1)|t.linha([(21,25),(17,3)],1)|t.linha([(12,0),(12,24)],1),P(CAR,.35))
t.pintar(R(3,2,22,21),P(MAD,.1),.35); t.pintar(R(2,2,21,21),P(BRA,.95)); q=Image.open(REPO+'assets/minecraft/textures/painting/pointer.png').convert('RGB').crop((4,4,124,124)).resize((17,17),Image.BOX); a=oklab(np.array(q).reshape(-1,3).astype(float)).reshape(17,17,3)
t.lab[3:20,3:20]=a
t.pintar(R(8,8,15,11),H('#B4D3E4')); t.pintar(R(7,7,16,8),P(VM,.45)); t.pintar(R(11,8,12,11),P(MAD,.4))
for x in (9,13): t.pintar(R(x,8,x+1,10),H('#FFFDF6')); t.pintar(R(x,9,x+1,10),H('#456B80'))
# parte de baixo ainda sem pintar: só o traço
for y in range(15,20):
    for x in range(3,20):
        if x>9+ (19-y)*1.6: t.lab[y,x]=P(BRA,.90)
t.pintar(t.linha([(17,14),(18,19)],1),P(MAD,.7),.6); 
t.pintar(R(1,21,22,23),P(CAR,np.where(Y==21,.95,.45))); 
# pote de vidro com pincéis
sombra(33,24.5,6,1.3)
for (x0,y0),(x1,y1),rp,cb in [((29,14),(26,4),AZ,MAD),((31,14),(30,2),VM,CAR),((32,14),(34,3),AM,MAD),((33,14),(38,5),GR,CAR)]:
    t.pintar(t.linha([(x0,y0),(x1,y1)],1),P(cb,.75)); f=.22; t.pintar(t.linha([(x1,y1),(x1+(x0-x1)*f,y1+(y0-y1)*f)],2),P(rp,.6)); t.pintar(t.linha([(x1+(x0-x1)*.28,y1+(y0-y1)*.28),(x1+(x0-x1)*.36,y1+(y0-y1)*.36)],1),P(MET,.9))
v=R(28,12,36,24)&~(R(28,23,29,24)|R(35,23,36,24)); t.pintar(v,P(VID,.75-.05*(X-28)),.72); t.pintar(v&(Y>=17),t.rampa_campo(['#7FA6C4','#5F86AE'],(Y-17)/6),.8); t.pintar(v&(Y==17),H('#CFE4EE'),.8); t.pintar(R(29,13,30,22),H('#FFFFFF'),.7); t.pintar(R(27,11,37,12),P(VID,1.)); t.pintar(R(35,13,36,23),P(VID,.1),.5)
# paleta de madeira clara, vista de cima em perspectiva
PL=["....ppppppppppp....",
    "..pprrpooppaappggp.",
    ".ppprrpooppaappggpp",
    "pppppppppppppppppbb",
    "ppmmmppnnppp##pppbb",
    ".pppppppppppp#pppp.",
    "..ppppppp..pppppp.."]
PC=abre('#D9B27C',.13); sombra(48,30,10,1.2)
CP={'r':VM,'o':LAR,'a':AM,'g':GR,'b':AZ,'m':VM,'n':GR}
for k,l in enumerate(PL):
    for i_,c in enumerate(l):
        if c=='.': continue
        px_=R(38+i_,23+k,39+i_,24+k)
        if k==6 or PL[k+1][i_]=='.': t.pintar(R(38+i_,24+k,39+i_,25+k),P(PC,.02))
        t.pintar(px_,P(PC,.88-.022*i_-.04*k) if c=='p' else P(MAD,.25) if c=='#' else H('#EFA79B') if c=='m' else H('#A9C48A') if c=='n' else P(CP[c],1. if (i_==0 or l[i_-1]!=c) and k in (1,3) else .6))
# pincel apoiado
t.pintar(t.linha([(25,30),(35,27)],1),P(MAD,.75)); t.pintar(R(35,26,37,27),P(MET,.95)); t.pintar(R(37,25,39,27),P(VM,.7))
# caneca de esmalte com pano e margaridas, tubos de tinta
sombra(56,22.8,4.5,1.2)
c=R(52,13,59,22); t.pintar(c,P(BRA,.95-.075*(X-52))); t.pintar(R(52,13,59,14),P(AZ,.55)); t.pintar(R(59,15,61,16)|R(60,15,61,20)|R(59,19,61,20),P(BRA,.45))
for x,y,xx in [(53,8,55),(56,5,56),(59,8,57),(55,10,55)]: t.pintar(t.linha([(x,y),(xx,13)],1),P(GR,.45))
t.pintar(R(51,10,53,11)|R(58,11,60,12)|R(57,9,58,10),P(GR,.75))
for x,y in [(53,7),(56,4),(59,7),(55,10)]:
    for dx,dy in [(0,-1),(-1,0),(1,0),(0,1)]: t.pintar(R(x+dx,y+dy,x+dx+1,y+dy+1),H('#FFFDF6') if dx+dy<1 else H('#DDE2E2'))
    t.pintar(R(x,y,x+1,y+1),P(AM,.8))
for x,y,rp in [(20,25,AZ),(11,27,AM),(56,29,VM)]:
    t.pintar(R(x,y+2,x+7,y+3),P(MAD,0),.45); t.pintar(R(x,y,x+6,y+2),P(MET,np.where(Y==y,1.,.45))); t.pintar(R(x+2,y,x+5,y+2),P(rp,np.where(Y==y,.85,.5))); t.pintar(R(x-1,y,x,y+2),P(MAD,.25)); 
fim(t,'atelie.png',.007)
