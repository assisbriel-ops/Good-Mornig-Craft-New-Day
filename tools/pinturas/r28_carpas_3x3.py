# 3x3 "Lago das carpas": visto de cima. Água dos prismarinhos, carpas nas lãs, vitórias-régias, pedra e musgo da GM.
from base27 import *
t=Tela(96,96,11); X,Y=t.xx+.5,t.yy+.5
AZL=ramp('block/blue_wool'); AC=(ramp('block/cyan_wool')*.72+AZL*.28)*np.array([1,.62,.62]); AG=AC*np.array([.76,.95,.95]); NEN=ramp('block/moss_block')*.55+ramp('block/green_wool')*.45; PED=ramp('block/stone'); MUS=ramp('block/moss_block')
BR=ramp('block/white_wool'); LA=ramp('block/orange_wool'); VM=ramp('block/red_wool'); PR=ramp('block/black_wool'); AM=ramp('block/yellow_wool'); RO=ramp('block/pink_wool')
def ruido(e,s):
    a=np.random.default_rng(s).uniform(0,1,(96//e+3,96//e+3)); im=Image.fromarray((a*255).astype(np.uint8)).resize(((96//e+3)*e,)*2,Image.BICUBIC); return np.array(im)[:96,:96]/255.
n1=ruido(16,1);n2=ruido(6,2)
d=np.hypot(X-46,Y-50)/62
t.lab[:]=P(AG,.8-.6*(1-d)+(n1-.5)*.5+(n2-.5)*.15)*.72+P(AC,.35+d*.3)*.28
# fundo: seixos quase apagados
r=np.random.default_rng(5)
for _ in range(60):
    x,y=r.uniform(2,94,2); t.pintar(t.elip(x,y,r.uniform(1.5,3.5),r.uniform(1.2,2.5)),P(PED,r.uniform(.2,.8)),.13)
for cx,cy,R in [(50,46,9),(50,46,14),(22,52,6)]:
    dd=np.abs(np.hypot(X-cx,(Y-cy)*1.08)-R); t.pintar((dd<.6)&(n2>.42),P(AC,1),.45)
def carpa(cx,cy,L,ang,curva,base,man,seed,larg=.155):
    """espinha em arco; perfil de largura; manchas; nadadeiras translúcidas"""
    N=80; s=np.linspace(0,1,N); a=ang+curva*(s-.35)+.25*np.sin(s*5)*np.sign(curva)*s
    px=np.cumsum(-np.cos(a))*L/N; py=np.cumsum(-np.sin(a))*L/N; px+=cx-px[N//2]; py+=cy-py[N//2]
    def desenha(dx,dy,sombra=False):
        D=np.hypot(X[...,None]-px-dx,Y[...,None]-py-dy); w=L*larg*np.interp(s,[0,.05,.13,.25,.42,.7,.86,1],[.3,.5,.76,.94,1,.55,.25,.16])
        k=np.argmin(D-w,axis=-1); dist=np.take_along_axis(D,k[...,None],-1)[...,0]; corpo=dist<=w[k]
        lado=(-(X-px[k]-dx)*np.sin(a[k])+(Y-py[k]-dy)*np.cos(a[k]))/np.maximum(w[k],.5)
        # cauda e nadadeiras
        nad=np.zeros_like(corpo)
        ex,ey=px[-1]+dx,py[-1]+dy; ta=a[-1]
        for g in (-.42,.42):
            q=ta+g; nad|=t.poly([(ex+math.cos(ta)*2,ey+math.sin(ta)*2),(ex-math.cos(q)*L*.27,ey-math.sin(q)*L*.27),(ex-math.cos(ta+g*.2)*L*.13,ey-math.sin(ta+g*.2)*L*.13)])
        for sg in (-1,1):
            i=int(N*.27); q=a[i]+sg*1.0; bx=px[i]+dx-math.sin(a[i])*sg*w[i]*-.7*-1; by=py[i]+dy+math.cos(a[i])*sg*w[i]*.7
            ox,oy=-math.cos(a[i]-sg*1.0),-math.sin(a[i]-sg*1.0)
            nad|=t.poly([(bx,by),(bx+ox*L*.2,by+oy*L*.2),(bx-math.cos(a[i])*L*.13,by-math.sin(a[i])*L*.13)])
        if sombra: t.pintar(t.suave(corpo|nad,1.0),P(AG,0)*np.array([.75,1,1]),.5); return
        t.pintar(nad&~corpo,P(base,.75),.62)
        luz=.92-.55*np.clip(lado*.5+.35,0,1)**1.3
        t.pintar(corpo,P(base,luz))
        rr=np.random.default_rng(seed)
        for sc,h,v in [(s0,v0,z0) for s0,v0,z0 in zip([.08,.33,.56,.78],rr.uniform(-.45,.45,4),rr.uniform(.8,1.25,4))]:
            i=int(sc*N); mx=px[i]+dx-math.sin(a[i])*w[i]*h; my=py[i]+dy+math.cos(a[i])*w[i]*h
            m=((X-mx)**2+(Y-my)**2)<(L*.092*v+(n2-.5)*2)**2; t.pintar(m&corpo,P(man,luz*.95))
        t.pintar(corpo&(np.abs(lado)<.16)&(s[k]>.3)&(s[k]<.75),P(base,1),.35)
        for sg in (-1,1):   # olhos
            i=int(N*.07); ox=px[i]+dx-math.sin(a[i])*w[i]*.75*sg; oy=py[i]+dy+math.cos(a[i])*w[i]*.75*sg
            t.pintar((np.floor(X)==math.floor(ox))&(np.floor(Y)==math.floor(oy)),P(PR,.2))
    desenha(3,4,True); desenha(0,0)
carpa(37,37,40,2.5,1.5,BR,LA,3)
carpa(62,58,42,-.7,1.5,LA,BR,8)
carpa(29,69,30,-2.2,-1.2,AM,AM,2)
carpa(70,27,25,.4,-1.1,VM,BR,5)
# água por cima: véu e ondas
t.pintar(np.ones((96,96),bool),P(AC,.6),.10)
def folha(cx,cy,R,ab,v):
    an=np.arctan2(Y-cy,X-cx); D=np.hypot(X-cx,Y-cy); df=np.abs((an-ab+math.pi)%(2*math.pi)-math.pi)
    m=(D<R)&~((df<.24)&(D>R*.12))
    ms=np.roll(np.roll(m,3,0),2,1); t.pintar(t.suave(ms,.8),P(AG,0)*np.array([.75,1,1]),.5)
    ner=np.abs(((an-ab)/(math.pi/5)+.5)%1-.5)*D*(math.pi/5)
    s=v+.16*(-(X-cx)-(Y-cy))/R/1.4+(n2-.5)*.25
    t.pintar(m,P(NEN,s)); t.pintar(m&(ner<.55)&(D<R*.85)&(D>1),P(NEN,s+.28)); t.pintar(m&(D>R-1.1),P(NEN,s-.25))
folha(82,76,13,3.6,.6); folha(95,57,10,2.6,.45); folha(64,90,10,4.4,.5); folha(11,13,11,.9,.55); folha(30,6,8,2,.42); folha(83,6,9,2.4,.5); folha(50,12,5,1.2,.62); folha(9,46,6,.2,.5)
# flor de lótus sobre a folha grande
fx,fy=80,75
for R,n,o,c,l in [(7.6,8,0,RO,.45),(5.6,7,.4,RO,.8),(3.4,5,.2,BR,.85)]:
    for i in range(n):
        q=o+i*2*math.pi/n; ex,ey=fx+math.cos(q)*R*.55,fy+math.sin(q)*R*.55
        u=(X-ex)*math.cos(q)+(Y-ey)*math.sin(q); w=-(X-ex)*math.sin(q)+(Y-ey)*math.cos(q)
        t.pintar((u/(R*.5))**2+(w/(R*.27))**2<=1,P(c,l+.18*(-math.cos(q)-math.sin(q))/1.4+u/R*.25))
t.pintar(t.elip(fx,fy,1.8,1.8),H('#FEC249'))
# margem de pedra e musgo no canto de baixo
for x,y,a,b,v in [(3,90,12,9,.5),(19,95,11,7,.65),(35,98,9,6,.45),(2,75,7,8,.7)]:
    m=t.elip(x,y,a,b); ms=np.roll(np.roll(m,-2,0),2,1); t.pintar(t.suave(ms,1),P(AG,0)*np.array([.75,1,1]),.45)
    e=((X-x)/a)*-.5+((Y-y)/b)*-.6; t.pintar(m,P(PED,v+e*.75+(n2-.5)*.55-np.where(e<-.38,.3,0)))
    t.pintar(m&(e+(n1-.5)*1.2+(n2-.5)*1.7>.28),P(MUS,.5+e*.4+(n2-.5)*.4))
# pétalas soltas
for x,y in [(47,70),(48,70),(55,30),(20,28),(21,29),(72,47),(73,47)]: t.pintar((np.floor(X)==x)&(np.floor(Y)==y),P(RO,.9))
fim(t,'carpas.png')
