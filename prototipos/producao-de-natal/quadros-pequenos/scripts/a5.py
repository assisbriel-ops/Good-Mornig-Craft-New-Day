from lib import *
def tartaruga():
    t=T(96,96,21); X,Y=t.X,t.Y; R=t.R
    AG=abre('cyan_wool',.2,.7,.05); GR=abre('#6B9A30',.18,.9); PEL=abre('sand',.15,1.1); CAS=abre('oak_planks',.17,1.15,.02); MEL=abre('#DDBB78',.14); ESC=abre('spruce_planks',.14); BR=abre('white_wool',.08); PED=abre('stone',.13); ARE=abre('sand',.12)
    CO={k:abre(k+'_coral_block',.18) for k in ('tube','brain','bubble','fire','horn')}; LAR=abre('orange_wool',.16); AM=abre('yellow_wool',.15); AZ=abre('blue_wool',.15); PIL=abre('dark_oak_planks',.1)
    VT=abre('#7FA85A',.20,.8)
    n1,n2=t.ruido(24,1),t.ruido(8,2)
    t.lab[:]=t.rampa_campo(['#CFF0E4','#8FD0CC','#4FA6B0','#2F7F94','#275F7C'],Y/88+.10*n1+.10*np.abs(X-40)/60)
    # raios de sol
    for x0,w,a in [(16,5,.34),(30,8,.42),(47,4,.3),(58,7,.30),(76,5,.18)]:
        m=t.poly([(x0,0),(x0+w,0),(x0+w*2.3+20-(40-x0)*.2,80),(x0+20-w*.6-(40-x0)*.2,80)]); t.pintar(t.suave(m,1.2)*np.clip(1-Y/74,0,1),H('#EFFFF0'),a)
    # superficie: rede de luz
    for _ in range(26):
        x,y=t.r.uniform(2,94),t.r.uniform(2,11); t.pintar(R(int(x),int(y),int(x+t.r.uniform(3,9)),int(y)+1),H('#F4FFF6'),.55*(1-y/14))
    # recife distante
    def morro(b,cor,a,sd,am): 
        n=np.interp(np.arange(96),np.linspace(0,95,14),np.random.default_rng(sd).uniform(-am,am,14)); m=Y>(b+n)[None,:]; t.pintar(m,H(cor),a); return m
    morro(70,'#4A93A2',.55,3,6); morro(77,'#357A90',.65,8,5)
    # cardume ao longe
    for x,y in [(66,18),(71,16),(74,20),(79,17),(70,22),(83,21),(77,24),(63,22),(87,18)]: t.pintar(R(x,y,x+3,y+1)|R(x+1,y-1,x+2,y+1)|R(x+4,y-1,x+5,y+2)|R(x+3,y,x+4,y+1),H('#2F7F94'),.60)
    # chao de areia
    ch=Y>88+1.5*np.sin(X/9.); t.pintar(ch,P(ARE,.55-.06*(Y-90)+.5*n2)); t.pintar(ch,P(AG,.45),.30)
    # ---- tartaruga: nada para a esquerda, subindo ----
    def esc(m,rp,v,cel=3.,sd=1):
        """escamas: manchas verde-escuras com vao claro"""
        P0=np.random.default_rng(sd).uniform(-.8,.8,(60,60,2)); d1=np.full(X.shape,99.); d2=d1.copy()
        for i in range(int(96/cel)+1):
            for j in range(int(96/cel)+1):
                q=np.hypot(X+.5-(i+.5+.4*P0[i,j,0])*cel,Y+.5-(j+.5+.4*P0[i,j,1])*cel); d2=np.where(q<d1,d1,np.minimum(d2,q)); d1=np.minimum(d1,q)
        t.pintar(m,P(rp,v)); t.pintar(m&(d2-d1<1.0),P(PEL,np.clip(v+.25,0,1)),.72)
    g=lambda m,r=2.5:(lambda q:q/(np.abs(q[m]).max()+1e-6))(sum(k*d for k,d in zip((.85,.45),np.gradient(t.suave(m,r)))))
    # nadadeiras de tras/longe
    f=t.F([(41,34),(47,27),(56,19),(62,17),(60,24),(54,32),(49,38)]); esc(f,VT,.30+.18*g(f),3.2,4); t.pintar(f,P(AG,.6),.25)
    f=t.F([(70,54),(77,58),(84,66),(82,69),(74,66),(66,60)]); esc(f,VT,.42+.2*g(f),3,6)
    f=t.F([(76,46),(83,46),(91,50),(90,54),(82,53),(75,52)]); esc(f,VT,.35+.2*g(f),3,7)
    # barriga e casco
    bar=t.F([(28,46),(40,58),(56,62),(70,60),(79,53),(70,50),(40,46)]); t.vol(bar,PEL,.42,.3,2)
    c=t.F([(27.6,42),(31,34),(40,28),(52,26.6),(64,30.6),(74,38.6),(81,50),(76,55.4),(64,58),(50,56.6),(38,52.6),(30,47.6)]); q=g(c,5)
    t.pintar(c,P(CAS,.52+.42*q))
    # placas do casco, em curva: linha central de hexagonos + costelas
    v=lambda x,y:(x,y)
    cent=[[(33,37),(38,33),(44,34),(45,40),(39,42),(34,41)],[(46,33.4),(53,32.6),(58,36),(58,42),(52,44),(47,40.6)],[(60,36.4),(66,37.6),(70,42.4),(70,47.4),(64,47.6),(60,42.8)]]
    lat=[[(32,42.6),(38.6,43.6),(42,50.6),(37.4,49.4),(32,45.8)],[(40.6,43.4),(46,42),(51,45.6),(53,53.6),(44.6,51.8)],[(53,45.6),(59,43.8),(63.4,49),(65,54.6),(55,54.2)],[(65.4,49.2),(71,49),(76,51.4),(73.6,53.4),(67,54.4)],
         [(38,31.6),(42,29.4),(50,28.4),(52,31),(45,32.2)],[(54,31),(53,28.4),(61,31.4),(65.6,35.4),(59.4,34.8)],[(68,37.4),(72,41),(77,47.4),(72.2,46.6),(71.4,42)]]
    t.pintar(c,P(CAS,.22+.2*q)); 
    for k,p in enumerate(cent+lat):
        m=t.F(p,reto=True,cob=.42)&c; pc=np.array(p).mean(0); dd=np.hypot(X+.5-pc[0],Y+.5-pc[1]); an=np.arctan2(Y+.5-pc[1],X+.5-pc[0])
        t.pintar(m,P(CAS,.60+.34*q-.03*dd+.10*(np.cos(an*7+k)>.3)*(dd>1.6))); t.pintar(m&(dd<2.6),P(MEL,.55+.35*q),.55); t.pintar(m&~np.roll(m,1,0),P(MEL,.75+.25*q),.55)
    bd=c&~(np.roll(c,-2,0)&np.roll(c,-1,1)&np.roll(c,1,1)); t.pintar(bd&(Y>42),P(MEL,.42+.25*((X//4)%2)-.008*(X-30)),.85)
    # luz da superficie dançando no casco
    t.pintar(c&(Y<46)&(np.abs(np.sin(X*.33+1.8*np.sin(Y*.42)))<.13),H('#F4FFE8'),.14)
    # cabeca
    pe=t.F([(32,38),(27,37),(22,38.6),(22,47),(28,49),(34,48)]); esc(pe,VT,.50+.25*g(pe),3,3); t.pintar(pe&(Y>45),P(PEL,.5),.7)
    cb=t.F([(26,36),(20,33.4),(13,34.6),(8.4,39),(7.4,43.4),(10,47),(17,48.6),(24,47.4),(27.4,42)]); 
    esc(cb,VT,.60+.30*g(cb),3.6,9); t.pintar(cb&(Y>=44),P(PEL,.80-.07*(Y-44))); t.pintar(cb&(Y>=43)&(X<11),P(PEL,.62))
    t.pintar(t.linha([(7,44),(12,44),(17,42),(19,40)],1)&cb,P(ESC,.25),.85)
    t.pintar(t.elip(14.6,39.6,2.5,2.4),P(PEL,.75)); t.pintar(R(13,38,16,41),H('#231E1C')); t.px(13,38,P(BR,1.)); t.pintar(R(12,36,17,37),P(VT,.12)); t.px(9,40,P(ESC,.2))
    t.pintar(t.suave(t.elip(18.6,43.6,1.6,1),.5),P(LAR,.7),.35)
    # nadadeira da frente, aberta para baixo
    f=t.F([(33,46),(40,46),(43,51),(42,60),(37,70),(29,78),(24.6,79),(26,71),(29,61),(30.6,52)]); t.pintar(t.suave(np.roll(np.roll(f,1,0),2,1),.8)*(c|bar),P(CAS,0),.6); esc(f,VT,.52+.34*g(f,3)-.004*(Y-46),3.7,12); t.pintar(f&~np.roll(f,1,1),P(PEL,.85),.7)
    # ---- corais da frente ----
    def bolhudo(cx,cy,w,h,rp,passo=3):
        m=t.elip(cx,cy,w,h); v=t.vol(m,rp,.52,.40,3); t.pintar(m&(np.sin(X*1.5+2*np.sin(Y*.8))>.55),P(rp,.18),.40)
    def ramos(x,b,h,rp,n,sd,ab=.55):
        rr=np.random.default_rng(sd)
        def r_(x,y,a,L,w,k):
            x2,y2=x+L*math.sin(a),y-L*math.cos(a); m=t.tubo([(x,y),((x+x2)/2+rr.uniform(-.6,.6),(y+y2)/2),(x2,y2)],w,w*.8); vv=.55-.13*(k==n)+.03*(b-y)/2; t.pintar(m,P(rp,np.clip(vv+.25*(m&~np.roll(m,1,1)),0,1))); t.px(int(x2),int(y2-w*.5),P(rp,1.))
            if k>1:
                for s in (-1,1): r_(x2,y2,a*.6+s*rr.uniform(ab*.7,ab*1.2),L*.76,w*.82,k-1)
        r_(x,b,0,h,1.5,n)
    ramos(84,90,9,CO['fire'],4,2); bolhudo(70,93,9,8,CO['brain']); ramos(60,92,5,CO['horn'],3,5,.7)
    for x,h in [(8,17),(12,22),(16,15),(4,12),(20,10)]:
        m=R(x-2,90-h,x+2,96)|t.elip(x,90-h,2,1.2); t.pintar(m,P(CO['tube'],.62-.12*(X-x)-.012*(Y-70))); t.pintar(t.elip(x,90-h,2.,1.1),P(CO['tube'],1.)); t.pintar(t.elip(x,90-h+.2,1.1,.6),P(CO['tube'],0))
    bolhudo(27,95,8,6,CO['bubble']); bolhudo(91,95,8,6,CO['bubble']); ramos(41,93,5,CO['fire'],3,9,.6)
    bolhudo(50,96,7,4,CO['brain'])
    # estrela-do-mar na areia
    for k in range(5): a=k*2*math.pi/5-.3; t.pintar(t.tubo([(59,93.4),(59+3.2*math.sin(a),93.4-2.6*math.cos(a))],1.1,.5),P(LAR,.75-.1*math.sin(a)))
    # peixes de perto
    def peixe(x,y,rp,rp2,d=1):
        M=["..aaa...a",".aabaa.aa","akabaaaaa",".aabaa.aa","..aaa...a"]
        for j,l in enumerate(M):
            for i,ch in enumerate(l):
                if ch!='.': t.px(x+(i if d>0 else 8-i),y+j,{'a':P(rp,.95-.13*j),'b':P(rp2,.95-.08*j),'k':H('#231E1C')}[ch])
    peixe(47,71,LAR,BR); peixe(58,77,LAR,BR); peixe(75,72,AM,AZ,-1); peixe(12,60,AZ,AM,-1)
    G=[".www.","w...w","w.W.w","w...w",".www."]; g=[".ww.","wW.w","w..w",".ww."]; p=["ww","ww"]
    G[1]="wW..w"; G[2]="w...w"
    for x,y,M in [(4,30,g),(5,25,p),(7,18,G),(5,13,p),(86,38,g),(89,31,G),(87,27,p)]:
        t.mapa(x,y,M,{'w':H('#DDF6EE'),'W':H('#FFFFFF')})
    fim(t,'3x3_tartaruga_no_recife.png',.007)
def roda():
    t=T(96,96,33); X,Y=t.X,t.Y; R=t.R
    BR=abre('white_wool',.09); VM=abre('red_wool',.17); AM=abre('yellow_wool',.15); AZ=abre('blue_wool',.16,.9); LAR=abre('orange_wool',.15); GR=abre('green_wool',.15); RO=abre('pink_wool',.14); LI=abre('purple_wool',.14); CI=abre('cyan_wool',.15); MET=abre('#EDE6DA',.17); MAD=abre('spruce_planks',.16); ESC=abre('dark_oak_planks',.12); NOI=abre('#4A3A66',.12,.9); CAR=abre('oak_planks',.15)
    n1,n2=t.ruido(24,3),t.ruido(9,4)
    CEU=['#3C3A72','#6A4C92','#B4608E','#E98A78','#F9BC78','#FFE0A0']
    t.lab[:]=t.rampa_campo(CEU,Y/70+.05*n1)
    for _ in range(26): x,y=int(t.r.integers(3,92)),int(t.r.integers(3,22)); t.px(x,y,P(BR,1.),t.r.uniform(.35,.9)*(1-y/30))
    # nuvens compridas
    for cx,cy,w,c,a in [(14,30,13,'#F2A08C',.55),(22,33,9,'#FFD0A0',.5),(82,24,12,'#C8709A',.55),(74,42,16,'#FFD6A0',.45),(10,47,12,'#FFE6B8',.5),(88,50,9,'#FFEBC0',.5)]: t.pintar(t.suave(t.elip(cx,cy,w,1.7)|t.elip(cx+w*.2,cy-1.4,w*.5,1.6),.7),H(c),a)
    # colinas e cidadezinha
    m=Y>66-4*np.sin(X/17.+.6)-1.2*np.sin(X/6.); t.pintar(m,H('#9A5C86'),.75); m2=Y>70-2.5*np.sin(X/12.+3); t.pintar(m2,H('#6B4676'),.85)
    for _ in range(16): x,y=int(t.r.integers(3,92)),int(t.r.integers(68,73)); t.px(x,y,H('#FFE295'),.85)
    # ---- roda ----
    cx,cy,RR=48.,38.,29.; d=np.hypot(X+.5-cx,Y+.5-cy)
    t.pintar(t.suave(np.abs(d-RR)<2.5,3.),H('#FFD98A'),.38); t.brilho(d<5,'#FFE295',5,.6)
    # pernas
    for x1,x2 in ((36,40),(56,60)):
        s=-1 if x1<48 else 1; m=t.poly([(48+s*.2,38),(48+s*2.6,38),(48+s*17.6,80),(48+s*14.2,80)]); t.pintar(m,P(MET,.55 if s<0 else .35)-np.array([.08,0,0])); t.pintar(m&~np.roll(m,1,1),P(MET,.85),.8)
    t.pintar(R(37,64,60,66),P(MET,.35)); 
    N=12
    for k in range(N):
        a=2*math.pi*k/N+.13; p=(cx-.5+RR*math.sin(a),cy-.5-RR*math.cos(a)); t.pintar(t.linha([(47,37),p],1),P(MET,.62)); 
        b=a+math.pi/N; q1=(cx-.5+17*math.sin(b),cy-.5-17*math.cos(b)); t.pintar(t.linha([q1,p],1),P(MET,.30),.65); a3=a+2*math.pi/N; t.pintar(t.linha([q1,(cx-.5+RR*math.sin(a3),cy-.5-RR*math.cos(a3))],1),P(MET,.30),.65)
    t.pintar(np.abs(d-RR)<.75,P(MET,.70-.006*(X-48)-.004*(Y-38))); t.pintar(np.abs(d-(RR-3))<.5,P(MET,.42)); t.pintar(np.abs(d-17)<.5,P(MET,.5))
    for k in range(48):
        a=2*math.pi*k/48; x,y=int(cx+RR*math.sin(a)),int(cy-RR*math.cos(a)); (k%2==0) and t.px(x,y,H('#FFF6CF'))
    for k in range(24): a=2*math.pi*k/24; t.px(int(cx+17*math.sin(a)),int(cy-17*math.cos(a)),H('#FFE295'),.9)
    t.pintar(d<5,P(VM,.62-.05*(X-48)-.05*(Y-38))); t.pintar(d<3.4,P(AM,.80-.05*(X-48)-.05*(Y-38))); 
    st=["..w..",".www.","wwwww",".www.",".w.w."]; t.mapa(46,36,st,{'w':P(BR,1.)})
    cores=[VM,AM,CI,LAR,LI,GR,VM,AM,AZ,LAR,RO,CI]
    for k in range(N):
        a=2*math.pi*k/N+.13; x,y=int(round(cx+RR*math.sin(a)))-4,int(round(cy-RR*math.cos(a))); rp=cores[k]
        t.px(x+4,y,P(MET,1.)); t.px(x+4,y+1,P(MET,.4))
        M=["...aaa...","..aaaaa..",".aaaaaaa.",".p.....p.",".p.....p.",".bbbbbbb.",".ccccccc.","..bbbbb.."]
        for j,l in enumerate(M):
            for i,ch in enumerate(l):
                if ch=='.':
                    if j in(3,4) and 1<i<7: t.px(x+i,y+2+j,H('#FFE9B0' if (i+j)%5 else '#FFD27A'))
                    continue
                t.px(x+i,y+2+j,{'a':P(rp,.98-.075*i-.03*j),'p':P(MET,.85 if i<4 else .45),'b':P(rp,.80-.075*i-.05*(j-5)),'c':P(rp,.42-.045*i)}[ch])
        if k in (2,4,7,9,11): 
            i=3 if k%2 else 5; t.px(x+i,y+5,P(MAD,.5)); t.px(x+i,y+6,P(cores[(k+3)%12],.75))
    # ---- chao do parque ----
    ch=Y>=80; t.pintar(ch,t.rampa_campo(['#A8748A','#7C5680','#54406C'],(Y-80)/15)); 
    for y in (82,85,89,93): t.pintar(Y==y,H('#4A3A66'),.35)
    for _ in range(60): x,y=int(t.r.integers(2,90)),int(t.r.integers(81,94)); t.pintar(R(x,y,x+int(t.r.integers(2,5)),y+1),H('#C98E94'),.28)
    # plataforma e cerquinha
    t.pintar(R(30,76,67,81),P(MAD,.60-.10*(Y-76)+.05*np.sin(X))); t.pintar(R(30,76,67,77),P(CAR,.95)); 
    for x in range(30,67,3): t.px(x,78,H('#FFE295')); 
    # tenda listrada
    def tenda(x0,w,topo,base,rp,sd):
        c=x0+w/2; m=t.poly([(c,topo),(x0+w,base),(x0,base)]); u=(X+.5-c)/np.maximum((Y-topo+1)/(base-topo+1)*w/2,.6); f=np.floor((u+1)*3.5).astype(int)
        t.pintar(m,np.where((f%2==0)[...,None],P(rp,.80-.28*u),P(BR,.88-.28*u))); 
        co=R(x0+2,base,x0+w-2,82); f2=((X-x0-2)*7//max(1,w-4)).astype(int); t.pintar(co,np.where((f2%2==0)[...,None],P(rp,.55-.010*(X-x0)),P(BR,.62-.012*(X-x0)))); 
        for x in range(int(x0),int(x0+w)): h=2 if (x-int(x0))%4 in(1,2) else 1; t.pintar(R(x,base,x+1,base+h),P(AM,.85-.01*(x-x0)))
        ab=t.poly([(c,base+2),(c+4,82),(c-4,82)]); t.pintar(ab,t.rampa_campo(['#FFE9B0','#F5B04A'],(Y-base)/12))
        t.pintar(R(int(c),topo-5,int(c)+1,topo+1),P(MET,.7)); t.pintar(t.poly([(c+(1 if c>48 else -1),topo-5),(c+(5 if c>48 else -5),topo-4),(c+(1 if c>48 else -1),topo-2)]),P(rp,.8))
    tenda(2,24,63,71,VM,1); tenda(72,22,64,72,CI,2)
    # barraca de pipoca
    t.sombra(68,87.6,6,1.2,H('#3A2E54'),.6)
    t.pintar(R(63,79,73,86),P(VM,np.where((X%2)==0,.7,.5))); t.pintar(R(63,73,73,79),H('#FFE9B0')); t.pintar(R(64,76,72,79),P(BR,.9)); 
    for x,y in [(65,75),(68,75),(70,75),(66,77),(69,77),(71,77)]: t.px(x,y,P(AM,.75))
    t.pintar(R(62,70,74,73),np.where((((X-62)//2)%2==0)[...,None],P(VM,.8),P(BR,.95))); t.pintar(R(62,72,74,73)&((X//2)%2==0),P(VM,.4)); 
    for x in (64,71): t.pintar(t.elip(x+.5,87,1.7,1.7),P(AM,.7)); t.px(x,86,P(ESC,.3))
    # poças de luz no chão
    for x,w in ((15,9),(48,16),(83,8)): t.pintar(t.suave(t.elip(x,85,w,2.6),1.6),H('#FFCB86'),.45)
    # gente: mae e filha com balao, de costas, olhando a roda
    t.sombra(45,94,8,1.2,H('#3A2E54'),.6)
    PEL=abre('#D9A07A',.1)
    A=["..hhh..",".hhhhh.",".hhhhh.",".hhhhh.","..hph..",".vvvvv.","vvvvvvv","vvvvvvv","v.vvv.v","p.vvv.p","..vvvv.",".vvvvvv",".vvvvvv","..p..p.","..b..b."]
    B=[".r...r.","hhhhhhh",".hhhhh.",".hhhhh.","..ppp..",".aaaaa.","aaaaaaa","p.aaa.p",".aaaaa.","..p.p..","..b.b.."]
    for x0,y0,M,rc in ((38,79,A,{'v':AZ,'h':MAD}),(47,83,B,{'a':AM,'h':CAR,'r':VM})):
        for j,l in enumerate(M):
            for i,ch in enumerate(l):
                if ch!='.': t.px(x0+i,y0+j,{'p':P(PEL,.8-.07*i),'b':P(VM,.3)}.get(ch,P(rc[ch],.85-.07*i-.015*j) if ch in rc else P(VM,.5)))
    t.pintar(t.linha([(53,90),(56,84)],1),P(BR,.9),.7); b=t.elip(56.5,80.5,2.8,3.4); t.pintar(b,P(RO,.95-.09*(X-54)-.06*(Y-78))); t.px(55,79,P(BR,1.)); t.px(56,84,P(RO,.3))
    fim(t,'3x3_roda_gigante.png',.007)
tartaruga(); roda()
