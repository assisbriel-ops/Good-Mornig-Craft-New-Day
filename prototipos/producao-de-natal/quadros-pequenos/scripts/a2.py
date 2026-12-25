from lib import *
def girafa():
    t=T(32,64,4); X,Y=t.X,t.Y; R=t.R
    AM=abre('yellow_terracotta',.15,.95,.13); AM=abre('#E3B565',.15); MA=abre('orange_terracotta',.13,1.5,-.03); BR=abre('white_wool',.08); VM=abre('red_wool',.15); GR=abre('#6B9A30',.17); AZ=abre('blue_wool',.14,.8); MAD=abre('spruce_planks',.15); RO=abre('pink_wool',.1)
    t.lab[:]=t.rampa_campo(['#8FBAD6','#B4D3E4','#DCE8E6','#F6E6CC'],Y/58)
    def nuvem(x,y,s,a=1.):
        m=t.elip(x,y,5*s,2.2*s)|t.elip(x-3*s,y+1,4*s,1.6*s)|t.elip(x+3.4*s,y+.8,4*s,1.7*s)|t.elip(x+.8*s,y-1.5*s,2.8*s,2*s); m&=(Y<y+2*s); t.vol(m,BR,.80,.25,1.2)
    nuvem(5,14,1.1); nuvem(28,31,1.2); nuvem(3,42,.8)
    # copas das acacias la embaixo
    def copa(cx,cy,rx,ry,z):
        for _ in range(int(rx*ry*4)):
            a,q=t.r.uniform(0,6.28),math.sqrt(t.r.uniform()); x=cx+rx*q*math.cos(a); y=cy+ry*q*math.sin(a); t.pintar(t.elip(x,y,1.6,1.1),mix(P(GR,np.clip(.55-.35*(y-cy)/ry-.15*(x-cx)/rx+t.r.uniform(-.15,.15),0,1)),H('#DCE8E6'),z))
    t.pintar(Y>=59,P(GR,.35)); t.pintar(t.elip(27,56,7,3),mix(P(GR,.5),H('#DCE8E6'),.4))
    copa(27,55,8,2.6,.45); copa(4,58,9,3,.2); copa(24,62,12,4,.0)
    # pescoco
    n=t.F([(10,68),(11.5,48),(13,30),(13.4,17),(20,16),(20.6,30),(22.5,48),(25,68)]); v=t.vol(n,AM,.58,.42,2.5)
    crina=t.F([(11.6,14),(13.6,14),(13.8,30),(12.4,48),(10.6,66),(8.8,66),(10.8,47),(12,30)]); t.pintar(crina,P(MA,.45+.25*((Y%3)==0)))
    # manchas
    for x,y,a,b in [(17,22,1.9,1.8),(19,49,2.6,2.3),(14.6,51,1.7,2.2),(22,55,1.9,2.4),(17,56,2.3,2.2),(13.5,59,1.8,2.2),(20,62,2.7,2.2),(15.4,63.5,1.7,1.5)]:
        m=t.elip(x,y,a,b)&n&~crina; t.pintar(m,P(MA,.58-.05*(X-x)-.03*(Y-y)))
    # cachecol, duas voltas e a ponta ao vento
    ls=lambda u:np.where((u%5)<2,0,np.where((u%5)==2,1,2))
    def lista(m,u,base):
        k=np.floor(u)%6; c=np.where((k<2)[...,None],P(BR,base),P(VM,base)); t.pintar(m,c)
    pt=t.F([(19,35),(24,36),(28,41),(30,47),(26,49),(24,44),(19,41)]); lista(pt,X*.55+Y*.8,.62-.02*(X-22)); 
    for x,y in [(26,49),(28,49),(29,48)]: t.pintar(R(x,y,x+1,y+2),P(VM,.5))
    for (y0,h) in ((36,6.4),(30.5,6)):
        m=t.F([(11,y0-1),(17,y0+.6),(23,y0-1.4),(23.6,y0+h-2.4),(17,y0+h),(10.6,y0+h-1.6)]); s=np.roll(m,1,0)&~m; t.pintar(s&(n|crina),P(MA,0),.55); lista(m,X-11+.34*(Y-y0),.86-.03*(X-11)-.075*(Y-y0)); t.pintar(m&~np.roll(m,1,0),P(BR,1.),.25)
    # cabeca de 3/4, para a direita
    or1=t.F([(12.6,12.5),(8,9.4),(5.6,10),(7.4,13),(12,15)]); t.vol(or1,AM,.6,.35,1); t.pintar(t.elip(9,11.6,2,.9),P(RO,.35),.8)
    for x in (13,17): t.pintar(R(x,4,x+2,10),P(AM,.62-.18*(X-x))); t.pintar(t.elip(x+1,4.2,1.7,1.6),P(MA,.55-.2*(X-x)-.1*(Y-3)))
    cb=t.F([(12,13),(12.6,9.4),(16,8),(20,9),(23,12.6),(27.4,15.6),(28.4,18.6),(26,21),(21.6,20.6),(17,19.4),(13.4,17.6)]); t.vol(cb,AM,.62,.38,2)
    foc=t.F([(22.4,14.4),(27.4,15.6),(28.6,18.6),(26,21),(21.6,20.6),(20.8,17.6)]); t.pintar(foc,P(BR,.62-.06*(Y-16)-.02*(X-22)),.75)
    t.px(26,16,P(MAD,.3)); t.px(24,16,P(MAD,.35),.6); t.pintar(R(22,19,27,20),P(MA,.1),.75); t.px(21,18,P(MA,.1),.75)
    t.pintar(R(18,12,20,15),H('#2E2320')); t.px(18,12,P(BR,1.)); t.pintar(R(17,11,21,12),P(MA,.2)); t.px(21,12,P(MA,.2)); t.px(16,12,P(MA,.3))
    t.pintar(t.suave(t.elip(19,17.4,1.7,1),.5),P(RO,.3),.6)
    for x,y in [(15,14),(14,11),(16,17)]: t.pintar(R(x,y,x+2,y+2),P(MA,.6),.85)
    # galhinho na boca e passarinho no chifre
    t.pintar(t.linha([(26,20),(29,23)],1),P(GR,.2)); 
    for x,y in [(28,20),(29,22),(27,23)]: t.pintar(R(x,y,x+2,y+1),P(GR,.8))
    fim(t,'1x2_girafa_de_cachecol.png',.007)
def cuco():
    t=T(32,64,6); X,Y=t.X,t.Y; R=t.R
    PAR=abre('green_terracotta',.09,.6,.18); PAR=abre('#A9C48A',.10,.55); MAD=abre('spruce_planks',.16,1.1,.07); CAR=abre('oak_planks',.15,1.,.05); ESC=abre('dark_oak_planks',.13); BR=abre('#EDE6DA',.10); VM=abre('red_wool',.15); GR=abre('moss_block',.18); AM=abre('yellow_wool',.15); AZ=abre('blue_wool',.15,.85); LAR=abre('orange_wool',.13); OU=abre('#E0A93C',.17)
    t.pintar(Y>=0,P(PAR,.62+.2*np.cos((X-8)/15)-.004*Y)); t.pintar((X%8)<4,P(PAR,.95),.22)
    for x in range(1,32,8):
        for y in range(4,56,9): yy=y+(4 if (x//8)%2 else 0); t.px(x+5,yy,P(BR,.9),.75); t.px(x+4,yy+1,P(GR,.5),.5); t.px(x+6,yy+1,P(GR,.5),.5)
    # sombra geral
    t.pintar(t.suave(t.poly([(3,20),(17,6),(32,20),(28,42),(8,42)]),1.4),P(PAR,0)-np.array([.10,0,0]),.55)
    # correntes, pinhas e pendulo
    for x,y1 in ((10,51),(21,46)):
        t.pintar(R(x+2,40,x+3,y1),P(PAR,0),.5)
        for y in range(39,y1): t.px(x,y,P(OU,.9 if y%2 else .35))
        m=t.elip(x+.5,y1+4,2.7,4.6); t.pintar(np.roll(np.roll(m,1,0),2,1),P(PAR,0)-np.array([.06,0,0]),.5); t.pintar(m,P(MAD,.62-.09*(X-x)+.24*(((X+Y)%3)==0)-.2*(((X-Y)%4)==0)))
    t.pintar(t.linha([(16,38),(15,48)],1),P(OU,.55)); t.pintar(t.elip(16.8,51,3.4,3.4),P(PAR,0),.45); t.pintar(t.elip(15.2,50,3.5,3.5),P(OU,.72-.10*(X-14.5)-.10*(Y-49.5))); t.pintar(R(13,48,15,49),P(BR,1.))
    # corpo da casinha
    c=R(6,18,26,40); t.pintar(c,P(MAD,.60-.012*(X-6)-.26*((X-6)%5==4)+.06*np.sin(Y/2.3+X))); t.pintar(R(6,18,7,40),P(MAD,.95)); t.pintar(R(25,18,26,40),P(MAD,.1))
    emp=t.poly([(6,18),(15.5,7),(25.5,18)]); t.pintar(emp,P(MAD,.62-.2*((Y%4)==0)))
    # mostrador
    t.pintar(t.elip(16.6,30.6,7.6,7.6),P(ESC,.1),.6); t.pintar(t.elip(16,30,7.4,7.4),P(CAR,.80-.045*(X-15.5)-.05*(Y-29.5))); t.pintar(t.elip(16,30,5.8,5.8),P(BR,.92-.02*(X-12)-.02*(Y-26)))
    for k in range(12): a=k*math.pi/6; x,y=16+4.9*math.sin(a),30-4.9*math.cos(a); (k%3==0) and t.px(int(x),int(y),P(ESC,.25)); (k%3) and t.px(int(x),int(y),P(MAD,.8),.55)
    t.pintar(t.linha([(15,30),(15,26)],1),P(ESC,.05)); t.pintar(t.linha([(15,30),(12,31)],1),P(ESC,.05)); t.px(15,30,P(VM,.7))
    # portinha com o cuco para fora
    t.pintar(R(12,12,20,20),P(ESC,.02)); t.pintar(R(11,11,21,12)|R(11,12,12,20)|R(20,12,21,20),P(CAR,.85))
    t.pintar(R(8,12,11,20),P(VM,.60-.2*((Y%3)==0))); t.pintar(R(21,12,24,20),P(VM,.48-.2*((Y%3)==0)))
    t.pintar(R(11,20,21,21),P(CAR,1.)); t.pintar(R(11,21,21,22),P(ESC,.05),.8)
    M=["...aaa...",
       "..aaaaa..",
       "..akaaka.".replace('kaaka','kaka.'),
       "..aaoaa..",
       ".aawowaa.",
       ".Aawwwaa.",
       ".AawwwaA.",
       "...o.o..."]
    M=["..aaaa..",".aaaaaa.",".akaaka.",".aaooaa.",".aawwaa.","AawwwwaA","AawwwwaA","..o..o.."]
    for j,l in enumerate(M):
        for i,ch in enumerate(l):
            if ch!='.': t.px(12+i,13+j,{'a':P(AZ,.98-.06*i-.04*j),'A':P(AZ,.3),'k':H('#2E2320'),'o':P(AM,.75),'w':P(BR,.95)}[ch])
    # telhado
    for a,b,v in [((16,3),(1,20),.95),((15,3),(30,20),.55)]:
        sg=1 if v>.9 else -1
        m=t.poly([a,b,(b[0]+sg*3.4,b[1]),(a[0],a[1]+6)])&(Y<20); t.pintar(np.roll(m,1,0)&~m&(c|emp|R(8,8,24,22)),P(ESC,0),.6); t.pintar(m,P(VM,v*.75-.25*(((Y+ (X if sg>0 else -X))%4)==0)+.1)); t.pintar(m&~np.roll(m,1,0),P(VM,min(1,v+.15)))
    # folhas entalhadas e florzinhas
    for x,y,l in [(15,2,.8),(13,4,.7),(17,4,.5),(3,18,.8),(27,18,.45),(5,39,.75),(8,41,.65),(12,40,.7),(18,40,.5),(22,41,.45),(25,39,.4),(15,41,.6)]:
        t.pintar(t.elip(x+.8,y+.6,2.5,1.8),P(GR,l-.12*(Y-y))); t.pintar(R(x,y,x+2,y+1),P(GR,min(1,l+.3)))
    for x,y,rp in [(15,3,AM),(6,40,VM),(24,40,VM),(15,40,AM)]: t.pintar(R(x,y,x+2,y+2),P(rp,.6)); t.px(x,y,P(rp,1.))
    fim(t,'1x2_relogio_de_cuco.png',.006)
girafa(); cuco()
