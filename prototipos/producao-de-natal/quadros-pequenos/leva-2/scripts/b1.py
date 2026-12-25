from lib import *
BR=abre('white_wool',.09); ESC='#2E2320'
def fundo(t,cor,a=.05):
    rp=abre(cor,a); t.pintar(t.Y>=0,P(rp,.75-.5*(t.X/t.w*.4+t.Y/t.h*.6))); return rp
def pera():
    t=T(32,32,2); X,Y=t.X,t.Y; f=fundo(t,'#EBD6B4'); GR=abre('#A9B94A',.17); MAD=abre('spruce_planks',.12); FO=abre('#6B9A30',.14)
    t.sombra(18,26.5,8.5,1.5,P(f,0)-np.array([.16,0,0]),.7)
    m=t.F([(15.6,7),(18.6,8.4),(19.6,13),(23.4,18),(23,24),(19,27),(12.6,27),(8.6,24),(8.4,18),(12,13),(12.8,8.4)])&(Y<27); t.vol(m,GR,.58,.38,3)
    t.pintar(t.suave(t.elip(20.6,21,2.6,4),1.)*m,H('#D9774A'),.40); t.pintar(t.R(11,17,12,21),P(GR,1.),.8)
    t.pintar(t.tubo([(15.8,8),(16,5.4),(17.4,3.6)],.7),P(MAD,.4)); t.pintar(t.F([(17,6),(20,3.6),(24,4.4),(21,7)]),P(FO,.6-.06*(Y-5)))
    fim(t,'1x1_pera.png',.006)
def concha():
    t=T(32,32,3); X,Y=t.X,t.Y; f=fundo(t,'#A9CBDD'); RO=abre('#EFA79B',.16)
    cx,cy=16,24.; an=np.arctan2(X+.5-cx,cy-Y-.5); d=np.hypot(X+.5-cx,Y+.5-cy); k=(an+1.22)/2.44*7; fr=np.abs(k%1-.5)
    m=(np.abs(an)<1.22)&(d<15.4-1.5*(fr*2)**2)&(np.abs(X-15.5)<13)&(d>2); b=t.poly([(12,22),(19,22),(18,25),(13,25)])
    t.pintar(np.roll(np.roll(m|b,2,0),1,1),P(f,0)-np.array([.14,0,0]),.6)
    t.pintar(b,P(RO,.45-.05*(X-14))); t.pintar(m,P(RO,.80-.55*(fr*2)**3-.17*an+.10*((d.astype(int)%6)==0))); t.pintar(m&(d>12.8),P(BR,.9),.45); t.pintar(m&(d<6),P(RO,.2),.35)
    fim(t,'1x1_concha.png',.006)
def papoula():
    t=T(32,64,4); X,Y=t.X,t.Y; f=fundo(t,'#EDE6DA'); VM=abre('red_wool',.18,1.05,.03); GR=abre('#6B9A30',.14,.8); VID=abre('#A9CBDD',.13)
    t.sombra(19,58,8,1.3,P(f,0)-np.array([.15,0,0]),.6)
    t.pintar(t.tubo([(15.5,54),(15,40),(17,28),(16,17)],.8),P(GR,.5)); t.pintar(t.F([(16,40),(20,34),(25.4,32),(22,38)]),P(GR,.65-.05*(X-19)))
    v=t.R(12,45,20,48)|t.F([(12,47),(20,47),(23,53),(21,58),(11,58),(9,53)]); t.pintar(v,P(VID,.75-.035*(X-9)),.62); t.pintar(v&(Y>=51),P(VID,.35),.5); t.pintar(v&(Y==51),P(BR,1.),.6); t.pintar(t.R(11,44,21,45),P(VID,.95)); t.pintar(t.R(11,52,12,56),P(BR,1.),.9)
    for p,l in [([(16,18),(7,16),(6,9),(11,5.6),(16,8)],.42),([(16,18),(25,16),(26.4,9),(21,5.4),(16,8)],.32),([(8,12),(16,10.4),(24.6,12),(23,19),(16,22),(9,19)],.62)]:
        m=t.F(p)
        t.pintar(np.roll(m,-1,0)&~m,P(VM,0),.35); t.vol(m,VM,l,.34,2.)
    fim(t,'1x2_papoula_no_frasco.png',.006)
def flamingo():
    t=T(32,64,5); X,Y=t.X,t.Y; f=fundo(t,'#A8C9BE'); RO=abre('#EFA79B',.17,1.25); PE=abre('#D9776A',.12)
    ag=Y>=54; t.pintar(ag,P(f,.05)); t.pintar(Y==54,P(BR,.9),.45)
    t.pintar(t.R(17,38,18,57),P(PE,.55)); t.pintar(t.linha([(20,38),(23,44)],1)|t.linha([(23,44),(18,46)],1),P(PE,.35))
    for w,y in ((4,57),(7,59)): t.pintar(t.R(17-w,y,18+w,y+1),P(BR,.9),.45)
    c=t.F([(8.4,30),(12,26),(19,26),(25,30),(29,35.4),(24,36.6),(18,40),(12,38.6)]); t.vol(c,RO,.58,.36,2.5)
    t.vol(t.F([(14,30),(20,29),(26,34),(20,36.4),(15,35)]),RO,.42,.3,1.5)
    n=t.tubo([(11.4,32),(8.6,26),(12,20.6),(16.4,16),(15,10.4),(11,9.6)],2.2,1.7); t.vol(n,RO,.62,.34,1.2)
    h=t.elip(11.4,10.6,3.2,2.9); t.vol(h,RO,.7,.28,1.2); t.pintar(t.F([(9.4,10),(6,11.4),(5.4,15.4),(8,14.4),(10,13)]),P(BR,.75)); t.pintar(t.R(5,14,7,17)|t.R(6,13,8,15),H(ESC)); t.px(11,10,H(ESC))
    fim(t,'1x2_flamingo.png',.006)
def gato():
    t=T(64,32,6); X,Y=t.X,t.Y; f=fundo(t,'#DDBB78'); CZ=abre('gray_wool',.13,.5,.02); RO=abre('pink_wool',.1)
    t.sombra(33,27,20,1.6,P(f,0)-np.array([.16,0,0]),.6)
    c=t.F([(15,24),(17,16),(25,10.4),(36,9),(46,13),(51,20),(49,26.4),(36,27.4),(22,27.4)]); t.vol(c,CZ,.45,.42,4)
    r=t.tubo([(49,23),(44,26.4),(34,26),(28,25.6)],2.2,1.5); t.pintar(np.roll(r,-1,0)&c,P(CZ,0),.7); t.vol(r,CZ,.62,.3,1.)
    h=t.elip(19.5,20.6,7.4,6.2)|t.F([(13,18),(13,11.4),(18,15)],reto=True)|t.F([(21,15),(26,11.4),(26,18)],reto=True); t.pintar(t.suave(np.roll(h,1,1),.8)*c,P(CZ,0),.6); t.vol(h,CZ,.78,.24,2.)
    for x0 in (14,21): t.pintar(t.R(x0,20,x0+1,21)|t.R(x0+1,21,x0+3,22)|t.R(x0+3,20,x0+4,21),H(ESC))
    t.pintar(t.R(19,22,20,23),P(RO,.5)); t.pintar(t.R(14,14,15,16)|t.R(24,14,25,16),P(RO,.4),.8)
    fim(t,'2x1_gato_dormindo.png',.006)
def fio():
    t=T(64,32,7); X,Y=t.X,t.Y; f=fundo(t,'#F2CDB4'); AZ=abre('#456B80',.13); AM=abre('yellow_wool',.13)
    yf=(19+3.2*(1-((X-32)/32)**2)).astype(int); t.pintar(Y==yf,P(AZ,.05))
    def av(x,rp,d):
        y=int(yf[0,x+3])-7; M=["..aaa..",".aaaaa.","okaaaa.",".waaaaa",".wwaaaa",".wwwaaa","..wwa.a","......a","......A"]
        for j,l in enumerate(M):
            for i,ch in enumerate(l):
                if ch!='.': t.px(x+(i if d>0 else 6-i),y+j,{'a':P(rp,.9-.08*j-.03*i),'A':P(rp,.2),'w':P(BR,.9-.06*(j-3)),'k':H(ESC),'o':P(AM,.6)}[ch])
    av(16,AZ,-1); av(25,AZ,1); av(45,AM,1)
    fim(t,'2x1_passarinhos_no_fio.png',.006)
def cacto():
    t=T(64,64,8); X,Y=t.X,t.Y; f=fundo(t,'#EFC0A6'); GR=abre('#5F8F4C',.17,.9); TER=abre('#C46F4A',.15); RO=abre('pink_wool',.14); 
    t.sombra(35,56.5,15,2,P(f,0)-np.array([.15,0,0]),.6)
    def br(p,w):
        m=t.tubo(p,w); t.vol(m,GR,.52,.42,w*.6); return m
    br([(27,33),(19,32),(17.6,26),(17.6,21)],3.4); br([(37,29),(45,28),(46.4,22),(46.4,17)],3.4); m=br([(32,44),(32,30),(32,14)],6.4)
    for x in (28,32,36): t.pintar(m&(X==x)&(Y%4<2)&(Y>10),P(GR,1.),.6)
    for x,y in [(18,24),(18,29),(46,20),(46,25)]: t.px(x,y,P(GR,1.),.7)
    for dx,dy,v in [(-3,1,.5),(3,1,.35),(0,-2,.9),(-2,-1,.8),(2,-1,.6)]: t.pintar(t.elip(32+dx,7.5+dy,2.1,2),P(RO,v))
    t.pintar(t.R(31,7,33,9),H('#FEC249'))
    p=t.poly([(22,44),(42,44),(39,56),(25,56)]); t.pintar(p,P(TER,.82-.026*(X-22))); t.pintar(t.R(20,40,45,45),P(TER,.95-.025*(X-20))); t.pintar(t.R(22,45,43,46)&p,P(TER,0),.6)
    fim(t,'2x2_cacto_no_vaso.png',.006)
def coelho():
    t=T(64,64,9); X,Y=t.X,t.Y; f=fundo(t,'#9DB4C6'); NE=abre('#DCE6EE',.10); PE=abre('#F3EDE6',.12); RO=abre('pink_wool',.12)
    ch=Y>47+1.5*np.sin(X/14.); t.pintar(ch,P(NE,.85-.035*(Y-46))); t.sombra(33,54,15,2.2,P(f,.1),.6)
    for p in ([(33,24),(35,12),(38,6),(40.4,10),(38,24)],[(26.6,24),(25,12),(26,5.4),(29.6,9),(32,24)]): m=t.F(p); t.vol(m,PE,.55,.35,1.5); q=np.array(p); c=q.mean(0); t.pintar(t.F((q-c)*[.45,.62]+c+[0,1.5]),P(RO,.6),.55)
    c=t.F([(24,38),(31,34),(41,36),(48,43),(48.6,51),(44,55),(26,55),(21.6,48)]); t.vol(c,PE,.55,.42,4)
    t.vol(t.elip(48.6,49,3.4,3.2),PE,.75,.25,1.5); t.pintar(t.tubo([(36,53),(35,47),(40,43.4),(45,46)],.7),P(PE,.05),.5)
    h=t.elip(29.6,30,10,8.8); t.pintar(t.suave(np.roll(h,2,0),1.)*c,P(PE,0),.6); t.vol(h,PE,.62,.36,3)
    for x in (23,33): t.pintar(t.R(x,29,x+2,32),H(ESC)); t.px(x,29,P(BR,1.))
    t.pintar(t.R(28,32,30,33),P(RO,.3)); t.pintar(t.R(28,34,30,35),P(PE,0),.6)
    for x in (22.5,36): t.pintar(t.suave(t.elip(x,34,1.8,1),.6),P(RO,.4),.5)
    for x in (24,31): t.vol(t.elip(x+1,54,3.2,1.9),PE,.8,.2,1.)
    fim(t,'2x2_coelho_na_neve.png',.006)
def cisne():
    t=T(96,96,10); X,Y=t.X,t.Y; f=fundo(t,'#7FA9BA',.07); PE=abre('#EDE6DA',.13); LAR=abre('orange_wool',.12)
    def cor(refl=False):
        c=t.F([(26,60),(34,53),(48,51),(62,50),(76,43),(79,46),(74,57),(66,65),(50,67.4),(34,66.4)]); t.vol(c,PE,.58,.40,4)
        a=t.F([(38,57),(46,49),(60,46),(74,39),(75,43),(68,54),(56,60),(44,61)]); t.pintar(np.roll(a,1,0)&c&~a,P(PE,0),.6); t.vol(a,PE,.66,.34,3)
        for p in ([(48,58),(60,54),(71,46)],[(46,54),(58,50),(70,43)]): t.pintar(t.tubo(p,.55)&a,P(PE,.12),.55)
        n=t.tubo([(33,60),(27,52),(30,43),(37,35),(37,27),(31,23.4)],5.2,3.); t.vol(n,PE,.64,.36,2.)
        h=t.elip(29.6,24.6,4.6,3.9); t.vol(h,PE,.74,.26,2.); t.pintar(t.F([(26.4,23.4),(20,27),(18.6,29),(26,28.4)]),P(LAR,.65)); t.pintar(t.R(24,23,27,26),H(ESC)); t.px(28,24,H(ESC))
    ag=t.Y>=64; cor(); im=t.lab.copy(); base=np.zeros_like(im); fundo_l=P(f,.75-.5*(X/96*.4+Y/96*.6))
    for y in range(65,95):
        ys=int(64-(y-64)*1.25); s=int(round(1.3*math.sin(y*1.1))); al=.34*(1-(y-65)/32)
        t.lab[y]=fundo_l[y]*(1-al)+np.roll(im[ys],s,0)*al-np.array([.03,0,0])
    for x0,x1,y in [(22,80,65),(30,70,68),(16,30,71),(66,84,73)]: t.pintar(t.R(x0,y,x1,y+1),P(BR,.9),.38)
    fim(t,'3x3_cisne_no_lago.png',.006)
def montanha():
    t=T(96,96,11); X,Y=t.X,t.Y; f=fundo(t,'#F3DCC0',.05); SOL=abre('#E98A5A',.07); AZ=abre('#6B8FA6',.12); NE=abre('#EDE6DA',.09)
    t.pintar(t.elip(56,36,21,21),P(SOL,.9-.017*(Y-15)))
    xs=np.arange(96); cr=np.interp(xs,[0,14,24,34,42,50,60,72,84,95],[76,65,59,46,35,44,53,64,69,76])+.8*np.sin(xs*.9)
    m=Y>=cr[None,:]; cume=42+3*np.sin(Y/5.); luz=X>cume+(Y-35)*.18; t.pintar(m,P(AZ,.38+.36*luz-.004*(Y-35)))
    nv=m&(Y<52+3.2*np.sin(X*.75)+1.5*np.sin(X*.31)); t.pintar(nv,P(NE,.45+.5*luz))
    ne=t.suave(Y>78+2*np.sin(X/11.),5.); t.pintar(ne,P(f,.95),1.)
    fim(t,'3x3_montanha_e_sol.png',.006)
for g in (pera,concha,papoula,flamingo,gato,fio,cacto,coelho,cisne,montanha): g()
