# 4x4 "Rua das lanternas": noite de festa depois da chuva, lojinhas acesas, barraca de macarrão e um pai com a filha a caminho do pagode.
# Cores: tábuas, terracotas, lãs, ardósia e pedra da GM; luz do mel e do lampião dos quadros aprovados.
from base27 import *
t=Tela(128,128,88); X,Y=t.xx,t.yy; r=np.random.default_rng(17); xc=X+.5-64
def abre(c,a=.14,n=7,k=1.):
    m=(H(c) if isinstance(c,str) else c.mean(0)).copy(); m[1:]*=k; o=np.repeat(m[None],n,0); s=np.linspace(-1,1,n); o[:,0]+=a*s; o[:,2]+=.012*s; return o
MAD=abre(ramp('block/spruce_planks'),.15); CAR=abre(ramp('block/oak_planks'),.15); BRA=ramp('block/white_wool'); VM=abre(ramp('block/red_wool'),.15,k=.9); LA=abre(ramp('block/orange_wool'),.14,k=.9); AZ=abre(ramp('block/blue_wool'),.14,k=.6); AM=abre(ramp('block/yellow_wool'),.13,k=.85); PED=abre('#6C7480',.14); TEL=abre('#4A5568',.12); REB=abre(ramp('block/white_terracotta'),.13); FOL=abre(ramp('block/moss_block'),.14); IND=abre(ramp('block/cyan_terracotta'),.13)
LUZ=['#D98A3E','#F6C065','#FEE3A0']
def R(x0,y0,x1,y1): return (X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)
def mix(c,o,h):
    h=np.asarray(h)[...,None] if np.ndim(h)==2 else h
    return c*(1-h)+o*h
VY=66
# céu de noite azul com brilho da cidade
t.lab[:]=t.rampa_campo(['#26355C','#3A4C78','#6A6A94','#C08A86','#F0B27A'],np.clip(Y/70,0,1)**1.15)
for _ in range(34):
    x,y=int(r.integers(28,100)),int(r.integers(2,34)); t.pintar(R(x,y,x+1,y+1),H('#F4EFDC'),r.uniform(.35,.95))
for cx,cy,rx in [(52,27,9),(76,34,8),(60,40,10)]: t.pintar(t.suave(t.elip(cx,cy,rx,1.6),.7),H('#D79C98'),.35)
# morro e pagode no fim da rua
t.pintar(Y>58+2.5*np.sin(X/6)+np.abs(xc)*.12-4,H('#5D5F80'),.85)
for k,(w,y) in enumerate([(9,56),(8,50),(7,44.5),(6,39),(5,34)]):
    y=int(y); t.pintar(R(64-w+3,y,64+w-3,y+4),P(VM,.45)); 
    for x in range(64-w+4,64+w-3,2): t.pintar(R(x,y+1,x+1,y+3),H('#F6C065'))
    t.pintar(R(64-w,y-1,64+w,y),P(TEL,0)); t.pintar(R(64-w+1,y-2,64+w-1,y-1),P(TEL,.25)); t.pintar(R(64-w-1,y-2,64-w,y-1)|R(64+w,y-2,64+w+1,y-1),P(TEL,.05))
t.pintar(R(63,24,65,32),P(AM,.5)); t.brilho(R(57,34,71,60),'#F6C065',5,.45)
# ---- fachadas em perspectiva ----
s=np.abs(xc)/64; u=1/np.maximum(s,1e-3); v=(Y+.5-VY)/np.maximum(s,1e-3)
CH=60
lado=np.where(xc<0,0,1); L=.72; ui=u-1+lado*.30; n=np.floor(ui/L).astype(int); fu=(ui/L)%1
alt=np.array([[-104,-82,-98,-86,-100,-88,-95,-90,-90,-90],[-86,-102,-84,-98,-88,-96,-90,-92,-90,-90]])
ncl=np.clip(n,0,9); topo=alt[lado,ncl]
fac=(v>topo)&(v<CH)&(u<7.5)
paleta=[[REB,MAD,IND,REB,MAD,IND,REB,MAD,REB,MAD],[MAD,REB,MAD,IND,REB,MAD,REB,IND,MAD,REB]]
base=np.zeros_like(t.lab)
for l in (0,1):
    for k in range(10):
        m=(lado==l)&(ncl==k); base[m]=P(paleta[l][k],np.clip(.44+.03*np.sin(v*1.1)-.0*u,0,1))[m]
quente=np.clip(1-np.abs(v+20)/85,0,1)
base[...,0]=base[...,0]-.10; claro=np.isin(ncl,[0,3,6,8])&(lado==0)|np.isin(ncl,[1,4,6,9])&(lado==1)
base=np.where(claro[...,None],mix(t.rampa_campo(['#6E6480','#A08478','#C9A27C'],quente),base,.25),base)
for l in (0,1): base[...,0]+=np.where(claro&(np.floor(v*.5+fu*3)%5==0),-.02,0)
t.pintar(fac,base)
t.pintar(fac&(v<topo+7),P(TEL,.35)); t.pintar(fac&(v<topo+2.2),P(TEL,.85)); t.pintar(fac&(v>=topo+7)&(v<topo+12),P(MAD,0),.45)
# pilares e vigas
pil=(fu<.07)|(fu>.93); t.pintar(fac&pil,P(MAD,.35)); t.pintar(fac&(np.abs(v+18)<3),P(MAD,.3))
# andar de cima: janela acesa com treliça
jan=fac&(fu>.24)&(fu<.76)&(v>-62)&(v<-32); luzj=t.rampa_campo(LUZ,np.clip((v+66)/34,0,1)*.8); ac=((n*2+lado)%5!=1)
t.pintar(jan&ac,luzj); t.pintar(jan&~ac,H('#3C4560')); t.pintar(jan&((np.abs((fu-.24)/.52*4%1-.5)>.40)|(np.abs((v+62)%10-5)>4.1))&(u<3.6),P(MAD,.3),.85)
t.pintar(fac&(fu>.20)&(fu<.80)&(v>=-32)&(v<-28),P(MAD,.55))
# térreo: portas de papel acesas
por=fac&(fu>.12)&(fu<.88)&(v>-4)&(v<CH-3); t.pintar(por,t.rampa_campo(LUZ,np.clip(1.05-np.abs(v-16)/52,0,1)))
t.pintar(por&((np.abs((fu-.12)/.76*4%1-.5)>.42)|(np.abs((v+4)%15-7.5)>6.7))&(u<4),P(MAD,.32),.85); t.pintar(por&(v>38),P(MAD,.42)); 
# prateleiras com mercadorias dentro da vitrine
for l,k,cs in [(0,0,[VM,AZ,AM,LA]),(1,1,[AZ,AM,VM,FOL]),(0,1,[FOL,LA,VM,AM]),(0,2,[AZ,VM,AM,LA])]:
    q=por&(lado==l)&(ncl==k); g=((fu-.12)/.76*8); gi=np.floor(g).astype(int); 
    for i in range(8):
        for a,b in ((8,20),(25,37)):
            h=r.uniform(.25,.95)*(b-a); t.pintar(q&(gi==i)&((g%1)>.18)&(v>b-h)&(v<b),P(cs[int(r.integers(4))],.55))
    t.pintar(q&((np.abs(v-21)<1.2)|(np.abs(v-37.5)<1.2)),P(MAD,.5))
# panos na entrada (noren)
PAN=[[VM,IND,AZ,VM,LA,AZ,VM,IND,VM,AZ],[AZ,VM,LA,IND,VM,AZ,IND,VM,AZ,VM]]
nor=fac&(fu>.12)&(fu<.88)&(v>-15)&(v<3+2.5*np.sin(fu*40)); 
for l in (0,1):
    for k in range(10):
        q=nor&(lado==l)&(ncl==k); t.pintar(q,P(PAN[l][k],.66-.12*(np.abs((fu-.12)/.76*4%1-.5)>.42)*3)); 
t.pintar(nor&(np.hypot(((fu-.12)/.76*4%1-.5)*22,v+6)<4.2)&(u<3.2),P(BRA,.9),.85)
# beiral de telha entre os andares e no alto (sai para a rua)
def beiral(vv,av,cor):
    global t
    # borda do beiral fica num plano mais perto do centro: x' menor
    s2=np.abs(xc)/(64-av); u2=1/np.maximum(s2,1e-3); w2=(Y+.5-VY)/np.maximum(s2,1e-3)
    ini=np.array([vv[l_] for l_ in (0,1)],dtype=object)
    for l in (0,1):
        for k in range(9):
            a=vv[l][k]
            if a is None: continue
            u0=1+(k*L-l*.30); u1=u0+L; u0=max(u0,.55)
            def pt(x,uu,vy): return (64+(-1 if l==0 else 1)*x/uu, VY+vy/uu)
            quad=[pt(64,u0,a-13),pt(64,u1,a-13),pt(64-av,u1,a),pt(64-av,u0,a)]
            m=t.poly(quad); d=((Y+.5-VY)*u-a)
            fil=np.floor((X if False else u*46)).astype(int)
            t.pintar(m,P(cor,.55+.22*((np.floor(u*22)%2)==0)-.10*(k%2)-.02*k)); 
            t.pintar(t.linha([pt(64-av,u0,a),pt(64-av,u1,a)],2 if k<2 else 1),P(cor,.05)); t.pintar(t.linha([pt(64-av,u0,a-1.8),pt(64-av,u1,a-1.8)],1),H('#E0A060'),.55)
beiral([[ -16]*9,[-16]*9],9,TEL)
# profundidade: ar quente ao fundo
z=np.clip((u-1.4)/6,0,1); t.pintar(np.where(fac,z*.55,0),H('#E8A877'))
m=t.poly([(57,60),(70,60),(73,71),(54,71)]); t.pintar(m,P(PED,.75-.30*(Y%2==1))); t.pintar(m,H('#F0B27A'),.35); t.pintar(R(56,59,72,61),P(VM,.5))
# ---- chão molhado ----
g=(Y+.5-VY)/CH; ch=(g>np.abs(xc)/64)&(Y>VY); uz=1/np.maximum(g,.02); wx=xc/np.maximum(g,.02)
fil=np.floor(uz*9.5+0).astype(int); px_=wx/11+(fil%2)*.5; tab=r.uniform(-.13,.13,(400,40)); vv_=tab[np.clip(fil,0,399),np.clip(np.floor(px_).astype(int)+20,0,39)]
pedra=P(PED,.42+vv_-.20*(((px_%1)<.09)|((uz*9.5)%1<.12))*(g>.2)+.12*g*0)
t.pintar(ch,pedra-np.array([.07,-.004,.0]))
cena=t.lab.copy()
CORDAS=[(3.5,-92,[LA,VM,None,None,AM,LA]),(2.2,-88,[VM,AM,None,None,VM,LA]),(1.42,-82,[LA,VM,AM,VM,LA])]
def lanterna(x,y,a,cor,al=1.):
    """lanterna redonda de papel, com gomos"""
    t.brilho(t.elip(x,y,a*1.2,a*1.2),'#FEC249',a*1.1,.55*al)
    t.pintar(R(int(round(x-a*.35)),int(y-a-.6),int(round(x+a*.35)),int(y+a+1.2)),P(MAD,.1),al)
    m=t.elip(x,y,a,a*.98); f=np.hypot((X+.5-x)/a,(Y+.5-y-a*.15)/a); t.pintar(m,mix(P(cor,np.clip(1.05-.55*f,0,1)),H('#FEE9B0'),np.clip(.85-1.0*f,0,1)),al)
    if a>2.6: t.pintar(m&(((Y-int(y))%3)==1),P(cor,.30),.38*al)
    if a>3: t.pintar(R(int(x),int(y+a+1),int(x)+1,int(y+a*1.7)+1),P(VM,.6),al)
def cordao(uu,vv,cs,al=1.):
    pts=[]; W=50
    for q in np.linspace(-1,1,25): pts.append((64+W*q/uu,VY+(vv+11*(1-q*q))/uu))
    t.pintar(t.linha(pts,1),H('#2B2A33'),.75)
    for i,c in enumerate(cs):
        if c is None: continue
        q=-1+2*(i+.5)/len(cs); a=max(1.4,8.6/uu); lanterna(64+W*q/uu,VY+(vv+11*(1-q*q))/uu+a*1.15,a,c,al)
for a in CORDAS: cordao(*a)
# lanterninhas na porta das lojas
for l,uu in [(0,1.30),(0,2.0),(0,2.75),(1,1.74),(1,2.45),(1,3.1)]:
    sg=-1 if l==0 else 1; a=max(1.3,6.2/uu); lanterna(64+sg*50/uu,VY+(-1)/uu,a,[VM,LA][int(uu*10)%2])
# reflexos: espelha a cena no chão, em faixas tremidas
ref=t.lab.copy()
for y in range(VY+1,128):
    d=y-VY; ys_=int(np.clip(VY-d*.92+r.integers(-1,2),0,127)); ys2=int(np.clip(ys_-2,0,127)); sh=int(r.integers(-1,2)); ln=np.roll((ref[ys_]+ref[ys2])/2,sh,0)
    f=(.30+.12*math.sin(y*1.7))*(.55+.45*np.clip((ln[:,0]-.35)/.35,0,1)); m=ch[y]
    t.lab[y][m]=(t.lab[y]*(1-f[:,None])+ln*f[:,None])[m]
# luz das portas derramada no chão
for l,uu in [(0,1.36),(0,2.08),(0,2.8),(1,1.78),(1,2.5)]:
    sg=-1 if l==0 else 1; t.pintar(t.suave(t.elip(64+sg*46/uu,VY+(CH+1)/uu,15/uu,5.5/uu),1.6)*ch,H('#F6C065'),.55)
t.brilho(t.elip(64,69,9,3),'#FEC98A',4,.6)
# poças
for x,y,a,b in [(44,112,11,2.6),(76,98,7,1.7),(58,84,4,1.)]:
    m=t.elip(x,y,a,b); c=t.rampa_campo(['#F0B27A','#8E7F9E','#4A5C88'],np.clip((Y-y+b)/(2*b),0,1)); t.pintar(t.suave(m,.4)*.62,c); t.pintar(R(int(x-a*.5),int(y-b*.3),int(x+a*.1),int(y-b*.3)+1),H('#FEE3A0'),.8)
# ---- barraca de macarrão à direita ----
bx,by=87,120
t.pintar(t.suave(t.elip(bx+18,by+1,23,3),1.),H('#1E2230'),.55)
t.brilho(R(bx+2,86,127,100),'#FEC249',6,.6)
t.pintar(R(bx+2,82,127,102),t.rampa_campo(['#B96F35','#E8A650','#FEE3A0'],(Y-82)/18))
for x,h,c in [(bx+5,6,AZ),(bx+9,4,VM),(bx+30,5,FOL),(bx+34,7,LA)]: t.pintar(R(x,91-h,x+3,91),P(c,.55)); t.pintar(R(x,91-h,x+1,91),P(c,.95)); t.pintar(R(x,90-h,x+3,91-h),P(CAR,.8))
t.pintar(R(bx+3,91,127,92),P(MAD,.4))
# cozinheiro de faixa na cabeça
t.pintar(t.elip(bx+21,90,4.2,4.6),H('#D9A27A')); t.pintar(R(bx+17,85,bx+26,88),P(BRA,.95)); t.pintar(R(bx+25,85,bx+28,87),P(BRA,.7)); t.pintar(t.elip(bx+21,84.6,4,1.9),H('#3B2A28')); t.pintar(R(bx+19,90,bx+20,91)|R(bx+23,90,bx+24,91),H('#3B2A28')); t.pintar(R(bx+20,92,bx+23,93),H('#A8604C')); t.pintar(t.poly([(bx+13,103),(bx+15,96),(bx+19,94),(bx+24,94),(bx+28,96),(bx+30,103)]),P(AZ,.7)); t.pintar(t.poly([(bx+19,94),(bx+24,94),(bx+21,99)]),P(BRA,.85))
# balcão, panela e tigelas
t.pintar(R(bx,102,127,105),P(CAR,np.where(Y==102,1.,.6))); t.pintar(R(bx+2,105,127,119),P(MAD,.55-.10*((X-bx)%6==0)*3-.012*(Y-105))); t.pintar(R(bx+5,107,bx+26,117),P(VM,.62)); t.pintar(R(bx+5,107,bx+26,108)|R(bx+5,116,bx+26,117),P(AM,.7)); 
for x in (bx+10,bx+20): t.pintar(t.elip(x+.5,112,3,3),P(BRA,.92)); t.pintar(t.elip(x+.5,112,1.6,1.6),P(VM,.62))
t.pintar(R(bx+29,95,bx+39,102),P(PED,.75-.05*(X-bx-29))); t.pintar(R(bx+28,94,bx+40,96),P(PED,.95))
for x in (bx+3,bx+10): t.pintar(R(x,99,x+6,101)|R(x+1,101,x+5,102),P(VM,.55)); t.pintar(R(x,98,x+6,99),P(AM,.95)); t.pintar(t.linha([(x+4,98),(x+7,94)],1),P(MAD,.3))
for i in range(15):
    f=i/15; t.pintar(t.suave(t.elip(bx+33+2.2*math.sin(i*.7)-i*.25,93-i*2.1,1.8+f*3,1.6+f*1.6),.7),H('#FFF1DC'),.62*(1-f))
for i in range(6): t.pintar(t.suave(t.elip(bx+6+1.1*math.sin(i),96-i*1.6,1+i*.15,1),.5),H('#FFF1DC'),.5*(1-i/6))
# postes, toldo listrado e franja
for x in (bx+1,125): t.pintar(R(x,76,x+2,120),P(MAD,np.where(X==x,.75,.35)))
tol=t.poly([(bx+4,69),(128,69),(128,80),(bx-4,80)]); k_=np.floor((X-(bx-4)-(80-Y)*.7*(1-(X-bx)/42))/6).astype(int)%2; t.pintar(tol,np.where(k_[...,None]==0,P(VM,.80-.03*(Y-69)),P(BRA,.95-.03*(Y-69)))); t.pintar(tol&(Y==69),H('#FEE3A0'),.5)
fr=(Y>=80)&(Y<83+((X-bx+4)%6>0)*((X-bx+4)%6<5))&(X>=bx-4); t.pintar(fr,np.where((((X-bx+4)//6).astype(int)%2)[...,None]==0,P(VM,.45),P(BRA,.55)))
lanterna(bx-1,90,4.2,LA)
# banquinhos
for x in (bx-8,): t.pintar(R(x,113,x+7,115),P(CAR,np.where(Y==113,.95,.5))); t.pintar(R(x+1,115,x+2,122)|R(x+5,115,x+6,122),P(MAD,.35)); t.pintar(R(x+1,122,x+6,123),H('#1E2230'),.5)
# ---- pai e filha de mãos dadas, de costas ----
def pessoa(x,yb,h,rp,faixa,cab):
    w=h*.17; yt=yb-h
    t.pintar(t.suave(t.elip(x,yb,w*1.7,h*.05+.6),.7),H('#1E2230'),.6)
    corpo=t.poly([(x-w*.80,yt+h*.27),(x+w*.80,yt+h*.27),(x+w*1.05,yb-h*.09),(x-w*1.05,yb-h*.09)]); t.pintar(corpo,P(rp,.66-.05*np.abs(X+.5-x)*6/w-.10*(np.abs(X+.5-x)<.6))); t.pintar(corpo&(X>x+w*.45),P(rp,.98),.55)
    t.pintar(corpo&(np.abs(Y-(yt+h*.52))<h*.045),P(faixa,.8)); 
    t.pintar(R(int(x-w*.6),int(yb-h*.09),int(x-w*.1),int(yb)+1)|R(int(x+w*.15),int(yb-h*.09),int(x+w*.65),int(yb)+1),H('#D9A27A')); t.pintar(R(int(x-w*.7),int(yb),int(x),int(yb)+1)|R(int(x+w*.1),int(yb),int(x+w*.8),int(yb)+1),P(MAD,.3))
    t.pintar(R(int(x-1),int(yt+h*.2),int(x+2),int(yt+h*.29)),H('#C98F68')); t.pintar(t.elip(x,yt+h*.12,h*.105,h*.12),H(cab)); t.pintar(t.elip(x+h*.05,yt+h*.09,h*.045,h*.06),H('#5A4348'),.8)
    return w,yt
w,yt=pessoa(50,117,37,AZ,AM,'#33262A'); 
w2,yt2=pessoa(64,119,23,LA,VM,'#4A2E26')
t.pintar(R(61,yt2-1,63,yt2+2)|R(66,yt2-1,68,yt2+2),H('#4A2E26')); t.pintar(R(61,yt2+1,63,yt2+2)|R(66,yt2+1,68,yt2+2),P(VM,.8))
# braços
t.pintar(t.linha([(55,92),(58,99),(59,104)],3),P(AZ,.62)); t.pintar(t.linha([(61,105),(59,106)],2),P(LA,.6)); t.pintar(R(58,105,60,107),H('#D9A27A')); t.pintar(t.linha([(45,92),(43,99),(43,105)],3),P(AZ,.38)); t.pintar(R(42,106,45,108),H('#C98F68'))
# cata-vento na mão da menina
t.pintar(t.linha([(67,105),(71,102)],2),P(LA,.85)); t.pintar(t.linha([(71,104),(73,91)],1),P(CAR,.95))
for (a,b),c in zip([(-3,-1),(1,-3),(1,1),(-1,1)],[VM,AM,VM,AM]): t.pintar(R(73+a,90+b,73+a+(3 if a in(-3,1) else 2),90+b+2),P(c,.9))
t.pintar(R(73,90,74,91),P(BRA,1))
# vasinhos à esquerda, na porta da loja
for x,y,k in [(4,121,7),(13,117,5)]:
    t.pintar(R(x,y-k,x+k,y),P(LA,.5-.05*(X-x))); t.pintar(R(x-1,y-k,x+k+1,y-k+1),P(LA,.8))
    for _ in range(36): t.pintar(t.elip(x+k/2+r.normal(0,k*.42),y-k-2-abs(r.normal(0,k*.6)),1.3,1.1),P(FOL,r.uniform(.15,.95)))
fim(t,'lanternas.png',.008)
