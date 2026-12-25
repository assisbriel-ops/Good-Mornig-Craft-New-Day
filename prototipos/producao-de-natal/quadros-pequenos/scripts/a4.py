from lib import *
def vitrola():
    t=T(64,64,7); X,Y=t.X,t.Y; R=t.R
    PAR=abre('cyan_terracotta',.11,.8,.02); PAR=abre('#3E7484',.12,.8); MAD=abre('spruce_planks',.17,1.1,.05); CAR=abre('oak_planks',.16,1.,.05); ESC=abre('dark_oak_planks',.13); OU=abre('#E0A93C',.21); BR=abre('#EDE6DA',.11); VM=abre('red_wool',.16); AM=abre('yellow_wool',.14); GR=abre('#6B9A30',.18); PR=abre('black_wool',.13,1.,.03); LAR=abre('orange_wool',.14); RO=abre('pink_wool',.13); AZ=abre('light_blue_wool',.14,.8); TER=abre('terracotta',.14,1.2)
    n=t.ruido(16,3)
    t.pintar(Y>=0,P(PAR,.50+.30*np.cos((X-20)/24)*np.cos((Y-14)/34)+.12*n))
    # papel de parede: ramos discretos
    for i,x in enumerate(range(5,64,9)):
        for y in range(5+(i%2)*6,46,12):
            for dx,dy in [(0,0),(0,1),(0,2),(-1,0),(1,0),(-1,2),(1,2),(0,-1)]: t.px(x+dx,y+dy,P(PAR,.95),.42)
    # luz de abajur vinda da esquerda
    t.pintar(t.suave(t.elip(8,18,20,20),7),H('#FFD98A'),.40)
    # capas de disco na parede? um quadrinho de lua
    # movel
    t.pintar(Y>=47,P(MAD,.66-.028*(Y-47)+.05*np.sin(X/5.+Y*1.3))); t.pintar(Y==47,P(MAD,1.)); t.pintar(Y==51,P(MAD,.95)); t.pintar(Y==52,P(ESC,.1)); 
    for x0,x1 in ((3,31),(33,61)):
        q=R(x0,54,x1,62); t.pintar(q,P(MAD,.60-.007*(X-x0)-.02*(Y-54)+.06*np.sin(X/4.))); t.pintar(q&((Y==54)|(X==x0)),P(MAD,.92)); t.pintar(q&(X==x1-1),P(ESC,.3)); c=(x0+x1)//2; t.pintar(R(c-2,57,c+2,59),P(OU,np.where(Y==57,.95,.35))); t.pintar(R(c-2,59,c+2,60),P(ESC,.05),.7)
    # abajur
    t.sombra(9,48.4,6,1.2,P(ESC,0),.55); t.pintar(R(4,46,14,48),P(OU,.75-.06*(X-4))); t.pintar(R(8,28,10,46),P(OU,np.where(X==8,.8,.4))); t.pintar(R(6,42,12,44),P(OU,.7-.08*(X-6)))
    ab=t.poly([(5,14),(13,14),(17,28),(1,28)]); t.pintar(ab,t.rampa_campo(['#FFF1C9','#FFE295','#F5B95A'],.15+np.abs(X-9)/11+.012*(Y-14))); t.pintar(ab&(Y>=27),P(VM,.7)); t.pintar(ab&(Y<=14),P(VM,.8)); t.pintar(ab&(((X-9)*14//(Y-6+.01)).astype(int)%4==0),P(LAR,.75),.18)
    # ---- corneta em flor: boca virada para a esquerda-frente ----
    # caule curvo da caixa ate o fundo
    pesc=t.tubo([(50,40),(54.5,35),(54.5,28),(49,23.5),(43,21)],1.5,4.6); t.pintar(np.roll(np.roll(pesc,1,0),2,1),P(PAR,0),.4); v=t.vol(pesc,OU,.5,.48,1.4)
    # petalas: oito gomos em torno do centro
    cx,cy=34.,19.; an=np.arctan2((Y+.5-cy)/1.06,(X+.5-cx)); d=np.hypot(X+.5-cx,(Y+.5-cy)/1.06)
    g=(an+math.pi)/(2*math.pi)*9; fr=np.abs(g%1-.5); raio=15.6-2.4*(fr*2)**2.2
    boca=d<raio; t.pintar(np.roll(np.roll(boca,3,0),3,1),P(PAR,0)-np.array([.05,0,0]),.45)
    u=d/raio; luz=.5+.30*np.cos(an-math.radians(50))   # dentro: luz bate no lado oposto
    t.pintar(boca,P(OU,np.clip(luz*.75+.50*u**1.5-.16*(fr*2)**3-.12,0,1)))
    t.pintar(boca&(fr>.44)&(u>.25),P(OU,.12),.55)
    t.pintar(boca&(u>.93),P(OU,np.clip(.80-.30*np.cos(an-math.radians(50)),0,1))); 
    t.pintar(d<4.2,P(OU,.14+.02*(X-cx)+.02*(Y-cy))); t.pintar(d<2.6,P(ESC,0))
    for x,y in [(24,12),(25,11),(26,10)]: t.px(x,y,P(BR,1.),.8)
    # ---- caixa ----
    t.sombra(40,48.6,20,1.6,P(ESC,0),.6)
    t.pintar(R(23,38,57,41),P(CAR,.92-.012*(X-23))); t.pintar(R(23,38,57,39),P(CAR,1.)); t.pintar(R(23,40,57,41),P(CAR,.35))
    t.pintar(R(24,41,56,47),P(CAR,.66-.010*(X-24)-.03*(Y-41)+.05*np.sin(X/3.+Y))); t.pintar(R(22,46,58,48),P(CAR,np.where(Y==46,.95,.4)-.006*(X-22)))
    for x in range(28,52,3): t.pintar(R(x,42,x+2,45),P(ESC,.25)); t.px(x,42,P(OU,.8))
    # disco (perspectiva) no topo e capa
    disco=t.elip(35,36.6,11.4,2.6); t.pintar(np.roll(disco,1,0),P(PR,.0)); t.pintar(disco,P(PR,.40+.35*(np.abs(np.arctan2(Y+.5-36.6,(X+.5-35)/4.4)+.9)<.35)+.25*(np.abs(np.arctan2(Y+.5-36.6,(X+.5-35)/4.4)-2.2)<.35))); t.pintar(t.elip(35,36.6,3.6,1.1),P(VM,.8)); t.px(35,36,P(BR,1.)); t.px(34,36,P(BR,1.),.5)
    t.pintar(t.tubo([(50,37),(47,33.6),(43,34.6),(42,36)],.8,.6),P(OU,.85)); t.pintar(R(41,35,43,37),P(OU,.4)); t.pintar(R(49,35,53,38),P(OU,.75-.12*(X-49)))
    # manivela
    t.pintar(R(56,43,60,44),P(OU,.7)); t.pintar(R(59,40,60,44),P(OU,.55)); t.pintar(R(58,38,61,41),P(VM,.75-.1*(X-58)))
    # vaso com planta pendente e capas encostadas
    for k,(x,rp,v) in enumerate([(13,AZ,.55),(15,VM,.6),(17,BR,.85)]):
        q=t.poly([(x+1,35+k),(x+9,36+k),(x+8,47),(x-1,47)]); t.pintar(q,P(rp,v+.12-.02*(X-x))); t.pintar(q&(~np.roll(q,1,1)|~np.roll(q,1,0)),P(rp,v+.35))
    t.pintar(t.elip(21.3,42,3.1,3.2),P(LAR,.75-.06*(X-20))); t.pintar(t.elip(21.3,42,1.2,1.2),P(BR,1.))
    # notas nao: um gatinho seria demais; flores secas no canto direito
    fim(t,'2x2_vitrola_dourada.png',.007)
def beija():
    t=T(64,64,9); X,Y=t.X,t.Y; R=t.R
    GR=abre('#6B9A30',.20); FO=abre('jungle_leaves',.17,1.,.0) if False else abre('#4C7F38',.17); VM=abre('red_wool',.19,1.05,.06); RO=abre('pink_wool',.15); AM=abre('yellow_wool',.15); BR=abre('white_wool',.09); VD=abre('cyan_wool',.20,1.,.02); VE=abre('green_wool',.20,1.,.08); ESC=abre('black_wool',.12); PEI=abre('#EDE6DA',.13); MAG=abre('magenta_wool',.17)
    n1,n2=t.ruido(20,4),t.ruido(9,5)
    t.lab[:]=t.rampa_campo(['#EEF3CF','#C9DDA0','#93B86A','#5F8F4C','#42703F'],.10+np.hypot(X-14,Y-8)/72+.22*n1+.10*n2)
    for cx,cy,s,c,a in [(9,9,6,'#FFF6D2',.6),(26,5,4,'#FFFBE6',.5),(55,8,5,'#CFE3A2',.45),(5,34,5,'#DCEBB0',.4),(22,54,6,'#8DB865',.45),(47,20,3.5,'#E6F0BC',.4),(12,56,3.5,'#E98A8A',.35)]: t.pintar(t.suave(t.elip(cx,cy,s,s),1.3),H(c),a)
    # ramo e folhas
    t.pintar(t.tubo([(66,62),(56,55),(50,47),(48,42)],1.6,1.1),P(FO,.40))
    t.pintar(t.tubo([(58,57),(48,60),(38,59)],1.1,.8),P(FO,.45))
    def folha(b,p,w,v):
        b,p=np.array(b,float),np.array(p,float); e=p-b; L=np.hypot(*e); e/=L; q=np.array([-e[1],e[0]])
        u=((X+.5-b[0])*e[0]+(Y+.5-b[1])*e[1])/L; s=(X+.5-b[0])*q[0]+(Y+.5-b[1])*q[1]; lw=w*np.sin(np.clip(u,0,1)**.75*math.pi)+.7*np.sin(u*L*2.1)*(np.abs(s)>w*.4)*.5
        m=(u>0)&(u<1)&(np.abs(s)<lw); t.pintar(np.roll(np.roll(m,2,0),1,1)&~m,P(FO,0),.30)
        lado=s*(1 if q[1]>0 else -1); t.pintar(m,P(GR,v+np.where(lado<0,.16,-.14)-.10*u)); t.pintar(m&(np.abs(s)<.55),P(GR,v+.38)); t.pintar(m&(np.abs(((u*L-np.abs(s)*.8)%4)-2)<.5)&(np.abs(s)>.9),P(GR,v-.20),.45)
    folha((56,55),(63,38),5,.35); folha((52,52),(36,49),4.6,.50); folha((54,57),(61,64),4,.3); folha((44,60),(30,63),4.2,.45); folha((46,60),(41,52),3.0,.6); folha((57,58),(46,64),4,.55)
    # hibisco: cinco petalas viradas para o beija-flor
    cx,cy=48.,34.
    flor=np.zeros((64,64),bool)
    def pet(a,L,w,v):
        a=math.radians(a); ux=((X+.5-cx)*math.cos(a)+(Y+.5-cy)*math.sin(a))/L; s=-(X+.5-cx)*math.sin(a)+(Y+.5-cy)*math.cos(a)
        lw=w*np.clip(np.sin(np.clip(ux,0,1)**.62*math.pi*.93)+.12,0,1)*(1+.06*np.sin(ux*17)); m=(ux>0)&(ux<1)&(np.abs(s)<lw)
        t.pintar(t.suave(np.roll(np.roll(m,1,0),1,1),1.1)*flor,P(VM,0),.75); flor[:]=flor|m
        t.pintar(m,P(VM,v+.42*ux-.10*(s/w)*(1 if math.cos(a)>0 else -1)+.22*(np.abs(s)>lw-1.1)*(ux>.35))); t.pintar(m&(np.abs(((s/np.maximum(ux,.2)/2.6)%1)-.5)<.17)&(ux>.25)&(ux<.86),P(RO,.75),.13)
        t.pintar(m&(ux>.88),P(RO,.70),.55); t.pintar(m&(ux<.30),P(VM,.02),.75)
    pet(-4,15,7.8,.10); pet(-78,17,7.8,.26); pet(66,16,7.8,.16); pet(138,16,7.6,.30); pet(-150,16,7.6,.38)
    # pistilo comprido
    pi=t.tubo([(48,34),(44.6,31),(41,29),(38,26)],1.1,.8); t.pintar(np.roll(pi,1,0),P(VM,0),.5); t.pintar(pi,P(AM,.95)); 
    for x,y in [(39,25),(37,24),(41,27),(38,28),(40,30),(36,26),(42,28)]: t.px(x,y,P(AM,.7 if y>28 else 1.))
    for x,y in [(36,24),(35,25),(36,27)]: t.px(x,y,P(VM,.8))
    # botao
    t.pintar(t.tubo([(60,40),(61,33),(59,27)],.9,.7),P(FO,.5)); b=t.F([(57,26),(56.6,21),(59,17),(61.4,21),(61,26)]); t.vol(b,VM,.5,.38,1.2); t.pintar(t.F([(56,27),(57,23.4),(59,25.6),(61,23.4),(62,27),(59,29)]),P(GR,.55-.06*(X-58)))
    # ---- beija-flor ---- bico em (32,25)? cabeça à esquerda do pistilo
    # asa de tras
    a2=t.F([(17,25),(20,14),(26,4),(28.6,3.6),(27.6,12),(23.6,22)]); t.pintar(a2,P(VD,.50+.02*(Y-4)),.62)
    for q in ((25.6,5),(27.4,9),(26.4,14)): t.pintar(t.linha([(20,24),q],1)&a2,P(VD,.95),.35)
    # cauda
    for p,v in [((3,49),.12),((6.6,51.4),.25),((10.4,52),.4)]: c=t.tubo([(14,38),((14+p[0])/2-.6,45),p],2.,1.0); t.pintar(c,P(VD,v+.012*(50-Y)))
    t.px(3,49,P(BR,.9)); t.px(6,51,P(BR,.9)); t.px(10,52,P(BR,.9))
    corpo=t.F([(21.5,14.6),(25.6,15.6),(27.6,19),(27,23),(26.4,28),(24,34),(19,39.4),(13.4,42),(11,40),(11.6,33),(14.4,27),(17,22),(17.6,17)]); v=t.vol(corpo,VE,.52,.42,2.)
    pe=t.F([(27.4,24),(26.8,28),(24.4,34),(19,39.6),(13.6,42),(14.8,38),(19,33),(21.4,28)]); t.pintar(pe&corpo,P(PEI,.86-.03*(24-X)-.012*(Y-24)))
    ga=t.F([(20.4,22.6),(24,22.4),(27.6,20.8),(27.4,25),(25.4,28.4),(21,27.4)]); t.pintar(ga&corpo,P(MAG,.85-.10*(Y-21)+.12*((X+Y)%2)))
    for _ in range(46):
        x,y=int(t.r.integers(11,25)),int(t.r.integers(18,40))
        if corpo[y,x] and not pe[y,x] and not ga[y,x]: t.px(x,y,P(VE if t.r.uniform()<.6 else VD,t.r.uniform(.7,1.)),.55)
    t.pintar(t.linha([(27,18),(38,23)],1),P(ESC,.25)); t.px(27,19,P(ESC,.2)); t.px(28,19,P(ESC,.45))
    t.pintar(R(22,17,24,19),H('#241C1C')); t.px(22,17,P(BR,1.)); t.px(21,19,P(BR,.95)); t.px(20,18,P(BR,.9)); t.pintar(R(24,18,26,19),P(VE,.2),.7); t.pintar(R(20,15,25,16),P(VE,.98),.7)
    # asa da frente, aberta para tras-cima
    a1=t.F([(18.4,28),(12,24),(5.6,15),(3.4,6.4),(5.4,5.4),(11,9.4),(16.6,16.6),(20.4,23.6),(21,27)]); t.pintar(np.roll(a1,1,0)&corpo,P(VE,0),.6)
    t.pintar(a1,P(VD,.66-.020*(X-4)-.004*Y),.90)
    for q in ((4,8),(6,14),(9,19.4),(13,24)): t.pintar(t.linha([(19,26),q],1)&a1,P(VD,.18),.42)
    for q in ((5,6),(9,9),(14,14)): t.pintar(t.linha([(19,24),q],1)&a1,P(VD,1.),.55)
    t.vol(t.F([(20.6,28),(16,25.4),(14.8,22),(18,21.4),(21.4,24.4)]),VE,.55,.35,1.)
    for x,y,s in []: t.pintar(t.elip(x,y,s,s),H('#FFFBE0'),.75)
    fim(t,'2x2_beija_flor_no_hibisco.png',.006)
vitrola(); beija()
