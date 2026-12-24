"""Sela do nautilo (equipment/nautilus_saddle/saddle, 128x128): so a caixa do casco, inflada 0.2 (NautilusSaddleModel, 26.4.1).
4 sela de couro GM (item/saddle), 5 esteira de nori (dried_kelp_top/side), 6 almofada de la azul (blue_wool)."""
from molde import *
CX=G(n='casco',o=(-7,8,-8),s=(14,10,16),uv=(0,0),aberto=1)
SELA=G(CX,inf=.2)
lab=lambda h:oklab(de_hex([h]))[0]
R=lambda hs:np.array([lab(h) for h in hs])
def tom(r,t): t=np.clip(t,0,1)*(len(r)-1);i=min(int(t),len(r)-2);return r[i]+(r[i+1]-r[i])*(t-i)
COURO=R(['#62482F','#7E5E3E','#8B6845','#97714B','#A37950','#A77D54']);FERRO=R(['#575757','#616161','#6A6A6A'])
NORI=R(['#403A14','#4E471C','#595222','#625A27','#6B622C','#726930']);CORDA=R(['#C9BFBA','#DDD5D0','#E8E3E0'])
LA=R(['#1C315C','#2C4A8E','#3D5EAD','#4C70BB','#5A7DC5','#6484C7'])
VEIO=[.62,.92,.78,.55,.84,.98,.66,.88,.60,.95,.74,.56]
def estribo(z,y,topo,c=0):                                  # correia de 1 px e ferro em U
    i=int(np.floor(z))-c;v=int(np.floor(y))
    if i==0 and 11<=v<topo: return 'c'
    if v==10 and i in(-1,1) or v==9 and i in(-1,0,1) : return 'f'
    return None
def sela(op):
    r=np.random.default_rng(op);out=np.zeros((128,128,4),np.uint8)
    for (u,v),(w,h),o,di,dj,n in faces(CX):
        for j in range(h):
            for i in range(w):
                x,y,z=o+di*(i+.5)+dj*(j+.5);g=r.normal(0,1);L=None;topo=n[1]>.5;lat=abs(n[0])>.5
                if n[1]<-.5: continue
                d=abs(x) if topo else 7+18-y                 # distancia do meio, descendo pelo lado
                zi=int(np.floor(z))
                if op==4 and(topo or lat):
                    lim=(5.6 if d>3 else 4.9)-(1.0 if d>10.5 else 0)-(1 if d>11.4 else 0);m=lim-abs(z)
                    if d<12.4 and m>0:
                        t=VEIO[(zi+6)%12]*.9+.05*g-.012*max(0,d-7)
                        if topo: t+=(.12 if zi>=3 else 0)-.40*np.clip(1.25-np.hypot(x/4.6,(z+.3)/3.4),0,.8)/.8+(.10 if zi<=-4 else 0)
                        if m<=1 and not topo or d>11.4: t-=.34  # beirada
                        L=tom(COURO,t)
                    elif lat:
                        q=estribo(z,y,13)
                        if q: L=tom(COURO,.45+.08*g+.03*(y-11)) if q=='c' else tom(FERRO,.5+.3*g+(.3 if y>10 else 0))
                if op==5 and(topo or lat):
                    fim=13+[0,1,0,-1,0,1,1,0,-1,0,0,1,0,-1][(zi+7)%14]
                    if d<fim and abs(z)<6.0:
                        k=int(d);t=.62+.09*g-(.28 if (k+(zi//4))%3==0 else 0)-.02*max(0,d-7)
                        if topo and abs(z)<3.5 and d<5: t+=.10
                        if d>fim-1 or abs(z)>5: t-=.18
                        L=tom(NORI,t)
                    if zi in(-4,3): L=tom(CORDA,.7+.25*((int(d)%2)-.5)+.12*g-.03*max(0,d-7)) # corda que abraca a concha
                    elif L is not None and zi in(-5,2) : L=tom(NORI,.10+.08*g)
                    if topo and int(np.floor(x))in(-4,3) and -4<zi<3: L=tom(CORDA,.65+.25*(zi%2-.5)+.12*g)
                    if topo and int(np.floor(x)) in(-5,2) and -4<zi<2: L=tom(NORI,.10+.08*g)
                if op==6:
                    if topo:
                        q=max(abs(x)/7,abs(z)/6);c=abs(z)>5 and abs(x)>6
                        if q<1 and not c:
                            e=min((7.6-abs(x))*.8,6-abs(z));t=.24+.21*min(e,3.2)+.07*g
                            if (int(np.floor(x)),zi) in((-1,-1),(0,0),(0,-1),(-1,0)): t-=.34   # botao no meio, fofinho
                            L=tom(LA,t)
                    if lat and y>16 and abs(z)<(6 if y>17 else 5): L=tom(LA,(.42 if y>17 else .20)+.08*g)   # a almofada tem altura
                    if L is None and (topo or lat) and zi in(-1,0) and (topo or y>13): L=tom(COURO,.62+.22*(zi==0)+.10*g-.02*max(0,d-7))
                    elif L is None and lat:
                        q=estribo(z,y,13,-1 if n[0]>0 else -1)
                        if zi in(-1,0) and int(y)==13: L=tom(COURO,.25+.1*g)
                        elif q: L=tom(COURO,.45+.08*g) if q=='c' else tom(FERRO,.5+.3*g+(.3 if y>10 else 0))
                if L is not None: out[v+j,u+i]=[*np.clip(np.rint(rgb(np.array(L).reshape(1,3))[0]),0,255),255]
    return out
def junto(a,s,yaw,p,e):                                      # bicho + sela na mesma cena
    t=np.array(a.convert('RGBA'));q=np.array(s.convert('RGBA'));t[q[...,3]>0]=q[q[...,3]>0];return render(Image.fromarray(t),NAUTILO,yaw,p,e)
if __name__=='__main__':
    vivo=Image.open('vivo.png')
    for k in(4,5,6): Image.fromarray(sela(k)).save(f'sela-{k}.png')
    F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1560,1080;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    def cola(m,cx,cy): o.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m)
    for i,(n,t,s) in enumerate([(4,'a nossa sela','a mesma do item, no couro da GM'),(5,'esteira de nori','folha de alga amarrada com a corda do bloco'),(6,'almofadinha','lã azul fofa, presa com cinta de couro')]):
        im=Image.open(f'sela-{n}.png');cx=260+i*520
        d.text((cx,38),f'{n}  {t}',font=F(27),fill='white',anchor='mm');d.text((cx,72),s,font=F(17,0),fill='#E4EEF0',anchor='mm')
        cola(junto(vivo,im,140,26,17),cx,330);cola(junto(vivo,im,90,4,9),cx-125,690);cola(junto(vivo,im,320,30,8),cx+130,690);cola(junto(vivo,im,180,60,8),cx,925)
    o.save('sela-rodada1.png')
