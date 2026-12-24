"""Armadura de ferro do nautilo (equipment/nautilus_body/iron, 128x128): o cavaleiro cruzado da GM vestindo a concha.
7 tabardo (igual a do nosso cavalo), 8 elmo de cruzado, 9 placas em caracol com escudo. Caixas do casco e da saia, infladas 0.01 (NautilusArmorModel, 26.4.1)."""
from molde import *
from sela1 import tom,lab
AL=np.array(Image.open('vanferro.png').convert('RGBA'))[...,3]>0
H_=np.array(Image.open('/home/user/good-mornig-craft-new-day/assets/minecraft/textures/entity/horse/armor/horse_armor_iron.png').convert('RGBA'));H_=np.unique(H_[H_[...,3]>200][:,:3],axis=0)
def pega(f,n):                                              # rampa com cores que existem na armadura do nosso cavalo
    l=oklab(H_.astype(float));k=np.array([f(q) for q in l]);l=l[k];l=l[np.argsort(l[:,0])];return l[np.linspace(0,len(l)-1,n).round().astype(int)]
CRO=lambda q:np.hypot(q[1],q[2])
FERRO=pega(lambda q:CRO(q)<.006,7);PANO=pega(lambda q:.006<CRO(q)<.05 and q[0]>.74,5);VERM=pega(lambda q:CRO(q)>.06,5)
ESC=np.array([lab(h) for h in('#1E1E1E','#282828','#333333')]) # fresta do elmo de ferro GM
C0=(-.5,9.2)
CRUZ=['..#..','.###.','#####','.###.','..#..','.###.'];CRUZ=['.###.','#.#.#','#####','#.#.#','.###.']
CRUZ=['..##..','..##..','######','######','..##..','..##..','..##..']
def cruz(a,y,y1):                                           # cruz latina de 6 x 7, centro em a=0
    i,j=int(np.floor(a))+3,y1-int(np.floor(y));return 0<=j<len(CRUZ) and 0<=i<6 and CRUZ[j][i]=='#'
def base(p,n,g):                                            # aco: luz de cima, mais escuro embaixo
    return .50+.022*(p[1]-9)+.055*g+(.10 if n[1]>.5 else 0)
def rebite(L,on): return FERRO[-1] if on else L
def fecho(p,n,g,passo=4):                                   # laminas deitadas, uma sobre a outra
    x,y,z=p;q=(18-y if abs(n[1])<.5 else 8-z);k=int(q)%passo;t=base(p,n,g)+(.16 if k==0 else 0)-(.26 if k==passo-1 else 0);return t
def armadura(op):
    r=np.random.default_rng(op);out=np.zeros((128,128,4),np.uint8)
    for c in NAUTILO[:3]:
        for (u,v),(w,h),o,di,dj,n in faces(c):
            for j in range(h):
                for i in range(w):
                    if not AL[v+j,u+i]: continue
                    p=o+di*(i+.5)+dj*(j+.5);x,y,z=p;g=r.normal(0,1);lat=abs(n[0])>.5;topo=n[1]>.5;fr=n[2]>.5;tr=n[2]<-.5
                    zi=int(np.floor(z));xi=int(np.floor(x));yi=int(np.floor(y))
                    if c['n']=='fundo': L=tom(FERRO,.02+.05*g+.02*y);out[v+j,u+i]=[*np.clip(np.rint(rgb(L.reshape(1,3))[0]),0,255),255];continue
                    if n[1]<-.5: L=tom(FERRO,.28+.06*g)
                    elif op==7:
                        d=abs(x) if topo else 25-y           # caminho do pano: topo e lados
                        L=tom(FERRO,fecho(p,n,g))
                        if (topo or lat) and -5<=zi<=4 and (topo or y>3):
                            t=.72+.07*g-.012*max(0,d-7)-(.10 if zi in(-3,1,3) and lat and y<9 else 0)
                            L=tom(PANO,t)
                            if zi in(-5,4): L=tom(PANO,t-.32)
                            if lat and yi==3: L=tom(VERM,.12+.1*g)
                            if lat and cruz(z,y,13): L=tom(VERM,.62+.09*g+.02*(y-9))
                        if fr and yi in(9,17) and xi in(-6,-2,1,5): L=FERRO[-1]
                    elif op==8:
                        t=base(p,n,g)+.03*(3-abs(x)) if (fr or tr or topo) else base(p,n,g)
                        L=tom(FERRO,t)
                        if fr:
                            if yi in(8,17): L=tom(FERRO,t+.18)
                            if xi in(-1,0): L=tom(FERRO,.92+.06*g)            # nervura da cruz
                            if yi==15: L=tom(FERRO,.88+.06*g)
                            if yi==14 : L=tom(FERRO,.80+.06*g) if xi in(-1,0,-7,6) else tom(ESC,.4+.3*g)
                            if yi==13: L=tom(FERRO,.88+.06*g)
                            if yi in(9,11) and xi in(-5,-3,2,4): L=tom(ESC,.7+.3*g)
                        if lat:
                            if zi in(7,6): L=tom(FERRO,t+.16)
                            if zi==5: L=tom(FERRO,t-.22)
                            if yi in(8,7): L=tom(FERRO,t+(.18 if yi==8 else -.2))   # emenda das duas chapas
                            if yi in(8,) and zi%4==0 or zi==6 and yi in(10,13,16): L=FERRO[-1]
                            if 9<yi<16 and -5<=zi<=1 and cruz(z+2,y,15): L=tom(VERM,.66+.09*g)
                        if tr and yi in(8,7): L=tom(FERRO,t+(.18 if yi==8 else -.2))
                        if (topo or tr and y>8) :
                            if xi in(-1,0): L=tom(VERM,.70+.16*(zi%2 if topo else yi%2)+.08*g)    # crista de pano
                            elif xi in(-2,1): L=tom(FERRO,t-.24)
                    else:
                        if lat:
                            dz,dy=z-C0[0],y-C0[1];q=np.hypot(dz,dy);a=np.degrees(np.arctan2(dy,dz))%360
                            f=(a+q*7.5)/40.;e=f-np.floor(f);lar=1/max(q*.70,1)
                            t=base(p,n,g)+.02;t+=.34 if e<lar else -.36 if e>1-lar else -.24*(e-.5)
                            L=tom(FERRO,t)
                            if q<4.6: L=tom(PANO,.74+.08*g+.02*dy)
                            if 3.7<q<4.7: L=tom(VERM,.40+.10*g+.03*dy)
                            if q<3.6 and (zi in(-1,) or yi==9): L=tom(VERM,.66+.10*g)
                        else:
                            L=tom(FERRO,fecho(p,n,g,3 if not topo else 4))
                            if topo and abs(x)>6 : L=tom(FERRO,.80+.06*g)
                        if fr and yi==8: L=tom(FERRO,.90+.05*g)
                    out[v+j,u+i]=[*np.clip(np.rint(rgb(np.array(L).reshape(1,3))[0]),0,255),255]
    return out
def junto(a,s,yaw,p,e):
    t=np.array(a.convert('RGBA'));q=np.array(s.convert('RGBA'));t[q[...,3]>0]=q[q[...,3]>0];return render(Image.fromarray(t),NAUTILO,yaw,p,e)
def prancha(ops,saida):
    vivo=Image.open('vivo.png');F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1560,1080;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    def cola(m,cx,cy): o.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m)
    for i,(n,t,s) in enumerate(ops):
        im=Image.open(f'ferro-{n}.png');cx=260+i*520
        d.text((cx,38),f'{n}  {t}',font=F(27),fill='white',anchor='mm');d.text((cx,72),s,font=F(17,0),fill='#E4EEF0',anchor='mm')
        cola(junto(vivo,im,140,20,17),cx,320);cola(junto(vivo,im,270,4,9),cx-125,690);cola(junto(vivo,im,320,30,8),cx+130,690);cola(junto(vivo,im,180,8,9),cx-125,930);cola(junto(vivo,im,220,25,8),cx+130,930)
    o.save(saida)
if __name__=='__main__':
    for k in(7,8,9): Image.fromarray(armadura(k)).save(f'ferro-{k}.png')
    prancha([(7,'tabardo','a mesma roupa do nosso cavalo de ferro'),(8,'elmo de cruzado','a concha virou capacete, com fresta e crista'),(9,'caracol de placas','chapas que seguem a espiral, escudo no miolo')],'ferro-rodada1.png')
