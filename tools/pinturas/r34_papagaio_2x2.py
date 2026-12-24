# 2x2 "Papagaio pirata", refeito: de frente, maior, na cabine do navio. Cores do quadro anterior (lãs, folhas, tábuas escuras, cobre e papel da GM).
from base27 import *
t=Tela(64,64,62); X,Y=t.xx+.5,t.yy+.5; r=np.random.default_rng(6)
VE=['#B9C95A','#A1B739','#99B235','#8BA521','#7C9215','#687A13','#4F5E10']; PT=['#6A6A6A','#525252','#464646','#383838','#2C2C2C']
OU=['#FFDE9F','#E1AD4C','#CA9635','#8A5F1E']; VR=['#D85A52','#C43232','#A92C2F','#7E2629']; AZ=['#6C93DC','#3F6BC0','#3159AA','#213A71']
def R(x0,y0,x1,y1): return (t.xx>=x0)&(t.xx<x1)&(t.yy>=y0)&(t.yy<y1)
def rc(c,f): return t.rampa_campo(c,f)
def el(cx,cy,a,b): return ((X-cx)/a)**2+((Y-cy)/b)**2<=1
# casco por dentro: tábuas deitadas, com emenda e prego
fil=((t.yy)//8).astype(int); tab=r.uniform(-.12,.12,9)
t.lab[:]=rc(['#6F4523','#5C371A','#4A2B15','#39210F'],np.hypot(X-10,Y-16)/66+tab[np.clip(fil,0,8)]+.05*np.sin(X*.5+fil*2+np.sin(Y*1.4)))
t.pintar(t.yy%8==7,H('#2A180B'),.75); t.pintar(t.yy%8==0,H('#7F5230'),.25)
for j,x in enumerate((21,44,8,30,55,17,40,26)): t.pintar(R(x,j*8,x+1,j*8+7),H('#2A180B'),.6); t.pintar(R(x+2,j*8+3,x+3,j*8+4)|R(x-2,j*8+3,x-1,j*8+4),H('#8C8C8C'),.5)
t.lab[...,1:]*=.70; t.lab[...,0]-=.012   # parede mais calma, para o papagaio saltar
# escotilha: aro de latão com rebites, mar e lua
ex,ey=52,14
t.pintar(t.suave(el(ex+1,ey+1.5,10.6,10.6),1),H('#1E110A'),.55); t.pintar(el(ex,ey,10,10),rc(OU,np.clip(((X-ex)+(Y-ey)+13)/27,0,1)))
v=el(ex,ey,7.4,7.4); t.pintar(v,rc(['#213A71','#2F5096','#5B7DBE'],(Y-ey+8)/11)); t.pintar(v&(Y>ey+2),rc(['#3B62AB','#1D3366'],(Y-ey-2)/6)); t.pintar(el(ex+2.5,ey-2.5,2.5,2.5),H('#FFF2DB'))
for y,w in ((3,3),(4,2),(5,3),(6,1)): t.pintar(R(ex+2-w//2,ey+y,ex+3+w//2,ey+y+1)&v,H('#E9D9B6'),.6)
t.pintar(el(ex,ey,7.4,7.4)&~el(ex,ey,6.6,6.6),H('#5E3D1B'),.6)
for a in range(8): q=a*math.pi/4+.4; t.pintar((t.xx==int(ex+8.7*math.cos(q)))&(t.yy==int(ey+8.7*math.sin(q))),H('#5E3D1B'),.8)
# mapa do tesouro preso com adaga de tinta: pergaminho com beira queimada
mp=t.poly([(45,30),(61,29),(62,31),(61,38),(62,46),(60,48),(46,49),(44,47),(45,39),(44,32)])
t.pintar(t.suave(np.roll(np.roll(mp,2,0),1,1),.9),H('#1E110A'),.55); t.pintar(mp,rc(['#FFF2DB','#F2DDC7','#D9BD9B'],np.hypot(X-50,Y-34)/18)); 
bd=mp&~(np.roll(mp,1,0)&np.roll(mp,-1,0)&np.roll(mp,1,1)&np.roll(mp,-1,1)); t.pintar(bd,H('#A9804F'),.75)
il=t.poly([(48,36),(52,33),(57,34),(59,38),(56,42),(51,43),(48,40)]); t.pintar(il,rc(['#A1B739','#7C9215'],(Y-33)/10),.8); t.pintar(il&~np.roll(il,-1,0),H('#687A13'),.8)
for x,y in ((47,46),(49,45),(51,44),(52,41),(53,39)): t.pintar((t.xx==x)&(t.yy==y),H('#752C2E'))
for x,y in ((55,36),(57,36),(56,37),(55,38),(57,38)): t.pintar((t.xx==x)&(t.yy==y),H('#C43232'))
t.pintar(R(52,30,54,32),H('#C43232')); t.pintar(R(52,30,53,31),H('#F08A80'))
# lampião de navio aceso, com gaiola
lx=10
t.brilho(el(lx,19,9,10),'#FFA837',9,.42)
t.pintar(R(lx,0,lx+1,6),H('#8C8C8C')); t.pintar(el(lx+.5,7,2.6,2.6)&~el(lx+.5,7,1.6,1.6),H('#CA9635'))
t.pintar(t.poly([(lx-2,9),(lx+3,9),(lx+5,12),(lx-4,12)]),rc(OU,(X-lx+4)/9)); t.pintar(R(lx-5,12,lx+6,14),rc(OU,(X-lx+5)/11))
vi=((np.abs(X-lx-.5)<=4.4+0)&(Y>=14)&(Y<25)); t.pintar(vi,rc(['#FFF6D8','#FFDE9F','#FFA837','#C9742A'],np.hypot(X-lx-.5,(Y-20)*.8)/6.5))
t.pintar(el(lx+.5,20,1.4,3)|R(lx,15,lx+1,18),H('#FFFFF0')); t.pintar(R(lx,23,lx+1,25),H('#5E3D1B'))
for d in (-4,5): t.pintar(R(lx+d,14,lx+d+1,25),H('#8A5F1E'),.9)
t.pintar(R(lx-5,18,lx+6,19)&~el(lx+.5,19,2.4,3),H('#8A5F1E'),.7)
t.pintar(R(lx-5,25,lx+6,27),rc(OU,(X-lx+5)/11)); t.pintar(R(lx-4,27,lx+5,29),rc(OU[1:],(X-lx+4)/9))
# sombra do papagaio na parede
t.pintar(t.suave(el(37,36,12,17)|el(37,20,11,10),1.6),H('#1E110A'),.4)
# cauda comprida, atrás do poleiro
for x0,c,b in ((27,AZ,60),(35,AZ,60),(29,VR,63),(32,VR,64)):
    m=t.poly([(x0,46),(x0+3,46),(x0+2,b),(x0+1,b)]); t.pintar(m,rc(c,(X-x0)/3.5*.6+(Y-46)/40)); t.pintar(m&(t.xx==x0+2),H('#33201A'),.4)
# corpo com penas em escama
def penas(m,c,l,p=3):
    fy=(t.yy//p).astype(int); ox=(t.xx+(fy%2)*2)%4; e=np.where(((t.yy%p==p-1)&((ox==1)|(ox==2)))|((t.yy%p==p-2)&((ox==0)|(ox==3))),.2,0)-np.where((t.yy%p==0)&((ox==1)|(ox==2)),.1,0)
    t.pintar(m,rc(c,np.clip(l+e,0,1)))
cor=el(32,37,10.5,13.5); penas(cor,VE,.05+np.clip((X-22)/26,0,1)*.6+np.clip((Y-40)/26,0,1)*.3)
pe=el(32,34,6,8); t.pintar(t.suave(pe,1),H('#D8C24A'),.38)
for s in (-1,1):   # asas fechadas: ombro vermelho, verde, pontas azuis
    f=lambda p:[(32+s*a,b) for a,b in p]
    w=t.poly(f([(8,26),(11.5,29),(13,36),(12,45),(8.5,54),(6.5,50),(7,38)])); k=.12 if s<0 else .5
    t.pintar(w,rc(VE,np.clip(k+(Y-26)/60,0,1))); t.pintar(w&(Y<33),rc(VR,k+(Y-26)/20)); t.pintar(w&(Y>=33)&(Y<35),H('#E1C04C')); t.pintar(w&(Y>=42),rc(AZ,k+(Y-42)/24))
    t.pintar(w&((t.xx+t.yy//3)%3==0)&(Y>=35),H('#33401A' ) if False else H('#213A3A'),.28)
# poleiro torneado com corda
t.pintar(R(1,49,63,53),rc(['#B98A52','#946E40','#715431','#4E3A22'],(Y-49)/4)); 
for a,b in ((1,4),(60,63)): t.pintar(R(a,47,b,55),rc(OU,(Y-47)/8))
for x0 in (16,44):
    for x in range(x0,x0+6): t.pintar(R(x,48,x+1,54),H('#E3CDA0' if x%2==0 else '#B89A68')); 
t.pintar(R(15,54,49,55),H('#1E110A'),.35)
t.pintar(t.poly([(31,53),(34,53),(34,64),(31,64)])&False,H('#5E482C'))
for fx in (26,35):  # pés
    for i in range(3): t.pintar(R(fx+i*1,48,fx+i+1,52),H(['#A8A8A8','#8C8C8C','#747474'][i])); 
    t.pintar(R(fx+1,49,fx+2,52),H('#5A5A5A'),.5); t.pintar(R(fx,51,fx+3,52),H('#383838'))
# cabeça
cab=el(32,20.5,9.6,9.2); penas(cab,VE,.05+np.clip((X-23)/22,0,1)*.55+np.clip((Y-24)/14,0,1)*.25)
for s in (-1,1):
    b=el(32+s*5.4,21.5,4,4.6); t.pintar(b,rc(['#FFFFFF','#EDEDED','#C9C9C9'],(X-24)/17+(Y-18)/22)); 
    for y in (23,25): t.pintar(b&(t.yy==y)&((t.xx+y)%2==0),H('#B0A8A0'),.7)
# bico de gancho
bi=t.poly([(29,17.5),(34,17.5),(36,21),(35,25),(33,28.5),(31.5,30),(30,28),(28,25),(27.5,21)]); t.pintar(bi,rc(['#FFD9A0','#F0A45E','#DD8440','#B9621F'],(X-27)/11+(Y-17)/34)); t.pintar(R(30,18,31,24),H('#FFF2DB'),.7); t.pintar(bi&(Y>25.5),H('#5E3D1B'),.75); t.pintar(R(29,19,30,20)|R(34,19,35,20),H('#7D4215'))
# olho vivo e tapa-olho com fita
t.pintar(R(24,19,28,23)&~((t.xx==24)&((t.yy==19)|(t.yy==22))),H('#E9BC36')); t.pintar(R(25,20,27,22),H('#1B1B1B')); t.pintar(R(25,20,26,21),H('#FFFFFF')); t.pintar(R(24,18,28,19),H('#687A13'),.9)
t.pintar(t.linha([(23,26),(41,13)],1)&(cab)&(X>33)|t.linha([(41,24),(37,21)],1)&cab,H('#241A14'))
tp=t.poly([(35.8,18),(40.6,18),(40.6,21),(39,24),(37,24),(35.6,21)]); t.pintar(tp,rc(PT[1:],(X-34)/6)); t.pintar(R(36,18,41,19)&tp,H('#6A6A6A')); t.pintar(R(37,20,38,22),H('#7E7E7E'),.6)
t.pintar(t.linha([(24,14),(35,18)],1)&cab&(Y>13),H('#241A14'))
# tricórnio com galão dourado
co=t.poly([(24,13),(25,7),(29,3.5),(36,3.5),(40,7),(41,13)]); t.pintar(co,rc(PT,(X-24)/18))
ab=t.poly([(14,8),(18,12),(25,9.6),(32,8.6),(39,9.6),(46,12),(50,8),(47,15),(40,16.4),(32,14.6),(24,16.4),(17,15)]); t.pintar(ab,rc(PT,(X-14)/36))
borda=ab&~np.roll(ab,1,0); t.pintar(borda,rc(OU,(X-14)/40)); t.pintar(ab&~np.roll(ab,-1,0),H('#1B1B1B'),.6)
for l,(y) in zip([".www.","wkwkw",".www."],(10,11,12)):
    for i,c in enumerate(l):
        if c!='.': t.pintar((t.xx==30+i)&(t.yy==y),H('#F0F0F0' if c=='w' else '#1B1B1B'))
# luz quente do lampião na beirada
t.pintar(t.suave(cor|cab,.1)*np.clip((27-X)/9,0,1),H('#FFC45E'),.22)
fim(t,'papagaio.png',.008)
