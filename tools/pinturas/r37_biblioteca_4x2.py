# 4x2 "Biblioteca na chuva": fim de tarde chuvoso, estante até o teto, gato no banco da janela, poltrona e abajur aceso.
# Cores: tábuas, lãs, terracotas, musgo e livros da GM.
from base27 import *
t=Tela(128,64,61); X,Y=t.xx,t.yy; r=np.random.default_rng(8)
def abre(c,a=.14,n=7):
    m=H(c) if isinstance(c,str) else c.mean(0); o=np.repeat(m[None],n,0); s=np.linspace(-1,1,n); o[:,0]+=a*s; o[:,2]+=.012*s; return o
MAD=abre(ramp('block/spruce_planks'),.15); CAR=abre(ramp('block/oak_planks'),.15); BRA=ramp('block/white_wool'); LAR=abre(ramp('block/orange_wool'),.15)
VM=abre(ramp('block/red_wool'),.14); AZ=abre(ramp('block/blue_wool'),.13); VD=abre(ramp('block/green_wool'),.14); AM=abre(ramp('block/yellow_wool'),.13); CI=abre(ramp('block/cyan_terracotta'),.14); TE=abre(ramp('block/terracotta'),.14); RX=abre(ramp('block/purple_terracotta'),.14); CR=abre(ramp('block/white_terracotta'),.12); FOL=ramp('block/moss_block'); OU=abre('#DDBB78',.14)
for q in (VM,AZ,VD,AM): q[:,1:]*=.80; q[:,0]+=.02
def R(x0,y0,x1,y1): return (X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)
# fundo da estante
t.pintar(Y>=0,P(MAD,.24+.05*np.sin(X*.9)))
livros=[VM,AZ,VD,AM,CI,TE,RX,CR,TE,VD,VM]
def prateleira(x0,x1,y0,y1):
    x=x0
    while x<x1:
        q=r.uniform()
        if q<.07 and x1-x>6:      # livros deitados
            h=int(r.integers(2,5)); w=6
            for k in range(h):
                c=livros[int(r.integers(len(livros)))]; o=int(r.integers(0,2)); t.pintar(R(x+o,y1-1-k,x+w,y1-k),P(c,.7-.05*k)); t.pintar(R(x+w-1,y1-1-k,x+w,y1-k),P(CR,.8))
            x+=w; continue
        if q<.11: x+=int(r.integers(1,3)); continue
        w=int(r.choice([1,2,2,2,3])); w=min(w,x1-x); h=int(r.integers(max(3,y1-y0-4),y1-y0)); c=livros[int(r.integers(len(livros)))]; b=r.uniform(.42,.68)
        m=R(x,y1-h,x+w,y1); t.pintar(m,P(c,b)); t.pintar(m&(X==x),P(c,b+.24))
        if w>1:
            t.pintar(m&(X==x+w-1)&(w>2),P(c,b-.25)); 
            q=r.uniform()
            for a in ([] if q<.4 else [y1-h+1] if q<.6 else [y1-h+2,y1-h+4] if q<.75 else [y1-2]): t.pintar(m&(Y==a)&(X<x+w-(w>2)),P(OU,.5) if r.uniform()<.4 else P(c,b-.32 if b>.5 else b+.3),.85)
        x+=w
col=[(2,21),(23,42),(80,101),(103,126)]; fil=[(3,12),(14,23),(25,34),(36,45),(47,55)]
for a,b in col:
    for c,d in fil: prateleira(a,b,c,d)
prateleira(44,78,3,9)
# madeira da estante
for y in (1,12,23,34,45): 
    m=(R(0,y,43,y+2)|R(79,y,128,y+2)); t.pintar(m,P(MAD,np.where(Y==y,.85,.38)))
    n=(R(0,y+2,43,y+3)|R(79,y+2,128,y+3)); t.pintar(n,P(MAD,0),.65)
for x in (0,21,42,78,101,126): t.pintar(R(x,0,x+2,56),P(MAD,np.where(X==x,.8,.4)))
t.pintar(R(43,9,79,11),P(MAD,np.where(Y==9,.9,.4))); t.pintar(R(43,1,79,3),P(MAD,.7))
# janela grande com chuva
jx0,jx1,jy0,jy1=46,76,12,42
t.pintar(R(44,11,78,46),P(CAR,.45)); t.pintar(R(44,11,45,46)|R(44,11,78,12),P(CAR,.75))
v=R(jx0,jy0,jx1,jy1); t.pintar(v,t.rampa_campo(['#5E7F96','#86A7B8','#B4C9CF','#A9BFBF'],(Y-jy0)/26))
for k,(b,h,cr) in enumerate([(30,.6,.5),(34,.3,.4)]):
    m=v&(Y>b+2*np.sin(X/3.+k*2)+1.2*np.sin(X/1.4)); t.pintar(m,P(FOL,cr)*(1-h)+H('#A9BFBF')*h)
# casinha com luz ao longe
t.pintar(R(63,31,70,36),H('#8E9AA0')); t.pintar(t.poly([(61,31),(66,27),(71,31)]),H('#8A5358')); t.brilho(R(65,32,67,34),'#FEC249',2,.7); t.pintar(R(65,32,67,34),H('#FEE98A'))
for _ in range(58):
    x=int(r.integers(jx0,jx1)); y=int(r.integers(jy0,jy1-3)); h=int(r.integers(2,5)); t.pintar(R(x,y,x+1,y+h)&v,H('#E3EEF1'),r.uniform(.22,.55))
for _ in range(12): 
    x=int(r.integers(jx0,jx1)); y=int(r.integers(jy0,jy1)); t.pintar(R(x,y,x+1,y+1)&v,H('#F4FAFB'),.8)
t.pintar((R(60,jy0,62,jy1)|R(jx0,22,jx1,23)|R(jx0,32,jx1,33))&v,P(CAR,.6)); t.pintar(R(60,jy0,61,jy1),P(CAR,.85))
# cortinas
for a,b,s in [(44,51,1),(71,78,-1)]:
    e=np.clip((Y-26)/18,0,1)*2; m=(Y>=11)&(Y<46)&((X>=a)&(X<b-e) if s>0 else (X>=a+e)&(X<b)); t.pintar(m,P(VM,.52+.28*np.sin(X*1.7+Y*.04)-.08*(Y>40))); t.pintar(m&(Y==36),P(OU,.7))
t.pintar(R(43,10,79,12),P(OU,np.where(Y==10,.8,.35)))
# banco da janela, almofadas
t.pintar(R(43,46,79,56),P(CAR,.5)); 
for x in (44,56,67): t.pintar(R(x,49,x+11,55),P(CAR,.36)); t.pintar(R(x,49,x+11,50)|R(x,49,x+1,55),P(CAR,.12)); t.pintar(R(x+5,51,x+7,52),P(OU,.9))
t.pintar(R(42,43,80,47),P(CI,np.where(Y<44,.9,.55)-np.where(Y==46,.3,0)))
def almof(x,y,w,h,c):
    m=R(x,y,x+w,y+h)&~(((X==x)|(X==x+w-1))&((Y==y)|(Y==y+h-1))); t.pintar(m,P(c,.85-.05*(X-x)-.05*(Y-y))); 
almof(45,36,8,8,AM); almof(50,38,7,6,CR); t.pintar(R(50,40,57,41),P(VM,.6)); 
# gato enrolado dormindo
G=["..........o..o..",
   ".....ooooooooo..",
   "...ooomoomoooo..",
   "..oomoomoooozoz.",
   ".ooomoomooooowo.",
   ".oooooooottwww..",
   "..tttttttttoo..."]
cor={'o':P(LAR,.72),'m':P(LAR,.22),'z':H('#4B2E1C'),'w':P(BRA,.95),'t':P(LAR,.9)}
for j,l in enumerate(G):
    for i,c in enumerate(l):
        if c!='.': t.pintar(R(59+i,37+j,60+i,38+j),cor[c]-np.array([.012*j,0,0]) if c in 'ot' else cor[c])
# chão e tapete
t.pintar(Y>=56,P(CAR,.42+np.where((Y-56)%3==2,-.22,0)+np.where((X+((Y-56)//3)*17)%31==0,-.25,0))); t.pintar(Y==56,P(MAD,0),.5)
m=t.elip(72,59.6,41,2.9); t.pintar(m,P(VM,.45)); t.pintar(m&~t.elip(72,59.6,39,2.2),P(CR,.7)); t.pintar(t.elip(72,59.6,30,1.2),P(AZ,.7))
# escada de correr
t.pintar(R(0,13,43,14),P(OU,.55))
for a,b in [((29,11),(22,60)),((37,11),(30,60))]:
    t.pintar(t.linha([(a[0]+1,a[1]),(b[0]+1,b[1])],1),P(MAD,0),.6); t.pintar(t.linha([a,b],2),P(CAR,.85)); t.pintar(t.linha([(a[0]+1,a[1]),(b[0]+1,b[1])],1),P(CAR,.5))
for y in range(17,58,6):
    x=29-(y-11)/7; t.pintar(R(int(x)+2,y,int(x)+9,y+1),P(CAR,.95)); t.pintar(R(int(x)+2,y+1,int(x)+9,y+2),P(MAD,.1),.7)
# globo e planta nas prateleiras
t.pintar(R(5,25,16,34),P(MAD,.2)); t.pintar(t.elip(10.5,28.8,4,4),P(ramp('block/light_blue_wool'),.75-.06*(X-8))); 
for a in [(9,27.5,1.8,1.4),(12,30,1.4,1.6)]: t.pintar(t.elip(*a),P(VD,.75))
t.pintar(R(10,33,11,34)|R(8,33,13,34),P(OU,.7)); t.pintar(((np.abs(np.hypot(X+.5-10.5,Y+.5-28.8)-4.7)<.5)&(X>11)),P(OU,.8))
t.pintar(R(84,14,96,23),P(MAD,.2)); t.pintar(R(87,18,93,23),P(CR,.95-.10*(X-87))); t.pintar(R(86,18,94,19),P(CR,1))
for _ in range(60):
    x=90+r.normal(0,2.6); y=16+r.normal(0,1.3); t.pintar(t.elip(x,y,1.1,.9)&(Y>13),P(FOL,r.uniform(.25,1)))
for x0,n in [(85,14),(95,20)]:
    x=x0
    for k in range(n):
        x+=r.choice([-1,0,0,1])*.6; t.pintar(R(int(x),17+k,int(x)+1,18+k),P(FOL,.3)); 
        if k%2: s=1 if k%4==1 else -1; t.pintar(R(int(x)+min(s,0),17+k,int(x)+min(s,0)+2,18+k),P(FOL,.85))
# abajur de pé
t.pintar(R(118,30,119,60),P(OU,.45)); t.pintar(R(115,59,122,61),P(OU,.35)); t.pintar(R(115,59,122,60),P(OU,.75))
# poltrona verde de frente para a janela
sh=t.elip(101,60.5,16,2); t.pintar(sh,P(MAD,0),.5)
enc=t.poly([(97,35),(112,35),(115,38),(115,56),(94,56),(94,38)]); t.pintar(enc,P(VD,.62-.03*(Y-35)+.012*(X-104)))
for x,y in [(99,39),(104,39),(109,39),(101,43),(107,43)]: t.pintar(R(x,y,x+1,y+1),P(VD,.05)); t.pintar(R(x,y-1,x+1,y),P(VD,.9))
t.pintar(enc&(Y<36.5),P(VD,.95))
t.pintar(R(95,47,114,52),P(VD,np.where(Y==47,.95,.7))); t.pintar(R(93,52,116,58),P(VD,.36)); t.pintar(R(93,52,116,53),P(VD,.08))
for a in (90,113): 
    m=R(a,44,a+6,58)&~((Y==44)&((X==a)|(X==a+5))); t.pintar(m,P(VD,.72-.022*(Y-44)-.05*(X-a))); t.pintar(m&(Y<46),P(VD,.95))
for x in (91,115): t.pintar(R(x,58,x+2,61),P(MAD,.25))
# manta xadrez no braço e livro aberto no assento
m=R(89,43,97,53); t.pintar(m,P(VM,.7-.02*(Y-43))); t.pintar(m&((X%3==1)|(Y%3==1)),P(CR,.75),.75); t.pintar(R(89,53,97,54)&(X%2==0),P(CR,.7))
t.pintar(t.poly([(99,49),(104,50),(109,49),(109,51),(104,52),(99,51)]),P(BRA,.95)); t.pintar(R(104,50,105,53),P(MAD,.3)); t.pintar(R(99,52,110,53),P(AZ,.6)); 
# mesinha com chá
t.pintar(R(78,49,88,51),P(CAR,np.where(Y==49,1,.5))); t.pintar(R(82,51,84,60),P(CAR,.45)); t.pintar(R(79,60,87,61),P(CAR,.3))
t.pintar(R(80,45,85,49),P(BRA,.95)); t.pintar(R(84,45,85,49),P(BRA,.2)); t.pintar(R(85,46,86,48),P(BRA,.6)); t.pintar(R(80,47,84,48),P(AZ,.65)); t.pintar(R(80,45,84,46),P(TE,.5))
for i,x in enumerate([82,82,83,83,82,81,81,82]): t.pintar(t.suave(R(x,44-i,x+1,45-i),.45),H('#FFFDF6'),.95-.1*i)
# pilha de livros no chão
for k,(c,w) in enumerate([(AZ,10),(AM,8),(VM,9),(CI,7)]): t.pintar(R(5+k%2,60-2*k,5+k%2+w,62-2*k),P(c,np.where(Y==60-2*k,.85,.5))); t.pintar(R(4+k%2+w,60-2*k,5+k%2+w,62-2*k),P(CR,.8))
# luz: penumbra da sala, clarão frio da janela, calor do abajur
esc=np.clip(np.hypot((X-114)/62,(Y-30)/50),0,1); jan=np.exp(-(((X-61)/22)**2+((Y-34)/20)**2)); vm=(R(46,12,76,42))
t.lab[...,0]-=np.where(vm,0,.13*esc*(1-.7*jan)); t.lab[...,2]-=np.where(vm,0,.018*esc)
q=np.exp(-(((X-119)/26)**2+((Y-28)/22)**2)); t.lab[...,0]+=.10*q; t.lab[...,1]+=.012*q; t.lab[...,2]+=.045*q
cup=t.poly([(115,20),(121,20),(124,30),(112,30)]); t.brilho(cup,'#FEC249',4,.55); t.pintar(cup,t.rampa_campo(['#F0B45A','#FEE0A0','#FFF3C4'],(Y-20)/10)); t.pintar(cup&(Y==30),P(OU,.6)); t.pintar(cup&(Y==20),P(OU,.6))
fim(t,'biblioteca.png',.008)
