# Choupo (1), rodada 4: portas 8 a 10 na madeira branca. A 8 e o prototipo do Gabriel (selva_58_folha_vazada). Rodar na raiz do repo.
import sys;sys.path.insert(0,'/mnt/project-files/choupo');sys.path.insert(0,'tools')
from madeira3 import *; from gm_tools import _img
yy2,xx2=np.mgrid[0:32,0:16]
def alvo(L):                                  # claridade -> cor da madeira 7 (branco limpo, fumaca no escuro)
    L=np.minimum(L,.948);C=.006+.026*np.clip((.923-L)/.22,0,1);return np.clip(np.rint(rgb(np.dstack([L,u[0]*C,u[1]*C]))),0,255)
def porta(n): return np.vstack([b(n+'_door_top'),b(n+'_door_bottom')])
def fibra(seed,pe=True,f=.011):
    o=n=np.random.default_rng(seed).normal(0,1,(32,16));o=n.copy()
    for k,p in((1,.8),(2,.6),(3,.35)): o=o+p*np.roll(n,k,0 if pe else 1)
    return f*o/1.45
def ferro(a,fonte,cond,dy=0,dx=0):
    for y,x in zip(*np.nonzero(cond)):
        c=fonte[y,x]
        if c[3] and lch(c[None,None])[1][0,0]<.02: a[y+dy,x+dx]=c
def dobr(a): ferro(a,porta('birch'),xx2<1)
G=-.030*yy2/31                                # degrade leve de cima para baixo
# 8 FOLHA: o desenho dele pixel a pixel; tabuas brancas, contorno e nervuras na fumaca
pr='prototipos/portas/selva_58_folha_vazada/jungle_door_'
A0=np.vstack([abrir(pr+'top.png'),abrir(pr+'bottom.png')]);L0,C0,_=lch(A0);m=opaco(A0)
metal=m&(C0<.02);folha=m&~metal&(((L0>.555)&(yy2<19)&(xx2>1)&(xx2<15))|((xx2==8)&(yy2>1)&(yy2<21)))
tab=m&~metal&~folha;md=np.median(L0[tab]);d=L0-md
L=np.where(d>0,.903+d*.5,.903+d*1.75);L[31]-=.03
L[folha]=(.715+(L0-.59)*.8)[folha]
A=np.dstack([alvo(L),np.where(m,255.,0)]);A[metal]=A0[metal]
class P_:
    def __init__(s,seed): s.L=np.full((32,16),.90);s.v=np.ones((32,16),bool);s.fp=fibra(seed);s.fd=fibra(seed+50,False);s.deit=np.zeros((32,16),bool)
    def aro(s,x0,x1,y0,y1,e=2):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                dx,dy=min(x-x0,x1-x),min(y-y0,y1-y)
                if dx>=e and dy>=e: continue
                s.v[y,x]=True;s.deit[y,x]=dx>=e;s.L[y,x]=.915+.012*(x==x0 or y==y0)-.045*(x==x1 or y==y1)
                if min(dx,dy)==e-1 and (dx>=e-1 and dy>=e-1): s.L[y,x]=.80
    def tabuas(s,x0,x1,y0,y1,frestas):
        t=[.012,-.012,.016,-.006,.006];k=0
        for x in range(x0,x1+1):
            if x in frestas: s.L[y0:y1+1,x]=.725;k+=1
            else: s.L[y0:y1+1,x]=.900+t[k]
            s.deit[y0:y1+1,x]=False
        s.L[y0,x0:x1+1]-=.05
    def fim(s):
        L=s.L+np.where(s.deit,s.fd,s.fp)+G;L[31]-=.03;return np.dstack([alvo(L),np.where(s.v,255.,0)])
# 9 SOL: meia-lua grande com tres raios, o sol nascendo atras do morro
q=P_(9);q.aro(0,15,0,31);q.tabuas(2,13,2,29,(5,10))
SOL=["mmm..rr..mmm","m....rr....m","m....rr....m",".r...rr...r.",".r...rr...r.","..r..rr..r..","..r..rr..r..","...rSSSSr...","...SSSSSS...","...SSSSSS..."]
q.L[2,2:14]=.90;q.deit[2,2:14]=True
for y,r in enumerate(SOL,3):
    for x,ch in enumerate(r,2):
        q.v[y,x]=ch!='.';acima=y==3 or SOL[y-4][x-2]!='S'
        q.L[y,x]={'.':.9,'m':.80,'r':.90 if x in(7,3,4,5) else .79,'S':.80 if not acima else .935}[ch]
q.L[13,2:14]=.935;q.L[14,2:14]=.905;q.L[15,2:14]=.73;q.deit[13:16,2:14]=True
Bp=q.fim();dobr(Bp);ferro(Bp,porta('mangrove'),(xx2>10)&(yy2>15)&(yy2<24))
# 10 SITIO: janelao em cruz no alto e veneziana embaixo
q=P_(10);q.aro(0,15,0,31)
vao=(yy2>=2)&(yy2<=14)&(xx2>=2)&(xx2<=13);q.v[vao]=False
for x,l in((7,.92),(8,.78)): q.v[2:15,x]=True;q.L[2:15,x]=l
q.v[8,2:14]=True;q.L[8,2:14]=.86;q.deit[8,2:14]=True
q.L[1,2:14]=.80;q.L[2:15,1]=.80;q.L[2:15,14]=.87
for y,l in((15,.935),(16,.905),(17,.78)): q.L[y,2:14]=l;q.deit[y,2:14]=True
for i,y0 in enumerate(range(18,30,3)):
    for k,l in enumerate((.925,.885,.725)): q.L[y0+k,2:14]=l+(.008,-.008)[i%2];q.deit[y0+k,2:14]=True
q.L[18:30,13]-=.03
Cc=q.fim();dobr(Cc);ferro(Cc,porta('acacia'),(xx2>9)&(yy2>14)&(yy2<27),0,2)
PT=[A,Bp,Cc];N=[('8 · Folha','o seu protótipo'),('9 · Sol nascente','o sol na janela, com raios'),('10 · Sítio','janelão em cruz e veneziana')]
if __name__=='__main__':
    folhas=[abrir(P+c+'_poplar_leaves.png') for c in('red','orange','yellow')]
    for n,a in zip((8,9,10),PT): _img(a[:16]).save(J+f'porta-{n}-top.png');_img(a[16:]).save(J+f'porta-{n}-bottom.png')
    W,D=fundo(1120,1030,'Porta do choupo: 8, 9 ou 10?','Embaixo, cada porta numa casinha de choupo.')
    for i,a in enumerate(PT):
        X=40+i*360;D.text((X,76),N[i][0],font=ft(24),fill='white');D.text((X,108),N[i][1],font=ft(15),fill='#E3E8DA')
        q=_img(a).resize((256,512),0);W.paste(q,(X+32,140),q)
        cn=Image.new('RGB',(80,80),(150,190,230))
        for x in range(5):
            f=_img(folhas[(x*2+i)%3]);cn.paste(f,(x*16,0),f);cn.paste(_img(folhas[(x+1)%3]),(x*16,16),_img(folhas[(x+1)%3]))
        for y in(2,3,4):
            for x in range(5): cn.paste(_img(casca if x in(0,4) else S['t']).convert('RGB'),(x*16,y*16))
        cn.paste('#4B5562',(32,48,48,80));q=_img(a);cn.paste(q,(32,48),q)
        W.paste(cn.resize((320,320),0),(X,670))
    W.save(J+'porta-rodada1.png')
