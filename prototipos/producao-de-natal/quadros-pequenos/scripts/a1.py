from lib import *
def peixinho():
    t=T(32,32,5); X,Y=t.X,t.Y; R=t.R
    PAR=abre('yellow_terracotta',.10,.55,.16); MAD=abre('oak_planks',.15); LAR=abre('#FB7905',.15,1.,.02); AG=abre('cyan_wool',.14,.62,.17); VID=abre('white_wool',.08); AR=abre('sand',.13); GR=abre('moss_block',.17); VM=abre('red_wool',.15)
    t.pintar(Y>=0,P(PAR,.55+.3*np.cos((X-6)/13)-.012*Y))
    t.pintar(t.poly([(1,3),(9,1),(18,24),(8,24)]),P(PAR,1.),.45)   # luz da janela
    t.pintar(Y>=24,P(MAD,.75-.05*(Y-24)-.22*((Y==27))+.05*np.sin(X/3))); t.pintar(Y==24,P(MAD,1.))
    t.sombra(19,27.5,11,2,P(MAD,0),.6)
    b=t.elip(16,16,11.2,11)&(Y>=6)&(Y<27); d=np.hypot((X+.5-16)/11.2,(Y+.5-16)/11)
    t.pintar(b,P(VID,.7),.35)
    ag=b&(Y>=10)&(d<.93); t.pintar(ag,P(AG,.92-.045*(Y-10)-.012*(X-10)))
    t.pintar(ag&(Y==10),P(VID,.95),.8); t.pintar(ag&(Y==11),P(AG,1.),.6)
    # areia e seixos
    ar=ag&(Y>=23-1*(np.sin(X/2.5)>.3)); t.pintar(ar,P(AR,.75-.12*(Y-23)))
    for x,y,rp in [(11,24,VM),(14,25,AG),(18,24,LAR),(21,24,VID),(16,24,GR)]: t.px(x,y,P(rp,.8)); t.px(x+1,y,P(rp,.4))
    # alga
    for x,h,f in [(22,9,0),(24,6,1.5),(9,6,2)]:
        for k in range(h): xx=int(round(x+1.0*math.sin(k*.9+f))); t.px(xx,23-k,P(GR,.35+.05*k)); (k%2==0) and t.px(xx+(1 if k%4 else -1),22-k,P(GR,.75))
    # peixe
    M=["......ff........",
       ".....ffff....tt.",
       "...ooooooo..ttt.",
       "..oowoooooottTT.",
       ".oowkoooDoooTt..",
       ".oooooooDooott..",
       "..obbbooooottTT.",
       "...bbbbbo...tttt",
       ".....gg.......t."]
    for j,l in enumerate(M):
        for i,c in enumerate(l):
            if c=='.':continue
            v=.98-.07*j-.012*i
            t.px(5+i+1,12+j,{'o':P(LAR,v),'f':P(LAR,.95),'t':P(LAR,.95-.04*j),'T':P(LAR,.4),'D':P(LAR,.4),'b':mix(P(LAR,.9),P(VID,.9),.55),'g':P(LAR,.5),'w':P(VID,1.),'k':H('#2E2320')}[c])
    for x,y in [(5+2,9+4),(6,11)]: 
        pass
    for x,y in [(8,12),(10,11)]: t.px(x,y,P(VID,1.),.9)
    # borda do vidro e brilhos
    t.pintar(b&(d>=.93),P(VID,.85-.03*(X-8)),.75); t.pintar(R(9,5,23,6),P(VID,.98)); t.pintar(R(10,6,22,7),P(AG,.55),.55); t.px(8,6,P(VID,.8)); t.px(23,6,P(VID,.5))
    t.pintar(R(8,14,9,19)|R(9,12,10,14)|R(9,20,10,22),P(VID,1.),.0)
    t.pintar(R(7,13,8,18),P(VID,1.),.95); t.px(8,11,P(VID,1.)); t.pintar(R(24,18,25,21),P(VID,1.),.6)
    fim(t,'1x1_peixinho_no_aquario.png',.006)
def ovo():
    t=T(32,32,8); X,Y=t.X,t.Y; R=t.R
    TO=abre('cyan_wool',.12,.55,.12); BR=abre('white_wool',.09); FE=abre('gray_wool',.13,.4,-.03); AM=abre('yellow_wool',.15); LAR=abre('orange_wool',.13); MAD=abre('spruce_planks',.15); GR=abre('moss_block',.15)
    lis=((X-Y)%8<3); t.pintar(Y>=0,P(TO,.60-.006*(X+Y)+.05*((X+Y)%2))); t.pintar(((X%9)<3)|((Y%9)<3),P(BR,.8),.30); t.pintar(((X%9)<3)&((Y%9)<3),P(BR,.9),.45)
    # sombra, cabo e panela
    t.pintar(t.suave(t.elip(15.5,17,12,12)|t.tubo([(22,24),(31,33)],2.4),.8),P(TO,0)-np.array([.12,0,0]),.55)
    cb=t.tubo([(21,21),(32,32)],2.1); t.pintar(cb,P(MAD,.62-.28*np.sign((Y-X)+.2)*(np.abs(Y-X)>0))); t.pintar(t.linha([(23,22),(31,30)],1),P(MAD,1.))
    t.pintar(t.tubo([(20,20),(23.4,23.4)],2.1),P(FE,.85))
    cx,cy=14,14; d=np.hypot(X+.5-cx,Y+.5-cy)
    t.pintar(d<=12,P(FE,.72-.028*(X-cx)-.028*(Y-cy))); t.pintar(d<=10.6,P(FE,.18+.018*(X-cx)+.022*(Y-cy)))
    t.pintar((d>10.6)&(d<=11.4)&(X+Y<cx+cy-9),P(FE,1.),.9)
    t.pintar((np.abs(d-9.6)<.5)&(X+Y>cx+cy+7),P(FE,.7),.5)
    # clara
    c=t.F([(7,9),(12,5.6),(16,7),(20,6.5),(22.4,11),(20.6,15),(21.4,20),(16,21.6),(12,20),(8,21.5),(5.4,17),(6.6,13)])
    s=np.roll(np.roll(c,1,0),1,1); t.pintar(s&~c,P(FE,0)-np.array([.05,0,0]),.8)
    b=c&~t.suave_in(c) if hasattr(t,'suave_in') else c
    t.vol(c,BR,.80,.28,1.2); borda=c&~(np.roll(c,1,0)&np.roll(c,-1,0)&np.roll(c,1,1)&np.roll(c,-1,1)); t.pintar(borda&(X+Y>27),P(LAR,.85),.38); 
    for x,y in [(9,18),(18,9),(17,18),(8,12)]: t.pintar(R(x,y,x+2,y+1),P(BR,.35),.6)
    # gema
    t.pintar(t.suave(t.elip(14.6,14.8,5,4.8),.6)*c,P(BR,.05),.7); g=t.elip(14,13.5,4.7,4.5); t.pintar(g,P(AM,.80-.06*(X-13)-.07*(Y-12))); t.pintar(g&(np.hypot(X+.5-13.2,Y+.5-12.7)>4.2)&(X+Y>27),P(LAR,.75),.85)
    t.pintar(R(11,11,14,12)|R(11,12,12,13),P(BR,1.),.95)
    # cebolinha e pimenta
    for x,y in [(8,15),(19,12),(12,19),(18,16),(11,7),(16,10)]: t.pintar(R(x,y,x+1,y+1),P(GR,.55)); 
    for x,y in [(9,13),(17,8),(19,18),(9,10),(14,19)]: t.px(x,y,P(MAD,.15),.75)
    fim(t,'1x1_ovo_na_frigideira.png',.006)
peixinho(); ovo()
