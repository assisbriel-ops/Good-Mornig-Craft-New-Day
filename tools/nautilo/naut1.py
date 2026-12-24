"""Nautilo adulto (1.21.11), rodada 1: tres caminhos. Cada pixel sabe onde esta em 3D, entao as listras passam pelas quinas sem quebrar."""
from molde import *
T='/home/user/assisbriel-ops/good-mornig-craft-new-day/assets/minecraft/textures/'
van=np.array(Image.open(V).convert('RGBA'))
NOMES=['frente','oeste','leste','tras','topo','base']
CREME=['#A79C86','#B9AF9A','#C6BDA9','#D1C9B6','#DDD6C3','#E6DFCD','#EDE7D8']   # la da ovelha e concha da GM
LAR=['#6B3512','#904622','#A8512A','#B5592F','#C06C30','#CD7F45']                # concha da GM
RAMP=lambda h:oklab(de_hex(h))
def tom(R,t):                                              # t 0..1 na rampa, continuo
    t=np.clip(t,0,1)*(len(R)-1);i=min(int(t),len(R)-2);return R[i]+(R[i+1]-R[i])*(t-i)
def grao(sem=3):                                           # grao fixo por ponto 3D, em tracos
    r=np.random.default_rng(sem);g=r.normal(0,1,(48,48,48));return np.clip((g+np.roll(g,1,2)*.7+np.roll(g,1,0)*.4)/1.3,-1.8,1.8)
CR,LA=RAMP(CREME),RAMP(LAR)
C0=(-.5,9.2)                                               # centro do caracol (z, altura)
def polar(z,y):
    dz,dy=z-C0[0],y-C0[1];return np.hypot(dz,dy*1.06),np.degrees(np.arctan2(dy,dz))%360
def pinta(casco,bicho,sem=3):
    out=np.zeros_like(van);G_=grao(sem)
    for c in NAUTILO:
        for k,((u,v),(w,h),o,di,dj,n) in enumerate(faces(c)):
            for j in range(h):
                for i in range(w):
                    if v+j>=128 or u+i>=128 or not van[v+j,u+i,3]: continue
                    p=o+di*(i+.5)+dj*(j+.5);q=np.floor(p+16).astype(int)%48;g=G_[q[0],q[1],q[2]]
                    f=casco if c['n'] in('casco','saia','fundo') else bicho
                    L=f(c['n'],NOMES[k],p,n,g,i,j)
                    out[v+j,u+i,:3]=np.clip(np.rint(rgb(np.array(L).reshape(1,3))[0]),0,255);out[v+j,u+i,3]=255
    return out
def volume(p,n):                                           # luz de cima, quina arredondada
    x,y,z=p;t=.74+.018*(y-9)
    if abs(n[0])>.5: r,_=polar(z,y);t-=.0016*max(0,r-6)**2
    else: t-=.0045*max(0,abs(x)-3)**2
    return t-(.10 if n[1]<-.5 else 0)
def abertura(p): return p[1]<8 and p[2]>4
def miolo(nome,n,p,g):                                     # dentro da boca da concha
    return tom(RAMP(['#3A2A20','#5A4234','#7A6049']),.35+.05*p[1]+.09*g)
# ---------- casco
def casco1(nome,face,p,n,g,i,j):                           # listra de tigre do nautilo real
    if nome=='fundo': return miolo(nome,n,p,g)
    x,y,z=p;r,a=polar(z,y);t=volume(p,n)+.045*g
    if abs(n[0])>.5 and r<2.1: return tom(LA,.12+.12*g+(.25 if r>1.2 else 0))
    lat=0 if abs(n[0])>.5 else (7-abs(x))*2.6
    f=(a+r*7.5+lat+4)/36.;d=abs(f-round(f))*2                # 10 listras, curvas
    forca=np.clip(min((a-8)/30,(262-a)/60),0,1)            # somem na barriga e na beira da boca
    larg=.54*forca*np.clip((r-2.2)/2.2,.35,1)
    if n[1]<-.5 or forca<.3 or (abs(n[0])>.5 and y<3.2): larg=0
    if d<larg: return tom(LA,.66-.45*(1-d/max(larg,.01))*.6+.09*g+.02*(y-9))
    if d<larg+.13 and larg>.1: t-=.11
    return tom(CR,t)
FASE=3
def casco2(nome,face,p,n,g,i,j):                           # os bracos largos do item
    if nome=='fundo': return miolo(nome,n,p,g)
    x,y,z=p;r,a=polar(z,y);t=volume(p,n)+.045*g
    if abs(n[0])>.5 and r<2.3: return tom(LA,.05+.1*g+(.3 if r>1.3 else 0))
    lat=0 if abs(n[0])>.5 else 0
    rr=r
    f=((a-rr*7+lat+FASE)/72.)%1
    if (n[1]<-.5 and z>-4) or (abertura(p) and abs(n[0])>.5 and z>8): return tom(CR,t)
    if f<.44: return tom(LA,.72-.30*(f/.44)+.09*g-.012*(9-y))
    if f<.52: t-=.13
    return tom(CR,t)
PER=RAMP(['#8D7C8C','#A999A6','#C6B7BE','#DCCFD0','#EAE0DC','#F3EDE6']);ROX=RAMP(['#6E5E6B','#7D6D7B','#8D7C8C'])
CORTE="""    cooooooooooooooo
    c...s....s....so
    c....s...s...s.o
    s....s...s..s..o
    .ss..oooooo....o
    ...oo......o.sso
    s..o..ooo..o...o
    .sso.o.ko..o...o
    ...o.o....o..sso
    ...o..oooo.....o
cccccccco.......s..o
ccccccccc.s..s...s.o
cccccccccs...s..s..o
ccccccccccs...s..s.o
ccccccccccs...s...so
cccccccccs...s....oo
ccccccccs....s....oo
ccccoooooooooooooooo""".split("\n")
def casco3(nome,face,p,n,g,i,j):                           # concha cortada: as camaras de madreperola
    if nome=='fundo': return miolo(nome,n,p,g)
    x,y,z=p;r,a=polar(z,y)
    if abs(n[0])<.5: return casco1(nome,face,p,n,g,i,j)
    ch=CORTE[int(18-y)][int(12-z)]
    if ch=='c': return tom(CR,volume(p,n)+.045*g)          # camara onde o bicho mora
    if ch=='o': return tom(LA,.42+.10*g+.02*(y-9))
    if ch=='k': return tom(LA,.10+.1*g)
    if ch=='s': return tom(ROX,.62+.25*g)
    viz=[CORTE[b][a] for a,b in((int(12-z)-1,int(18-y)),(int(12-z),int(18-y)-1)) if 0<=a<20 and 0<=b<18]
    return tom(PER,.90+.05*g-.012*(9-y)-(.17 if any(w in 'os' for w in viz) else 0))
# ---------- bicho
OLHO={k:v for k,v in dict(b='#E6DFCD',s='#C6BDA9',p='#2F2F2F',l='#F3EDE6').items()}
def olho(L): return RAMP([OLHO[L]])[0]
def bicho(capuz,tent,pinta_cor,des,manchas):
    H,Tn=RAMP(capuz),RAMP(tent)
    def f(nome,face,p,n,g,i,j):
        x,y,z=p
        if nome=='cara':
            d=max(abs(x)/5,abs(y-4)/4);return tom(Tn,.02+.10*g) if d<.55 else tom(Tn,.16+.08*g)
        if nome=='corpo':
            iu=int(17.3-z);jv=int(8-y)
            if abs(n[0])>.5 and 0<=iu-des['u']<len(des['m'][0]) and 0<=jv-des['v']<len(des['m']):
                ch=des['m'][jv-des['v']][iu-des['u']]
                if ch!='.': return olho(ch)
            if n[1]<-.5: return tom(Tn,.25+.07*g)
            if abs(n[0])>.5 and y<3: return tom(Tn,[.38,.62,.45][jv%3]+.07*g)
            t=.62+.05*(y-6)+.07*g-(.25 if z<7.5 else 0)
            if n[1]>.5: t=.86-.04*abs(x)+.06*g-(.28 if z<12.9 else 0)
            key=(int(x+5),int(17.3-z)) if n[1]>.5 else (int(17.3-z),jv)
            if key in manchas[0 if n[1]>.5 else 1]: return tom(RAMP(pinta_cor),.6+.2*g)
            return tom(H,t)
        # tentaculos: dedos ao longo de z
        k=int(x+5) if abs(n[1])>.5 else int(8-y)
        ton=[.55,.80,.42,.70,.90,.90,.70,.42,.80,.55][k%10] if abs(n[1])>.5 else [.74,.5,.82,.46,.7,.42,.62,.4][k%8]
        if nome=='dentro': ton-=.18
        ton+=.05*(z-15)-(.22 if n[1]<-.5 else 0)
        if nome=='cima' and n[1]>.5 and z<14.4: return tom(H,.72+.06*g)
        return tom(Tn,ton+.05*g)
    return f
RED=dict(u=6,v=1,m=['.bb','bpl','bpp','.bs'])
B1=bicho(['#7A3A18','#904622','#B5592F','#C06C30','#CD7F45','#D9935C'],['#8E5A48','#B47F68','#CDA48C','#DEBFA8','#EAD5C2'],['#D1C9B6','#E6DFCD'],
 dict(u=6,v=1,m=['.bb.','bppb','bppb','.ss.']),({(2,3),(6,3),(4,4),(8,4)},{(3,1),(4,3),(3,4),(10,1),(5,0),(8,0)}))
B2=bicho(['#6D1C16','#802B26','#98342B','#A53D32','#B74A3F','#CF6458'],['#5A1712','#802B26','#A53D32','#CF6458','#DE8070'],['#B74A3F','#CF6458'],
 dict(u=7,v=2,m=['pb','bb']),(set(),set()))
B3=bicho(['#B9807C','#CD9A92','#DDB3A8','#E4C6BC','#EBD9D1','#F2E4DD'],['#A8423C','#D0564D','#E07A70','#E89A90','#EFB9AF'],['#E07A70','#EB8A8A'],
 dict(u=6,v=2,m=['lp','pp']),({(2,3),(7,3),(4,4)},{(8,4),(9,5),(3,2),(4,1)}))
if __name__=='__main__':
    import os
    A=[Image.fromarray(pinta(c,b)) for c,b in((casco1,B1),(casco2,B2),(casco3,B3))]
    for i,a in enumerate(A): a.save(f'nautilo-{i+1}.png')
    o=Image.new('RGB',(1500,1250),(96,132,148))
    for i,a in enumerate(A):
        for k,(y,p,e) in enumerate([(140,20,13),(90,4,12),(305,28,11)]):
            g=render(a,NAUTILO,y,p,e);o.paste(g,(20+i*495,20+k*410),g)
    o.save('p.png')
