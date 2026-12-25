# Choupo (2), rodada 1: alcapoes 1 a 3, na madeira clara e com o branco da folha da porta 22. Rodar na raiz do repo.
import sys;sys.path.insert(0,'/mnt/project-files/choupo');sys.path.insert(0,'tools')
from porta7 import *; from gm_tools import _img
from PIL import ImageDraw
import math
FE=fibra(71,False,.013)[:16];FB=fibra(72)[:16]
br=lambda L,C=.016:branco(np.asarray(L,float),np.full((16,16),C))
def tabuado(jun=(5,10),tons=(.075,.035,.075)):      # ripas deitadas da porta, luz igual em cima e embaixo
    L=np.zeros((16,16));Lm=L.copy();k=0
    for y in range(16):
        Lm[y]=LC+tons[k]
        if y in jun: L[y]=LC-.10+FE[y]*.7;k+=1
        else: L[y]=LC+tons[k]+.018*(y==0 or y-1 in jun)-.018*(y+1 in jun)+FE[y]
    L[:,0]+=.010;L[:,15]-=.022;return L,Lm
def sombra(L,FO,furo): s=np.roll(FO,1,0)&~FO&~furo;s[0]=False;L[s]-=.055
def ferragem(o):                                    # so a dobradica (porta 22) em cima; sem puxador, como na vitrine
    h=A0[dob_];h=h[np.argsort(-h[:,0])][:3]
    for x0 in(2,11):
        for i in range(3): o[0,x0+i]=h[i]
def fim(L,Lm,cont,nerv,furo):
    sombra(L,cont|nerv,furo);o=np.dstack([marrom(L,Lm),np.where(furo,0,255.)])
    o[cont,:3]=br(.905+FB*.7)[cont];o[nerv,:3]=br(.858+FB*.7,.021)[nerv];return o
Z=lambda:np.zeros((16,16),bool)
# 1 FOLHA DEITADA: a folha da porta na diagonal, as nervuras saem retas
def folha_diag():
    c,n,f=Z(),Z(),Z();r,q=np.mgrid[0:12,0:12]
    den=(np.hypot(r-9,q-9)<=9.4)&(np.hypot(r-2,q-2)<=9.4);p=np.pad(den,1)
    bor=den&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
    nv=den&~bor&((r+q==11)|((q==6)&(r<5))|((r==5)&(q>6))|((q==3)&(r<8))|((r==8)&(q>3)))
    c[1:13,2:14]=bor;n[1:13,2:14]=nv;f[1:13,2:14]=den&~bor&~nv;c[12,1]=True;return c,n,f
c,n,f=folha_diag();f[13:]=False;L,Lm=tabuado();A1=fim(L,Lm,c,n,f);ferragem(A1)
# 2 CLARABOIA: a folha bem de perto, so as nervuras segurando o vao
L,Lm=tabuado((),(.06,));c,n,f=Z(),Z(),Z()
vao=(yy>=3)&(yy<=12)&(xx>=2)&(xx<=13);k=np.where(xx>7,xx-8,7-xx)
c|=vao&(k==0);n|=vao&~c&((yy+k)%4==3);f=vao&~c&~n
L[2,2:14]-=.10;L[13,2:14]+=.012;L[3:13,1]-=.06;L[:,:]+=0
A2=fim(L,Lm,c,n,f);ferragem(A2)
# 3 FOLHAS CAIDAS: tres folhinhas embutidas na madeira, nas cores da copa
L,Lm=tabuado();A3=fim(L,Lm,Z(),Z(),Z())
FL=["..###","#.#o#","#o#o#","#oo##","####.","#...."]
FL=["...##",".#oo#","#oov#","#ovo#","#voo.","v##.."]
def folhinha(a,cor_,y0,x0,esp):
    t=abrir(P+cor_+'_poplar_leaves.png');px=t[opaco(t)][:,:3];px=px[np.argsort(lch(px[None])[0][0])]
    q=lambda z:px[int(z*(len(px)-1))];m=Z()
    for j,r in enumerate(FL):
        for i,ch in enumerate(r[::-1] if esp else r):
            if ch=='.':continue
            y,x=y0+j,x0+i;m[y,x]=True
            a[y,x,:3]=q({'#':.35,'o':.72+.08*((i+j)%3),'v':.05}[ch])
    return m
m=Z()
for a in(('red',1,1,False),('orange',2,10,True),('yellow',7,5,False)): m|=folhinha(A3,*a)
s=np.roll(m,1,0)&~m;A3[s,:3]*=.88;ferragem(A3)
AL=[A1,A2,A3]
def cena(a,aberto,e=6):                 # chao de choupo com o alcapao em cima, fechado ou de pe
    W=Image.new('RGB',(330,330),(150,190,230));D=ImageDraw.Draw(W);pr=lambda x,y,z:(165+(x-z)*.866*16*e,150+(x+z)*.5*16*e-y*16*e)
    def face(t,o,u,v,k,w=16,h=16):                  # t: textura; o origem; u,v vetores por bloco
        for j in range(h):
            for i in range(w):
                q=t[j,i]
                if q[3]<9: continue
                pt=[pr(*[o[d]+u[d]*A/16+v[d]*B/16 for d in range(3)]) for A,B in((i,j),(i+1,j),(i+1,j+1),(i,j+1))]
                D.polygon(pt,fill=tuple(int(c*k) for c in q[:3]))
    t=S['t']
    for x in(-1,0,1):
        for z in(-1,0,1): face(t,(x,0,z),(1,0,0),(0,0,1),1)
    for i in(-1,0,1):
        face(t,(i,0,2),(1,0,0),(0,-1,0),.8);face(t,(2,0,i+1),(0,0,-1),(0,-1,0),.62)
    esc=np.full((16,16,4),255.);esc[...,:3]=(58,66,78);face(esc,(0,0,0),(1,0,0),(0,0,1),1)
    h=3/16;b3=a[13:16]
    if aberto:                                      # de pe no lado do fundo, dobradica no chao
        face(a,(0,0,0),(1,0,0),(0,1,0),.6);face(a,(0,0,h),(1,0,0),(0,1,0),.86)
        face(np.rot90(b3),(1,1,h),(0,0,-1),(0,-1,0),.66,3,16);face(b3,(0,1,0),(1,0,0),(0,0,1),1,16,3)
    else:
        face(a,(0,h,0),(1,0,0),(0,0,1),1);face(b3,(0,h,1),(1,0,0),(0,-1,0),.8,16,3);face(b3,(1,h,1),(0,0,-1),(0,-1,0),.62,16,3)
    return W
if __name__=='__main__':
    folhas=[abrir(P+c+'_poplar_leaves.png') for c in('red','orange','yellow')]
    for i,a in enumerate(AL): _img(a).save(J+f'alcapao-{i+1}.png')
    W,D=fundo(1120,1370,'Alçapão do choupo: 1, 2 ou 3?','Na casinha, o alçapão por cima da porta e no lugar da janela. Embaixo, no chão: fechado e aberto.')
    N=[('1 · Folha deitada','a folha da porta, na diagonal'),('2 · Claraboia','as nervuras da folha, bem de perto'),('3 · Folhas caídas','três folhinhas nas cores da copa')]
    for i,a in enumerate(AL):
        X=40+i*360;D.text((X,76),N[i][0],font=ft(22),fill='white');D.text((X,106),N[i][1],font=ft(15),fill='#E3E8DA')
        z=_img(a).resize((320,320),0);W.paste(z,(X,136),z)
        cn=Image.new('RGB',(80,80),(150,190,230))
        for x in range(5): g=_img(folhas[(x+i)%3]);cn.paste(g,(x*16,0),g)
        for y in(1,2,3,4):
            for x in range(5): cn.paste(_img(casca if x in(0,4) else S['t']).convert('RGB'),(x*16,y*16))
        cn.paste('#4B5562',(16,48,32,80));z=_img(FN);cn.paste(z,(16,48),z)
        for q in((16,32),(48,48)): cn.paste('#4B5562',(*q,q[0]+16,q[1]+16));z=_img(a);cn.paste(z,q,z)
        W.paste(cn.resize((320,320),0),(X,476))
        for j in(0,1): W.paste(cena(a,j).crop((5,40,325,290)),(X,816+j*256))
        q=a[...,:3];e=np.zeros((16,16),bool)
        for ax in(0,1):
            for z in(1,-1): e|=(q==np.roll(q,z,ax)).all(-1)
        print(i+1,'iguais %.0f%%'%(e[a[...,3]>0].mean()*100))
    W.save(J+'alcapao-rodada1.png')
