from lib import *
def salsicha():
    t=T(64,32,5); X,Y=t.X,t.Y; R=t.R
    PAR=abre('light_blue_terracotta',.09,.5,.22); PAR=abre('#A9CBDD',.10,.8); BR=abre('white_wool',.09); CH=abre('oak_planks',.15,1.,.04); PEL=abre('orange_terracotta',.16,1.35,-.02); ESC=abre('spruce_planks',.14); VM=abre('red_wool',.15); AM=abre('yellow_wool',.13); AZ=abre('blue_wool',.15,.85); GR=abre('#6B9A30',.17); TAP=abre('green_wool',.13,.7,.10); TER=abre('terracotta',.14,1.1); LAR=abre('orange_wool',.13); RO=abre('pink_wool',.12,.8)
    t.pintar(Y>=0,P(PAR,.58+.25*np.cos((X-20)/20)-.01*Y)); t.pintar(((X%6)==2),P(PAR,1.),.35)
    t.pintar(t.poly([(26,1),(38,1),(46,21),(34,21)]),H('#FFF1C9'),.33); t.pintar(t.linha([(32,1),(40,21)],1),P(PAR,.5),.6)
    t.pintar(R(0,18,64,22),P(BR,.85)); t.pintar(Y==18,P(BR,1.)); t.pintar(Y==21,P(BR,.15))
    t.pintar(Y>=22,P(CH,.72-.04*(Y-22)-.24*((Y%4)==1)-.18*(((X+(Y//4)*11)%19)==0)))
    # tapete com franja
    tp=t.poly([(9,25),(56,25),(60,30),(5,30)]); t.pintar(np.roll(tp,1,0),P(ESC,.05),.55); t.pintar(tp,P(TAP,.72-.05*(Y-25))); t.pintar(tp&((Y==26)|(Y==29)),P(BR,.75),.7)
    for y in range(25,31): x0=int(9-(y-25)*.8); 0 if y%2 else (t.pintar(R(x0-2,y,x0,y+1),P(BR,.9)),t.pintar(R(64-x0+1,y,66-x0+1,y+1),P(BR,.6)))
    # quadrinho e vaso
    t.pintar(R(6,4,15,12),P(PAR,0),.5); t.pintar(R(5,3,14,11),P(CH,.85)); t.pintar(R(6,4,13,10),P(BR,.95)); t.mapa(6,4,[".......","..v.v..",".vvvvv.","..vvv..","...v..."],{'v':P(VM,.75)})
    t.sombra(5,24.4,4,1,P(ESC,0),.6); t.pintar(t.poly([(2,18),(8,18),(7,24),(3,24)]),P(TER,.8-.09*(X-2))); t.pintar(R(1,17,10,19),P(TER,.95-.07*(X-1)))
    for a,b,l in [((5,17),(3,9),.75),((5,17),(8,10),.6),((5,17),(1,13),.5),((6,17),(11,14),.45),((5,17),(5,12),.9)]: t.pintar(t.tubo([a,((a[0]+b[0])/2+.3,(a[1]+b[1])/2-1),b],1.5,.5),P(GR,l))
    # ---- cachorro ----
    t.sombra(32,27.6,20,1.4,P(TAP,0),.65,.6)
    # rabo abanando
    t.pintar(t.tubo([(15,17),(11.5,14.5),(10,10),(11,7.5)],1.5,.6),P(PEL,.62))
    # patas de tras (lado de la)
    for x in (19,42): t.pintar(R(x,22,x+3,27),P(PEL,.12)); t.pintar(R(x,26,x+4,27),P(PEL,.2))
    corpo=t.F([(14,18),(16,14.4),(24,13.6),(34,14),(44,13.2),(48,14),(49,19),(46,23),(38,23.4),(28,23),(18,23.6),(14.4,22)]); t.vol(corpo,PEL,.55,.42,2)
    # patas da frente
    for x in (15,45): m=t.F([(x-.6,19),(x+3.8,19),(x+3.2,25),(x+4.4,28),(x,28),(x,24)]); t.pintar(m,P(PEL,.70-.09*(X-x)-.02*(Y-20))); t.pintar(R(x,27,x+4,28),P(PEL,.85)); t.px(x+3,27,P(PEL,.1))
    # sueter de listras
    su=t.F([(18.6,13.2),(26,12.4),(36,12.8),(46,11.8),(47.4,16),(46.6,22),(44,24.2),(34,24.2),(24,24),(19,24.6),(18,19)])
    k=((X-18+np.round(.12*(Y-18)))%14).astype(int); CO=[VM,VM,VM,BR,AZ,AZ,AZ,BR,AM,AM,AM,BR,TAP,TAP]
    g=t.suave(su,2.); gy,gx=np.gradient(g); q=(gy*.9+gx*.3); q/=np.abs(q[su]).max(); sh=.60+.40*q+.09*((X+Y)%2)
    for i,rp in enumerate(CO): t.pintar(su&(k==i),P(rp,sh))
    for x in (18,46): t.pintar(su&(np.abs(X-x)<1),P(VM,.45+.3*(Y%2)))
    # pescoço, cabeca erguida para a direita
    pe=t.F([(43,15),(45,9),(50,8),(52,13),(49,19),(45,18)]); t.vol(pe,PEL,.5,.35,1.5)
    go=t.F([(43,12.4),(48,14.6),(52,13.4),(51.4,16.6),(47,18),(42.6,15.6)]); t.pintar(go,P(VM,.72-.06*(X-43)-.05*(Y-13)+.12*(X%2)))
    ca=t.F([(45,8),(47,4.4),(51.4,3.6),(54,6),(59.6,8.4),(60.6,10.4),(58.4,12.6),(52,13),(47,12)]); t.vol(ca,PEL,.66,.34,1.6)
    t.pintar(ca&(Y>=10)&(X>=53),P(PEL,1.),.55)
    t.pintar(R(59,8,61,10),H('#2E2320')); t.px(59,8,P(BR,.8),.6); t.pintar(R(55,11,59,12),P(PEL,.05),.75); t.px(54,10,P(PEL,.05),.6)
    t.pintar(R(52,6,54,8),H('#2E2320')); t.px(52,6,P(BR,1.)); t.px(53,4,P(PEL,1.))
    t.pintar(R(56,12,58,14),P(RO,.45)); t.px(56,12,P(RO,.8))
    o=t.F([(45.4,5),(48.6,4.6),(50,8),(49.6,13),(47,15.6),(44,14),(43.4,9)]); t.pintar(np.roll(o,1,1)&ca,P(PEL,.1),.55); t.vol(o,PEL,.20,.24,1.5)
    # bolinha
    t.sombra(58,28.4,2.8,.9,P(ESC,0),.6,.4); t.pintar(t.elip(57.5,26.5,2.5,2.5),P(LAR,.95-.12*(X-56)-.12*(Y-25))); t.px(56,25,P(BR,1.))
    fim(t,'2x1_cachorro_salsicha.png',.006)
def iglu():
    t=T(64,32,12); X,Y=t.X,t.Y; R=t.R
    NEV=abre('snow',.13) ; NEV=abre('#C9D9EA',.16); BR=abre('white_wool',.09); AM=abre('yellow_wool',.12); PIN=abre('spruce_planks',.1); PI=abre('#3E6A62',.13,.9,-.07); ESC=abre('blue_wool',.12,.6,-.12); VM=abre('red_wool',.14); MAD=abre('spruce_planks',.14)
    t.lab[:]=t.rampa_campo(['#16213F','#223A62','#3B6386','#6C93A8'],Y/19)
    for _ in range(46):
        x,y=int(t.r.integers(3,61)),int(t.r.integers(3,15)); t.px(x,y,P(BR,1.),t.r.uniform(.25,.95))
    # aurora: fitas com base nitida que se desfazem para cima
    def fita(f,alt,cores,forca,s):
        n=np.random.default_rng(s).uniform(.55,1.,64); n=np.convolve(np.pad(n,2,mode='wrap'),[.2,.3,.3,.2],'same')[2:66]
        for x in range(64):
            b=f(x); h=alt*(.75+.5*n[x])
            for y in range(0,32):
                u=(b-y)/h
                if 0<=u<1 and y<b: t.lab[y,x]=mix(t.lab[y,x],t.rampa_campo(cores,np.array([[u]]))[0,0],forca*(1-u)**1.1*(.45+.6*n[x]))
                elif -1.2/h<u<0: t.lab[y,x]=mix(t.lab[y,x],H(cores[0]),forca*.35)
    fita(lambda x:9+3*math.sin(x/9.+2.2)+x*.03,11,['#8FF0B4','#4FC8A0','#7E62B8'],.75,2)
    fita(lambda x:14.5+2.6*math.sin(x/7.5+.4)-x*.045,13,['#C6F7B0','#5FD69A','#4A9FB0','#8A5FBE'],.95,3)
    # montanhas e pinheiros
    mt=t.poly([(0,20),(6,15),(11,18),(18,13),(27,19),(36,16),(44,19),(52,14),(58,17),(64,15),(64,24),(0,24)]); t.pintar(mt,P(NEV,.12+.05*np.sin(X/2.))); t.pintar(mt&~np.roll(mt,1,0),P(NEV,.45)); t.pintar(mt&~np.roll(mt,2,0),P(NEV,.35),.6)
    def pin(x,b,h,w,v):
        for k in range(4): y0=b-h+k*h/4.8; ww=w*(k+1.5)/5; m=t.poly([(x,y0),(x+ww,y0+h/2.7),(x-ww,y0+h/2.7)]); t.pintar(m,P(PI,v-.05*(X-x))); t.pintar(m&(Y<y0+1.6)&(X<=x),P(NEV,.75),.7)
    for a in [(4,23,11,5,.55),(10,23,7,4,.4),(57,23,12,5.4,.5),(62,24,8,4,.35),(50,22,6,3,.35)]: pin(*a)
    # neve
    e=21.5+1.0*np.sin(X/9.+.6)+.4*np.sin(X/3.1); t.pintar(Y>e,P(NEV,.80-.045*(Y-e)+.05*np.sin(X/5.+Y/2)))
    t.pintar((Y>e)&(Y<=e+1),H('#BFEFD0'),.5)
    # iglu
    t.pintar(t.suave(t.elip(33,25,15,2.2),1.),P(NEV,.0),.55)
    ig=t.elip(30,24,12,14)&(Y<25)&(Y>=10); d=(X+.5-30)/12
    t.pintar(ig,P(NEV,.80-.33*d-.022*(Y-12))); 
    for k,y in enumerate((13,16,19,22)): 
        t.pintar(ig&(Y==y),P(NEV,.22),.75); t.pintar(ig&(Y==y+1)&(d<.4),P(NEV,1.),.35)
    for k,(y0,y1) in enumerate(((11,13),(14,16),(17,19),(20,22),(23,25))): t.pintar(ig&(Y>=y0)&(Y<y1)&(((X+k*3)%6)==0),P(NEV,.22),.7)
    t.pintar(ig&~np.roll(ig,1,0),H('#C9F5D2'),.75)
    # luz de dentro vazando
    t.brilho(R(34,16,44,25)&ig,'#FEC249',2.2,.55)
    tn=(t.elip(39,24.5,7,8)&(Y<25)); t.pintar(tn,P(NEV,.86-.05*(X-33))); t.pintar(tn&~np.roll(tn,1,0),H('#C9F5D2'),.7); t.pintar(tn&((Y==20)|(X==37))&(Y<21),P(NEV,.25),.5)
    pt=t.elip(39.6,25,4.6,5.6)&(Y<25); t.pintar(pt,t.rampa_campo(['#FFE295','#F5B041','#C46A24'],np.hypot(X-39.5,Y-24)/6)); 
    lz=t.poly([(35.5,25),(44,25),(50,31),(35,31)]); t.pintar(t.suave(lz,.9),H('#FEC96A'),.62)
    # esquis fincados, lanterna, pinguim curioso
    for x,rp in ((14,VM),(17,VM)): t.pintar(R(x,12,x+1,25),P(rp,.75)); t.px(x,12,P(rp,1.)); t.pintar(R(x,16,x+1,17),P(BR,1.)); t.pintar(R(x-1,24,x+2,26),P(NEV,.95))
    M=[".ppp.","ppppp","pkwkp","pwoow","pwwwp","pwwwp","PwwwP",".o.o."]
    t.pintar(t.suave(t.elip(51,28.7,4,1),.6),P(NEV,0),.6)
    for j,l in enumerate(M):
        for i,c in enumerate(l):
            if c!='.': t.px(48+i,20+j,{'p':P(ESC,.75-.10*i),'P':P(ESC,.15),'k':H('#16213F'),'w':P(BR,.95-.05*i),'o':H('#F5A03A')}[c])
    t.pintar(R(48,24,53,25),P(VM,.8)); t.px(48,25,P(VM,.5)); t.px(48,26,P(VM,.7))
    for x,y in [(47,28),(45,29),(43,28),(8,27),(20,29),(26,28)]: t.px(x,y,P(NEV,.3),.6)
    for _ in range(12): x,y=int(t.r.integers(3,61)),int(t.r.integers(25,29)); t.px(x,y,P(BR,1.),.7)
    fim(t,'2x1_iglu_e_aurora.png',.006)
salsicha(); iglu()
