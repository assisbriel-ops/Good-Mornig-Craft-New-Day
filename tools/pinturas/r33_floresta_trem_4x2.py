# Ajustes: porquinho do balão (mão e rosto), floresta densa e trenzinho em 4x2.
from base27 import *
import r3_3x4 as r3, r24_2x2_natureza as r24, inspect
def salva(a,n): Image.fromarray(np.rint(a).clip(0,255).astype(np.uint8)[...,:3]).save(n)
# ---- porquinho ----
PC=['#8C6A51','#B98A72','#DAA992','#E8BCA7','#EECAB9','#F4D0BF','#F5D8C9']  # rampa do porco do quadro
PR=np.array([H(c) for c in PC])
def rosto(t,x,y):
    cy=85.2; X,Y=t.xx+.5,t.yy+.5
    def px(l,c,a=1.):
        for (i,j) in l: t.pintar((t.xx==i)&(t.yy==j),c,a)
    # orelhas de abano, dobradas para fora, com o lado de dentro mais rosado
    for s in (-1,1):
        f=lambda p:[(47.5+s*a,b) for a,b in p]
        v=.0 if s<0 else -.16
        t.pintar(t.poly(f([(2.5,80),(5,75),(8,75),(10,80),(8.5,83),(6,82)])),P(PR,.72+v)); t.pintar(t.poly(f([(5,79),(6.5,77),(8.5,80),(8,81)])),P(PR,.36+v*.6))
    cab=(((X-48)/8)**2+((Y-cy)/6.6)**2<=1)
    l=np.clip(.98-np.hypot(X-44.5,(Y-80.5))/15*.75,0,1); t.pintar(cab,P(PR,l))
    t.pintar(cab&(Y>89),PR[2],.5)
    # bochecha suave
    for bx,a in ((42.2,.34),(53.8,.42)): t.pintar(t.suave(((X-bx)/1.9)**2+((Y-87)/1.3)**2<=1,.5),H('#CE6550'),a)
    # olhos com brilho
    for ex in (43,51): px([(ex,83),(ex+1,83),(ex,84),(ex+1,84)],H('#33241C')); px([(ex,82),(ex+1,82)],H('#33241C')); px([(ex,84),(ex+1,84)],H('#5E3D2A'))
    # focinho em volume e sorrisinho
    foc=(((X-48)/3.7)**2+((Y-86.8)/2.2)**2<=1); t.pintar(foc,P(PR,np.clip(.52-(Y-85)*.09-(X-46)*.02,0,1))); px([(46,85),(47,85),(48,85),(49,85)],PR[5]); px([(46,87),(49,87)],H('#6E4A3A')); px([(46,86),(49,86)],PR[1])
    px([(45,89),(50,89)],PR[1],.9); px([(46,90),(47,90),(48,90),(49,90)],PR[1],.9)
r3.rosto_porco=rosto
src=inspect.getsource(r3.balao); i=src.index("    # patinha acenando"); j=src.index("    # bandeirinha")
src=src[:i]+'''    # braço dobrado com casquinho
    for a,b,c,v in [((55.5,91),(59.5,87.5),4,.62),((59.5,88),(61,82),3,.72)]:
        t.pintar(t.linha([a,b],c),P(PR,v))
    t.pintar(t.linha([(57.5,92.4),(61.6,88.4),(62.4,83)],1),PR[2],.75)
    for y,l in zip(range(77,83),["k.k.","KkKk","KKkk","KKkk","aaab","aaab"]):
        for i,c in enumerate(l):
            if c!='.': t.lab[y,59+i]={'k':H('#8C6A51'),'K':H('#AA8468'),'a':PR[5],'b':PR[3]}[c]
    t.pintar(t.linha([(bx+3,by+50),(bx+9,by+50)],1),H('#A87D49'))
'''+src[j:]
ns=dict(vars(r3));ns.update(P=P,PR=PR); exec(src,ns); salva(ns['balao'](),'porquinho.png')
# ---- floresta ----
s=inspect.getsource(r24.floresta).replace("[20, 40, 72][:2 + (W > 64)]","[14, 46, 78, 104]")
ns=dict(vars(r24)); exec(s,ns)
salva(ns['floresta'](250,128),'floresta.png')
# ---- trenzinho ----
def trem():
    t=Tela(128,64,73); X,Y=t.xx,t.yy; r=np.random.default_rng(5); ty=49
    t.lab[:]=t.rampa_campo(['#F7B06A','#FFC57E','#FFDE9F'],Y/36)
    sol=t.elip(100,19,8,8); t.brilho(sol,'#FFDE9F',6,.5); t.pintar(sol,H('#FFF2DB'))
    for cx,cy,rx in [(14,9,10),(22,11,8),(118,8,9)]: t.pintar(t.suave(t.elip(cx,cy,rx,1.6),.5),H('#FFF2DB'),.6)
    # serras em três distâncias, com pinheirinhos
    m=Y>27+3*np.sin(X/9)+2.5*np.sin(X/4.3+1); t.pintar(m,t.rampa_campo(['#E9A870','#E0985C'],(Y-24)/16))
    m=Y>33-4*np.cos((X-24)/17); t.pintar(m,t.rampa_campo(['#DA8341','#BC6320'],(Y-28)/16))
    for x in list(range(3,60,6))+list(range(96,126,5)):
        b=34-4*math.cos((x-24)/17)+r.uniform(0,3); h=r.uniform(5,8); t.pintar(t.poly([(x,b-h),(x+2.4,b+1),(x-2.4,b+1)]),H('#8A5425'),.75)
    m=Y>41-3*np.cos((X-92)/20); t.pintar(m,t.rampa_campo(['#A1B739','#8BA521','#7C9215','#687A13'],(Y-38)/26))
    for _ in range(90):
        x,y=r.uniform(0,128),r.uniform(42,48); t.pintar(t.linha([(x,y),(x+3,y)],1),H(['#A1B739','#7C9215'][int(r.integers(2))]),.6)
    # leito de brita, dormentes e trilho
    t.pintar((Y>=ty+3)&(Y<ty+7),t.rampa_campo(['#A8937A','#8A7660'],(Y-ty-3)/4)); 
    for x in range(1,128,4): t.pintar((X>=x)&(X<x+2)&(Y>=ty+4)&(Y<ty+6),H('#5E482C'))
    t.pintar(Y==ty+3,H('#7E7E7E')); 
    # poste do telégrafo, atrás do trem
    for x in (11,63,115):
        t.pintar((X==x)&(Y>=22)&(Y<ty),H('#5E482C')); t.pintar((X>=x-3)&(X<x+4)&(Y==24),H('#5E482C'))
    for a,b in ((11,63),(63,115),(-41,11),(115,167)):
        for x in range(max(0,a),min(128,b)): t.pintar((X==x)&(Y==int(round(24+3.2*(1-((x-(a+b)/2)/26)**2)))),H('#715431'),.55)
    def roda(x,y,R,c):
        t.pintar(t.elip(x,y,R,R),H('#242424')); t.pintar(t.elip(x,y,R-1.2,R-1.2),H(c)); t.pintar(t.elip(x,y,.8,.8),H('#A3A3A3'))
    def vagao(x0,w,cor):
        t.pintar((X>=x0)&(X<x0+w)&(Y>=ty-13)&(Y<ty),t.rampa_campo(cor,(Y-ty+13)/13)); t.pintar((X>=x0-1)&(X<x0+w+1)&(Y>=ty-15)&(Y<ty-13),H('#383838')); t.pintar((X>=x0)&(X<x0+w)&(Y==ty-15),H('#696969'))
        t.pintar((X>=x0)&(X<x0+w)&(Y==ty-4),H('#FFDE9F'),.75)
        for k in range(3):
            xx=x0+2+k*(w-4+1)//3; q=(X>=xx)&(X<xx+3+(w>17))&(Y>=ty-11)&(Y<ty-6); t.pintar(q,H('#FFDE9F')); t.pintar(q&(Y==ty-11),H('#FFF2DB'))
        t.pintar((X>=x0+1)&(X<x0+w-1)&(Y>=ty)&(Y<ty+1),H('#2C2C2C')); 
        for x in (x0+4,x0+w-4): roda(x,ty+1,2.4,'#696969')
    AZ_,LA_,VE_=['#5C95DB','#4381CE','#346EBB'],['#E59052','#D57A36','#BC6320'],['#7FA05A','#6C8E48','#587838']
    vagao(5,18,VE_); vagao(26,18,AZ_); vagao(47,18,LA_)
    for x in (23,44,65): t.pintar((X>=x)&(X<x+3)&(Y==ty-1),H('#2C2C2C'))
    # locomotiva: tênder/cabine, caldeira com cintas de latão, domo, chaminé, farol e limpa-trilho
    L=68; V=['#C84848','#B53131','#A12525']
    t.pintar((X>=L)&(X<L+13)&(Y>=ty-17)&(Y<ty),t.rampa_campo(V,(X-L)/13)); t.pintar((X>=L-1)&(X<L+15)&(Y>=ty-20)&(Y<ty-17),H('#2C2C2C')); t.pintar((X>=L)&(X<L+14)&(Y==ty-20),H('#696969'))
    q=(X>=L+3)&(X<L+10)&(Y>=ty-14)&(Y<ty-8); t.pintar(q,H('#5E3D1B')); q=(X>=L+4)&(X<L+9)&(Y>=ty-13)&(Y<ty-8); t.pintar(q,H('#FFDE9F'))
    t.pintar(t.elip(L+7,ty-8.6,1.6,1.8)&(Y<ty-8),H('#33241C')); t.pintar((X>=L+5)&(X<L+9)&(Y==ty-11),H('#346EBB'))   # maquinista de boné
    cal=(X>=L+13)&(X<L+30)&(Y>=ty-11)&(Y<ty-1); t.pintar(cal,t.rampa_campo(['#525252','#7E7E7E','#464646','#383838','#2C2C2C'],(Y-ty+11)/10))
    for x in (L+16,L+22,L+28): t.pintar(cal&(X==x),H('#E1AD4C'))
    t.pintar(t.elip(L+19.5,ty-11,2.2,2.6)&(Y<ty-10),H('#E1AD4C')); t.pintar((X==L+18)&(Y==ty-13),H('#FFF2DB'))
    t.pintar(t.poly([(L+23,ty-19),(L+28,ty-19),(L+27,ty-12),(L+24,ty-12)]),t.rampa_campo(['#525252','#2C2C2C'],(X-L-23)/5)); t.pintar((X>=L+22)&(X<L+30)&(Y>=ty-21)&(Y<ty-19),H('#B53131'))
    t.pintar((X>=L+30)&(X<L+32)&(Y>=ty-10)&(Y<ty-1),t.rampa_campo(V,(Y-ty+10)/9)); t.pintar((X>=L+31)&(X<L+34)&(Y>=ty-14)&(Y<ty-10),H('#E1AD4C')); t.pintar((X==L+33)&(Y>=ty-13)&(Y<ty-11),H('#FFFFCC')); t.brilho((X==L+34)&(Y>=ty-13)&(Y<ty-11),'#FFFFCC',2,.9)
    t.pintar((X>=L+13)&(X<L+32)&(Y>=ty-1)&(Y<ty+1),H('#A12525')); t.pintar(t.poly([(L+31,ty-1),(L+38,ty+3),(L+31,ty+3)]),H('#A12525'))
    for k in range(3): t.pintar(t.linha([(L+32+k*2,ty+k*.5),(L+32+k*2.4,ty+2)],1),H('#C84848'))
    roda(L+6,ty,3.6,'#B53131'); roda(L+16,ty,3.6,'#B53131'); roda(L+24,ty+1,2.5,'#B53131'); roda(L+30,ty+1,2.2,'#B53131'); t.pintar((X>=L+6)&(X<L+18)&(Y==ty+1),H('#C3C3C3'))
    # fumaça comprida, levada para trás
    for k in range(17):
        f=k/16; x=L+25-f*78; y=ty-23-14*f**.55+1.3*math.sin(k*1.4); R=2.2+4.2*f**.7
        m=t.elip(x,y,R*1.25,R*.85); t.pintar(t.suave(m,.6),t.rampa_campo(['#FFF2DB','#F0E0D2','#D9BFA8'],(Y-y+R)/(2*R)),.92-.62*f)
    # capim e florzinhas na frente
    t.pintar(Y>=ty+8+np.sin(X/6)*.8,t.rampa_campo(['#8BA521','#687A13','#566610'],(Y-ty-7)/8))
    for _ in range(150):
        x=r.uniform(0,128); b=r.uniform(60,65); h=r.uniform(3,8); t.pintar(t.linha([(x,b),(x+r.uniform(-1.5,2),b-h)],1),H(['#A1B739','#8BA521','#7C9215','#CDB04A'][int(r.integers(4))]))
    for _ in range(16):
        x,y=int(r.integers(3,124)),int(r.integers(56,61)); t.pintar((X>=x)&(X<x+2)&(Y==y),H(['#FFF2DB','#C84848','#FED05E'][int(r.integers(3))]))
    fim(t,'trem.png',.009)
trem()

