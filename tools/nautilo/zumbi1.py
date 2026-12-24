"""Filhote misturado (8 = concha 6 + bicho 7) e nautilo zumbi, rodada 1 (9, 10, 11). O zumbi nasce do adulto 5 aprovado."""
from moldeb import *
from naut1 import tom,RAMP,grao,NOMES
R='/home/user/good-mornig-craft-new-day/assets/minecraft/textures/'
def filhote():
    a,b=np.array(Image.open('nautilo-6.png')),np.array(Image.open('nautilo-7.png'));o=a.copy()
    for c in FILHOTE[3:]:
        for ((u,v),(w,h),*_r) in faces(c): o[v:v+h,u:u+w]=b[v:v+h,u:u+w]
    return o
ve=np.array(Image.open('nautilo-5.png'));G_=grao(11)
AF=RAMP(['#374E44','#456257','#547667','#6F9986','#8BAD9E','#A9C2B4'])        # pele do afogado GM
MU=RAMP(['#5F6A26','#747E2F','#7E8933','#919E3B','#A4AE45']);MA=RAMP(['#5A6500','#6D7200','#7F7E00'])   # musgo e alga GM
SG=RAMP(['#722A2A','#903939','#A14545']);ES=RAMP(['#251B13','#33251A','#46341F'])
AB=RAMP(['#5C401E','#694923','#735227','#83602F','#947041']);FE=RAMP(['#8F8F8F','#C4C4C4'])
def pixels():
    for c in NAUTILO:
        for k,((u,v),(w,h),o,di,dj,n) in enumerate(faces(c)):
            for j in range(h):
                for i in range(w):
                    if v+j<128 and u+i<128 and ve[v+j,u+i,3]:
                        p=o+di*(i+.5)+dj*(j+.5);q=np.floor(p+16).astype(int)%48;yield c['n'],NOMES[k],p,n,G_[tuple(q)],v+j,u+i
def bolha(p,L,g,bico=.9):
    return min((np.linalg.norm((p-np.array(c))*np.array([1,1,1]))-r for *c,r in L))+g*bico
def fio(p,n,F):                                            # alga pendurada: (lado ou face, posicao, topo, comprimento)
    x,y,z=p
    for f,q,t,c in F:
        if (f=='L' and n[0]>.5 or f=='O' and n[0]<-.5): a=z
        elif f=='F' and n[2]>.5 or f=='T' and n[2]<-.5: a=x
        else: continue
        s=int(t-y);
        if 0<=t-y<c and int(np.floor(a))==q+(1 if s%4 in(2,3) else 0): return True
    return False
CR_={'9':dict(musgo=[(3,18,-3,4.0),(-7,17,-6,3.2),(7,3,-8,3.0),(-7,1,4,2.6)],fios=[('L',-3,16,8),('L',-6,17,5),('O',-5,15,7),('O',1,17,4),('F',2,17,5),('F',-5,17,3),('T',3,16,6),('T',-3,17,4)]),
     '10':dict(musgo=[(-6,18,4,2.8),(-7,2,-7,3.2),(7,1,5,2.4)],fios=[('O',4,16,6),('T',-5,8,5)],buraco=[(7,16.5,-5.5,5.2),(-7,12,-1,2.3)]),
     '11':dict(musgo=[(-5,18,5,2.6),(7,1,-7,2.6),(-7,16,-8,2.6)],fios=[('O',-7,14,5),('F',-4,17,4)],buraco=[(7,12.3,-3,4.0),(-7,12.3,0,3.0),(0,18,-4,3.0)],tabua=1,craca=1)}
RACHA={'10':[('L',[(0,14),(1,14),(2,13),(2,12),(3,11),(4,11)]),('L',[(-4,11),(-4,10),(-3,9),(-3,8),(-2,7)]),('O',[(-3,14),(-4,15),(-4,16),(-5,17)]),('O',[(1,10),(2,9),(2,8)])],'11':[('L',[(0,14),(1,15),(1,16)]),('O',[(4,10),(5,9)])]}
def tabuas(p,n,g):
    """tabuas pregadas por cima dos rombos: devolve cor ou None"""
    x,y,z=p
    def cor(a,b,comp,larg):                                # a ao longo, b na largura
        if not(0<=a<comp and 0<=b<larg): return None
        if b==larg//2 and a in(1,comp-2): return FE[1]
        return tom(AB,(.30 if b==0 else .82 if b==larg-1 else .58)+.14*g-(.15 if a in(0,comp-1) else 0))
    Z,Y_,X_=(int(np.floor(q)) for q in(z,y,x))
    if n[0]>.5: 
        r=cor(Z+8,Y_-13,10,3);return r if r is not None else cor(Z+6,Y_-9,11,3)
    if n[0]<-.5: return cor(Z+5,Y_-11,11,3)
    if n[1]>.5: return cor(X_+6,Z+6,12,3)
CRACA=[('L',3,4),('L',-3,3),('O',-4,4),('O',4,14),('F',2,11),('F',-6,9),('T',-3,4),('T',2,9)]
def zumbi(op):
    out=ve.copy();C=CR_[op]
    lab=oklab(ve[...,:3].reshape(-1,3).astype(float)).reshape(128,128,3)
    for nome,face,p,n,g,Y,X in pixels():
        x,y,z=p;L=lab[Y,X].copy()
        if nome in('casco','saia','fundo'):
            if nome!='fundo':
                L[0]-=.035+.02*(op!='9');L[1:]*=.55;L=L*.86+tom(AF,.75)*.14     # concha desbotada, esverdeada pela agua
                lado='L' if n[0]>.5 else 'O' if n[0]<-.5 else None;ij=(int(np.floor(z)),int(np.floor(y)))
                d=bolha(p,C['buraco'],g,.55) if 'buraco' in C else 9
                if d<0: L=tom(ES,.75+.25*g-.10*-d)
                elif d<.95: L=tom(RAMP(['#C6BDA9','#DDD6C3']),.5+.4*g)          # beirada quebrada, clara
                if d>=0 and any(l==lado and ij in c for l,c in RACHA.get(op,[])): L=tom(ES,1)
                if C.get('tabua'):
                    t=tabuas(p,n,g)
                    if t is not None: L=t
                if C.get('craca') and d>1:
                    for f,a0,b0 in CRACA:
                        a=z if f in 'LO' else x
                        if (f==lado or f=='F' and n[2]>.5 or f=='T' and n[2]<-.5):
                            i,j=int(np.floor(a))-a0,int(np.floor(y))-b0
                            if 0<=i<3 and 0<=j<3 : L=tom(ES,1) if (i,j)==(1,1) else tom(RAMP(['#A49C9A','#B9B1B0','#DAD3D2']),.15+.4*j+.15*g)
                b=bolha(p,C['musgo'],g)
                if b<0: L=tom(MU,.55+.22*g+.02*(y-9)-(.15 if b>-.7 else 0))
                elif fio(p,n,C['fios']) : L=tom(MU,.30+.2*g)
        else:
            t=(L[0]-.36)/.50                              # mesmo desenho do bicho vivo, na pele do afogado
            L=tom(AF,.10+.85*t+.05*g)
            if nome=='corpo' and abs(n[0])>.5:
                iu,jv=int(17.3-z),int(8-y);dir=n[0]>.5
                O=['ddd','dwd','.d.'] if dir else ['ddd','wwd','dd.']
                if 0<=iu-6<3 and 0<=jv-2<3 and O[jv-2][iu-6]!='.': L=RAMP(['#F1F1F1'])[0] if O[jv-2][iu-6]=='w' else tom(AF,.02+.05*g)
                elif (iu,jv) in((5,4),(5,5),(4,5),(9,1),(10,2),(4,6)) and (dir or iu>8): L=tom(SG,.5+.4*g)
            elif nome=='corpo' and n[1]>.5 and (int(x+5),int(17.3-z)) in((6,3),(7,3),(7,4),(2,4)): L=tom(SG,.5+.4*g)
            elif nome=='cima' and n[1]>.5 and (int(x+5),int(17.3-z)) in((7,2),(7,1),(3,3)): L=tom(SG,.4+.4*g)
        out[Y,X,:3]=np.clip(np.rint(rgb(np.array(L).reshape(1,3))[0]),0,255)
    return out
if __name__=='__main__':
    Image.fromarray(filhote()).save('nautilo-8.png')
    for k in('9','10','11'): Image.fromarray(zumbi(k)).save(f'nautilo-{k}.png')
    F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1560,1130;o=Image.fromarray(np.linspace([88,130,142],[50,84,100],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    def cola(m,cx,cy): o.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m)
    for i,(n,t,s) in enumerate([('9','afogado','concha desbotada, tomada pela alga'),('10','concha quebrada','rombo e rachaduras, dá para ver o escuro lá dentro'),('11','naufrágio','remendado com tábuas de navio, cheio de cracas')]):
        im=Image.open(f'nautilo-{n}.png');cx=260+i*520
        d.text((cx,38),f'{n}  {t}',font=F(27),fill='white',anchor='mm');d.text((cx,72),s,font=F(17,0),fill='#E4EEF0',anchor='mm')
        cola(render(im,NAUTILO,140,20,17),cx,310);cola(render(im,NAUTILO,220,20,10.5),cx-110,700);cola(render(im,NAUTILO,90,4,7.5),cx+150,660);cola(render(im,NAUTILO,270,4,7.5),cx+150,810)
        cola(render(im,NAUTILO,320,28,9.5),cx,985)
    o.save('nautilo-rodada4.png')
    o=Image.fromarray(np.linspace([104,150,164],[62,104,122],640)[:,None].repeat(1200,1).astype(np.uint8));d=ImageDraw.Draw(o)
    d.text((600,38),'8  concha do 6 + bicho do 7',font=F(27),fill='white',anchor='mm');im=Image.open('nautilo-8.png')
    cola(render(im,FILHOTE,140,20,30),250,330);cola(render(im,FILHOTE,90,4,16),590,230);cola(render(im,FILHOTE,320,28,16),590,440)
    b,s=render(Image.open('nautilo-5.png'),NAUTILO,140,20,12),render(im,FILHOTE,140,20,12);o.paste(b,(730,570-b.height),b);o.paste(s,(1035,570-s.height),s)
    o.save('filhote-8.png')
