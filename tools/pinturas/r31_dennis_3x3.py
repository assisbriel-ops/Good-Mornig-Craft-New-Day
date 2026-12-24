# 3x3 "Dennis" (1.21.7): o lobo da GM, que é o cachorro caramelo de toquinha xadrez, na neve. Pelo e touca saem do entity/wolf/wolf_tame.
from base27 import *
t=Tela(96,96,41); X,Y=t.xx+.5,t.yy+.5; r=np.random.default_rng(3)
def faixa(hexs): return np.array([H(h) for h in hexs])
W=np.array(Image.open(TEXD+'entity/wolf/wolf_tame.png').convert('RGBA'))
def rw(x0,y0,x1,y1,k=7):
    a=W[y0:y1,x0:x1].reshape(-1,4); L=oklab(a[a[:,3]>127][:,:3].astype(float)); L=L[np.argsort(L[:,0])]; return np.array([L[int(i*(len(L)-1)/(k-1))] for i in range(k)])
PELO=np.vstack([rw(18,20,42,29)[[0,2,4,6]]]); CRE=rw(4,10,7,14)[[0,3,6]]; CLA=np.vstack([rw(5,7,9,10)[[0,3,6]],H('#F0E0D2')[None]]); TOU=rw(4,0,10,4); ESC=rw(0,20,8,28)[0]
FOL=ramp('block/spruce_leaves') if os.path.exists(TEXD+'block/spruce_leaves.png') else None
VD=ramp('block/green_wool')*np.array([.75,.5,.5]); NV=ramp('block/snow'); AZ=ramp('block/light_blue_wool'); MAD=ramp('block/spruce_planks')
# fundo: pinheiros na neve, fim de tarde
t.lab[:]=t.rampa_campo(['#7FA6C9','#A9CFE6','#F4D9C8','#FEEDD7'],Y/62)
HZ=H('#D9DFE6')
def pinheiro(cx,topo,base,larg,h):
    n=int((base-topo)/6)
    for i in range(n):
        y0=topo+i*(base-topo)/n-2; y1=topo+(i+1)*(base-topo)/n+2; w=larg*(i+1)/n/2
        q=(Y-y0)/(y1-y0); d=np.abs(X-cx)/(w*np.clip(q,.01,1)); m=(q>0)&(q<=1)&(d<=1+.12*np.sin(X*2.3+i))
        c=P(VD,.55-.3*(X-cx)/w*.5-.25*q); t.pintar(m,c*(1-h)+HZ*h)
        nev=m&(q<.42+.13*np.sin(X*1.7+i*2)); t.pintar(nev,P(NV,.9-.4*np.clip((X-cx)/w,0,1))*(1-h*.4)+HZ*h*.4)
for x in range(-2,100,11): pinheiro(x+r.uniform(-2,2),18+r.uniform(-5,5),64,17,.62)
for cx,tp,w in [(8,-6,34),(90,-10,36),(28,14,22),(71,10,24)]: pinheiro(cx,tp,74,w,.22 if w>30 else .42)
m=Y>70+2*np.sin(X/12); t.pintar(m,P(NV,.85-.35*(Y-70)/26)); t.pintar(np.where(m,.25*np.clip((Y-72)/24,0,1),0),P(AZ,.6))
t.lab[:]=t.lab  # fundo pronto
def tufos(mask,sombra,rp,dirf,n,comp=3.2,var=.13):
    """pelo: traços curtos seguindo a direção do corpo"""
    t.pintar(mask,P(rp,sombra)); ys,xs=np.nonzero(mask)
    for k in r.integers(0,len(xs),n):
        x,y=xs[k]+.5,ys[k]+.5; a=dirf(x,y)+r.uniform(-.25,.25); s=np.clip(sombra[ys[k],xs[k]]+r.uniform(-var,var),0,1)
        t.pintar(t.linha([(x,y),(x+math.cos(a)*comp,y+math.sin(a)*comp)]),P(rp,s))
def franja(pts,amp=1.6):
    """contorno com pontinhas de pelo"""
    out=[]
    for i,(p,q) in enumerate(zip(pts,pts[1:]+pts[:1])):
        n=max(2,int(math.dist(p,q)/2.2))
        for j in range(n):
            f=j/n; o=(amp if j%2 else -amp*.2)*r.uniform(.5,1.1); dx,dy=q[0]-p[0],q[1]-p[1]; l=math.hypot(dx,dy) or 1
            out.append((p[0]+dx*f+dy/l*o,p[1]+dy*f-dx/l*o))
    return t.poly(out)
# corpo sentado
corpo=franja([(33,58),(63,58),(74,70),(81,84),(83,98),(13,98),(15,84),(22,70)],1.8)
t.pintar(t.suave(np.roll(corpo,2,1),1.5),H('#5C6E86'),.25)
tufos(corpo,np.clip(.78-(X-20)/60*.5-(Y-60)/38*.12,0,1),PELO,lambda x,y:math.pi/2+(48-x)*-.012,900,4)
peito=franja([(37,62),(59,62),(63,76),(59,90),(55,98),(41,98),(37,90),(33,76)],2.2)
tufos(peito,np.clip(.95-(X-34)/28*.45-np.clip(72-Y,0,10)*.035,0,1),CLA,lambda x,y:math.pi/2+(48-x)*-.03,330,4.5,.16)
t.pintar(t.suave(t.elip(48,66,19,5),1.5)*corpo,PELO[0],.45)   # sombra da cabeça
# orelhas meio caídas
for s in (-1,1):
    f=lambda p:[(48+s*a,b) for a,b in p]
    o=f([(16,27),(20,18),(28,17),(35,24),(38,37),(37,50),(32,54),(27,47),(23,40)]); 
    if s>0:o=o[::-1]
    m=franja(o,.9); sh=np.clip((.62 if s<0 else .32)-(Y-22)/20*.25,0,1); tufos(m,sh,PELO,lambda x,y:math.pi/2-s*.7+(math.pi if False else 0),150,3)
    d=t.poly(f([(19,27),(21,21),(26,20),(29,25),(26,33)])); t.pintar(d,P(CRE,.5 if s<0 else .25)-np.array([.05,0,0]))
    a=t.poly(f([(27,17),(35,24),(38,37),(37,50),(32,54),(28,45),(29,30)])); t.pintar(a,P(PELO,.55 if s<0 else .25)); t.pintar(t.linha(f([(27,18),(30,30),(28,45)])),P(PELO,.05),.55)
# cabeça
cab=franja([(30,26),(66,26),(70,38),(72,50),(66,59),(57,66),(48,68),(39,66),(30,59),(24,50),(26,38)][::1],1.5)
rad=lambda x,y:math.atan2(y-50,x-48)
tufos(cab,np.clip(.88-(X-26)/46*.55-np.clip(Y-52,0,20)*.012,0,1),PELO,rad,800,3.2)
# marcas claras: sobrancelhas, bochechas e focinho
for s in (-1,1): 
    m=t.elip(48+s*10.5,37,4.2,2.4); tufos(m,np.clip(.75-(X-30)/36*.35,0,1),CLA,rad,26,2.5)
    m=franja([(48+s*a,b) for a,b in ([(4,52),(13,50),(20,53),(16,61),(6,66)][::s])],1.2); tufos(m,np.clip(.85-(X-28)/40*.5,0,1),CLA,rad,120,3)
fo=t.elip(48,55.5,11.5,9.5)|t.poly([(44,36),(52,36),(56,50),(40,50)]); tufos(fo,np.clip(.98-(X-37)/22*.35-np.clip(Y-56,0,9)*.045,0,1),CLA,lambda x,y:math.atan2(y-46,x-48),240,2.6,.09)
# nariz e boca
NZ=np.array([ESC,ESC+np.array([.12,0,0]),ESC+np.array([.26,0,0])])
n=t.poly([(42,47),(54,47),(55,50),(51,54),(48,55),(45,54),(41,50)]); t.pintar(n,P(NZ,np.clip(.55-(Y-47)*.09,0,1))); t.pintar(t.linha([(44,48),(48,48)]),NZ[2]+np.array([.18,0,0]))
t.pintar(t.linha([(44,51),(45,52)])|t.linha([(51,52),(52,51)]),NZ[0]-np.array([.05,0,0]))
t.pintar(t.linha([(48,55),(48,58)])|t.linha([(48,58),(44,61),(40,60),(38,58)])|t.linha([(48,58),(52,61),(56,60),(58,58)]),ESC,.85)
t.pintar(t.linha([(45,62),(51,62)]),P(CLA,0)-np.array([.12,0,0]),.6)
for x,y in [(41,55),(43,57),(40,57),(53,57),(55,55),(56,57)]: t.pintar((np.floor(X)==x)&(np.floor(Y)==y),P(PELO,.1),.7)
# olhos
for s in (-1,1):
    cx=48+s*11; t.pintar(t.elip(cx,43.5,4.2,3.6),P(PELO,0),.7); t.pintar(t.elip(cx,43.7,3.2,3.1),H('#2A1A12')); t.pintar(t.elip(cx,45,2,1.3),H('#6B4226'),.8)
    t.pintar((np.floor(X)>=cx-2)&(np.floor(X)<cx)&(np.floor(Y)==42),H('#FFF6EA')); t.pintar((np.floor(X)==cx-2)&(np.floor(Y)==43),H('#FFF6EA'),.8)
# touca xadrez
co=(Y<28+1.6*((X-48)/20)**2)&(((X-48)/21.5)**2+((Y-28)/21)**2<=1)
def xadrez(m,base):
    fx=np.floor((X-48+(X-48)*np.clip(28-Y,0,30)*.012+80)/3).astype(int)%4; fy=np.floor(Y/3).astype(int)%4
    v=base-(X-48)/22*.24-np.where(fx==1,.3,0)-np.where(fy==1,.3,0)+np.where((fx==3)&(fy==3),.2,0); t.pintar(m,P(TOU,np.clip(v,0,1)))
xadrez(co,.62); t.pintar(co&(((X-46)/20)**2+((Y-29.5)/20)**2>1),TOU[0],.35)
ab=(np.abs(X-48)<=22.5)&(Y>=25+1.8*((X-48)/22)**2)&(Y<32.5+1.8*((X-48)/22)**2); xadrez(ab,.86); t.pintar(ab&(Y<26+1.8*((X-48)/22)**2),TOU[6]+np.array([.05,0,0]),.6)
t.pintar(cab&(Y>=32.5+1.8*((X-48)/22)**2)&(Y<34.5+1.8*((X-48)/22)**2),PELO[0],.5)
# neve pousada e caindo
for x,y in [(37,14),(38,14),(43,10),(44,10),(55,12),(33,24),(34,24),(57,24),(29,72),(30,72),(69,76),(24,82)]: t.pintar((np.floor(X)==x)&(np.floor(Y)==y),P(NV,1))
for _ in range(46):
    x,y=r.integers(3,92),r.integers(3,92); q=r.uniform(.55,.95)
    if (cab|co|ab)[y,x]: continue
    t.pintar((np.floor(X)>=x)&(np.floor(X)<x+r.integers(1,3))&(np.floor(Y)==y),P(NV,1),q)
fim(t,'lobo.png',.008)
