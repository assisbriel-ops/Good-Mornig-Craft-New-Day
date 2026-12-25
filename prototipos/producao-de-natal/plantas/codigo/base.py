"""12 plantas novas (criacao de natal). Uso, na raiz do repo: python3 <pasta>/codigo/plantas.py"""
import sys, math; sys.path.insert(0,'tools')
from gm_tools import *
from gm_tools import _amp, _f
H=lambda s: tuple(int(s[i:i+2],16) for i in (1,3,5))
# do escuro ao claro; fonte de cada rampa ao lado
G =[H(c) for c in ('#4F5A26','#6E782A','#7A8626','#87942A','#929F35','#A4B050')]   # verdes das flores/arbustos/topiaria aprovados
GF=[H(c) for c in ('#4F5A26','#646926','#6F762D','#788031','#7F8635','#8F973F')]   # arbusto_selva aprovado
RE=[H(c) for c in ('#701818','#8B1114','#A52020','#C52E2E','#C64343')]            # ranunculo + la vermelha
OR=[H(c) for c in ('#864719','#BD6C30','#DF8A4C','#EB9A55')]                      # la laranja
AM=[H(c) for c in ('#AB752F','#CE8601','#D89F11','#E0B32A','#FED05E')]            # la amarela + rampa do ouro
AZ=[H(c) for c in ('#2C4885','#4B6CB2','#6B8BD0')]                                # la azul
RO=[H(c) for c in ('#D12C79','#E36F6F','#ED9494','#F5B4B4')]                      # peonia + la rosa
BR=[H(c) for c in ('#BABABA','#D9D3C2','#E9E4DA','#F2EFE9')]                      # la branca + copo-de-leite
MA=[H(c) for c in ('#59340D','#6A4A23','#84531F','#A57037')]                      # la marrom + ginkgo
VI=[H(c) for c in ('#33262F','#423C45','#5F516A','#AC94A6')]                      # enderman, wither, coro, purpur
class T:
    def __init__(s,h=16): s.a=np.zeros((h,16,4)); s.h=h
    def p(s,x,y,c):
        x,y=int(x),int(y)
        if 0<=x<16 and 0<=y<s.h: s.a[y,x]=(*c,255)
    def fio(s,pts,c,w=1):
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
            n=max(abs(x1-x0),abs(y1-y0),1)
            for i in range(int(n)+1):
                for k in range(w): s.p(math.floor(x0+(x1-x0)*i/n+.5)+k,math.floor(y0+(y1-y0)*i/n+.5),(c if not isinstance(c,list) else c[min(k,len(c)-1)]))
    def folha(s,x0,y0,x1,y1,w,r,bx=0,by=0,nerv=None,pico=.45):
        """folha pintada da base a ponta; r=(sombra,meio,luz); a luz vem do alto a esquerda"""
        mx,my=(x0+x1)/2+bx,(y0+y1)/2+by
        P=[((1-t)**2*x0+2*t*(1-t)*mx+t*t*x1,(1-t)**2*y0+2*t*(1-t)*my+t*t*y1,2*(1-t)*(mx-x0)+2*t*(x1-mx),2*(1-t)*(my-y0)+2*t*(y1-my)) for t in np.linspace(0,1,60)]
        for y in range(s.h):
            for x in range(16):
                i=min(range(60),key=lambda i:(P[i][0]-x)**2+(P[i][1]-y)**2); px,py,tx,ty=P[i]; t=i/59
                d=math.hypot(x-px,y-py); e=math.log(.5)/math.log(pico)
                lim=max(.5,w*math.sin(math.pi*min(t,.999)**e)) 
                if d>lim: continue
                n=math.hypot(tx,ty) or 1; nx,ny=-ty/n,tx/n
                if nx+1.6*ny>0: nx,ny=-nx,-ny
                k=(x-px)*nx+(y-py)*ny
                c=r[2] if k>.35 else r[1] if k>-.75 else r[0]
                if nerv is not None and abs(k)<=.5 and .08<t<.85: c=nerv
                s.p(x,y,c)
    def bola(s,cx,cy,rx,ry,r):
        for y in range(s.h):
            for x in range(16):
                u,v=(x-cx)/rx,(y-cy)/ry
                if u*u+v*v<=1: 
                    q=(u*.6+v)/1.17; n=len(r); s.p(x,y,r[max(0,min(n-1,int((1-q)/2*n)))])
    def carimbo(s,x,y,txt,pal):
        for j,l in enumerate(txt.strip('\n').split('\n')):
            for i,ch in enumerate(l):
                if ch in pal: s.p(x+i,y+j,pal[ch])
    def fim(s,seed=0):
        """grao leve em tracos de 2 px, como nas folhagens"""
        rnd=np.random.RandomState(seed); g=rnd.choice([-.007,0,0,.007],(s.h//2,16)).repeat(2,0)
        lab=oklab(s.a); lab[...,0]+=g; o=s.a.copy(); o[...,:3]=np.where(opaco(s.a)[...,None],rgb(lab),0); return o
