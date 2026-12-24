"""Armaduras do nautilo: cada concha vira o chapeu do figurino da GM. 10 cobre = escafandro, 11 ouro = coroa do rei.
Mesma area da de ferro aprovada (ferro2.boca): a peca acaba reta na boca da concha."""
from ferro2 import *
T='/home/user/good-mornig-craft-new-day/';A_='assets/minecraft/textures/'
def paleta(*fs):
    c=[np.array(Image.open(T+f).convert('RGBA')) for f in fs];c=np.concatenate([q[q[...,3]>200][:,:3] for q in c]);return oklab(np.unique(c,axis=0).astype(float))
def rampa(l,f,n):
    l=l[np.array([f(q) for q in l])];l=l[np.argsort(l[:,0])];return l[np.linspace(0,len(l)-1,n).round().astype(int)]
mat=lambda q:np.degrees(np.arctan2(q[2],q[1]))%360
_c=paleta(A_+'block/copper_block.png');COB=rampa(_c,lambda q:q[0]>0,8)
_i=paleta(A_+'item/copper_ingot.png');COBE=rampa(_i,lambda q:q[0]<.42,3)
VID=rampa(paleta(A_+'models/armor/diamond_layer_1.png'),lambda q:CRO(q)>.03 and 180<mat(q)<260,6)
_g=paleta(A_+'models/armor/gold_layer_1.png',A_+'item/golden_helmet.png');VEL=rampa(_g,lambda q:CRO(q)>.12 and mat(q)<40,5);OUR=rampa(_g,lambda q:55<mat(q)<95 and CRO(q)>.07 and q[0]>.6,5);CRE=rampa(_g,lambda q:CRO(q)<.05 and q[0]>.7,5);PRE=rampa(_g,lambda q:CRO(q)<.02 and q[0]<.45,2)
def escafandro(p,n,g,lat,topo,fr,tr):
    x,y,z=p;a=z if lat else x;xi,yi,zi=(int(np.floor(q)) for q in p);ai=int(np.floor(a));L_=7 if not lat else 8
    t=.44+.026*(y-9)+.06*g+(.08 if topo else 0)
    if not topo: t-=.010*max(0,abs(a)-3)**2*.6              # redondo, escurece nas quinas
    L=tom(COB,t)
    if topo:                                                  # valvula no alto
        q=np.hypot(x,z);t=.66+.06*g-.02*max(0,q-4)
        if 2.6<q<3.7: t=.98
        elif 3.7<=q<4.6: t=.34
        elif q<1: t=.95
        elif q<2.6: t=.55+(.18 if xi==zi or xi==-1-zi else 0)
        return tom(COB,t+.03*g)
    if y<8:                                                   # gola: chapa de parafusos
        if yi==7: return tom(COB,.94+.05*g)
        if yi==6: return COB[-1] if ai%3==0 else tom(COB,.50+.05*g)
        if yi==5: return tom(COB,.10+.06*g)
        return tom(COB,.34+.03*(y-3)+.06*g-(.10 if yi==0 else 0))
    if tr:                                                    # saida da mangueira de ar
        q=np.hypot(x,y-13)
        return tom(COBE,.4+.3*g) if q<1.2 else tom(COB,.95+.04*g) if q<2.3 else tom(COB,.22+.05*g) if q<3.1 else L
    r=4.6 if fr else 4.0;q=np.hypot(a,y-13)                   # janelas redondas
    if q<r-1:
        w=.40+.05*(y-13)+.05*g+(.42 if (ai+yi)%7 in(5,) or (ai+yi)%7==4 and ai<0 else 0)
        if lat and (ai in(-1,0) or yi in(12,)): return tom(COB,.80+.06*g) if yi!=12 or ai in(-1,0) else tom(COB,.60+.06*g)
        return tom(VID,w)
    if q<r: return tom(COB,.96+.05*g-.08*(13-y)/4) if (ai+yi)%3 else tom(COB,.62+.05*g)
    if q<r+.8 and y<13: return tom(COB,.10+.06*g)
    if yi==17 and ai%4==1: return COB[-1]
    return L
PONTA=[3,1,0,1,3,1,0,0,1,3,1,0,1,3];PONTAL=[3,1,0,1,3,1,0,0,0,0,1,3,1,0,1,3]
def coroa(p,n,g,lat,topo,fr,tr):
    x,y,z=p;a=z if lat else x;xi,yi,zi=(int(np.floor(q)) for q in p);ai=int(np.floor(a))
    if topo:
        q=np.hypot(x,z)
        if q<1.5: return tom(CRE,.85+.1*g)
        if q<2.6: return tom(OUR,.75+.12*g)
        if xi in(-1,0) or zi in(-1,0): return tom(OUR,.62+.14*g+.02*(q-4))
        if abs(x)>6 or abs(z)>7: return tom(VEL,.40+.09*g)
        return tom(VEL,.74+.09*g-.035*max(0,4-min(abs(x),abs(z)))*1.2)
    if y<8:                                                   # manto com arminho na barra
        if yi<=2: return tom(PRE,.6+.3*g) if (yi==1 and ai%4==1) else tom(CRE,.60+.12*g+.09*yi)
        if yi==3: return tom(OUR,.35+.12*g)
        return tom(VEL,.40+.06*(y-5)+.10*g-(.20 if ai%4==2 else 0)+(.14 if ai%4==0 else 0))
    h=12+(PONTAL[ai+8] if lat else PONTA[ai+7])               # altura do ouro nessa coluna
    if yi<h:
        if yi==8: return tom(OUR,.95+.06*g)
        if yi==11: return tom(OUR,.90+.06*g) if yi<h-1 or h==12 else tom(OUR,.8+.08*g)
        if yi in(9,10):
            m=ai%4
            if m in(1,2) and fr or m in(2,3) and lat or m in(1,2) and tr:
                k=(ai//4)%2;return tom(VID if k else VEL,(.55 if yi==10 else .25)+.35*(yi==10)*(m%2)+.08*g)
            return tom(OUR,.42+.10*g)
        return tom(OUR,.70+.10*g-.10*(yi-12)+(.35 if yi==h-1 else 0))
    if ai in(-1,0) : return tom(OUR,.55+.12*g)                # arco que sobe ate o alto
    return tom(VEL,.50+.045*(y-13)+.09*g-(.18 if yi==h else 0))
BASE_={10:COB,11:VEL};PECA={10:escafandro,11:coroa};FUNDO={10:COBE,11:VEL}
def veste(op):
    r=np.random.default_rng(op);AL_=boca(AL);out=np.zeros((128,128,4),np.uint8)
    for c in NAUTILO[:3]:
        for (u,v),(w,h),o,di,dj,n in faces(c):
            for j in range(h):
                for i in range(w):
                    if not AL_[v+j,u+i]: continue
                    p=o+di*(i+.5)+dj*(j+.5);g=r.normal(0,1);base_=BASE_[op]
                    if c['n']=='fundo': L=tom(FUNDO[op],.10+.03*p[1]+.08*g)
                    elif n[1]<-.5: L=tom(base_,.16+.08*g)
                    else: L=PECA[op](p,n,g,abs(n[0])>.5,n[1]>.5,n[2]>.5,n[2]<-.5)
                    out[v+j,u+i]=[*np.clip(np.rint(rgb(np.array(L).reshape(1,3))[0]),0,255),255]
    return out
if __name__=='__main__':
    for k in PECA: Image.fromarray(veste(k)).save(f'arm-{k}.png')
    vivo=Image.open('vivo.png');F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1560,1080;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    def cola(m,cx,cy): o.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m)
    for i,(n,f,t,s) in enumerate([('','ferro-10','ferro, salva','o elmo já sem a aba'),('10  ','arm-10','cobre, escafandro','janelas redondas, parafusos e válvula'),('11  ','arm-11','ouro, coroa do rei','veludo, joias e manto de arminho')]):
        im=Image.open(f+'.png');cx=260+i*520
        d.text((cx,38),n+t,font=F(27),fill='white',anchor='mm');d.text((cx,72),s,font=F(17,0),fill='#E4EEF0',anchor='mm')
        cola(junto(vivo,im,140,20,17),cx,320);cola(junto(vivo,im,270,4,9),cx-125,690);cola(junto(vivo,im,320,30,8),cx+130,690);cola(junto(vivo,im,180,8,9),cx-125,930);cola(junto(vivo,im,220,25,8),cx+130,930)
    o.save('armaduras-rodada2.png')
