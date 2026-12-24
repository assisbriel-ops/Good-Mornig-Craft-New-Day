# Bau duplo de cobre, rodada 1: testar as gavetas. "right" = metade a esquerda de quem olha de frente.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bau3 import *
import bau1; from gm_tools import _f
def tampa():
    t=F(14,30,L=.71).borda(.04,-.05,-.03); t.r(2,2,27,11,.50,m='a'); t.r(2,2,27,2,d=-.05,m='a'); t.r(2,11,27,11,d=.04,m='a'); alca(t,6,10,19,'f'); return t
def forro_d():
    f=F(14,30,L=.60).borda(-.03,-.05,-.04); f.r(2,2,27,11,d=-.05); f.r(2,2,27,2,d=-.05); f.r(2,11,27,11,d=.07); return f
def fundo_d():
    b=F(14,30,L=.70).borda(.04,-.04,-.02); g=np.random.default_rng(3).normal(0,.004,(14,30))
    for y in range(14):
        for x in range(30):
            k=min(x,y,29-x,13-y)
            if k==1: b.L[y,x]-=.05
            if k>=2: b.m[y,x]='g'; b.L[y,x]=.325-.026*(6.5-min(k,6))+(.012 if y>6 else 0)+g[y,x]
    return b
def corpo(w):
    f=F(10,w,L=.67); f.r(0,0,w-1,0,d=-.10); f.r(0,9,w-1,9,d=-.09); f.r(0,1,0,8,d=-.05); f.r(w-1,1,w-1,8,d=-.05); return f
def gaveta(f,x0,y,x1,pux):
    f.r(x0,y,x1,y+2,d=.035); f.r(x0,y,x1,y,d=.04); f.r(x0,y+3,x1,y+3,.52)
    for a,b in pux: f.r(a,y+1,b,y+1,.78,m='f'); f.r(a,y+2,b,y+2,.60,m='f')
def frente(tipo):
    f=corpo(30)
    if tipo==0: painel(f,2,3,27,7)
    if tipo==1:
        for y in(2,6): gaveta(f,2,y,12,[(5,9)]); gaveta(f,17,y,27,[(20,24)])
    if tipo==2:
        for y in(2,6): gaveta(f,2,y,27,[(5,9),(20,24)])
    f.r(14,1,15,3,d=-.06); return f
def metades(tipo):
    r180=lambda q:q[::-1,::-1]; T,B=F(5,30).borda(.06,-.10,-.04).rgb(),frente(tipo).rgb(); TT,BT=F(5,30).borda(.06,-.10,-.04).rgb(),None
    q=corpo(30); painel(q,2,3,27,7); BT=q.rgb(); s=lado_b(); painel(s,2,3,11,7); st,s=lado_t().rgb(),s.rgb()
    for t,b in((T,B),(TT,BT),(st,s)): b[0]=t[-1]
    top,forr,den,fnd=tampa().rgb(),forro_d().rgb(),fundo_d().rgb(),F(14,30,L=.58).borda(-.04,-.04,-.04).rgb()
    k=F(4,2,mat='f',grad=0)
    for j,l in enumerate((.82,.74,.50,.66)): k.L[j]=l
    k=k.rgb(); out={}
    for nome,c in(('right',slice(0,15)),('left',slice(15,30))):
        a=np.zeros((64,64,4)); ct=slice(15,30) if nome=='right' else slice(0,15)      # de tras a ordem inverte
        a[0:14,14:29]=forr[:,c]; a[0:14,29:44]=top[::-1,c]; a[19:33,14:29]=fnd[:,c]; a[19:33,29:44]=den[::-1,c]
        for x in(0,29): a[14:19,x:x+14]=r180(st); a[33:43,x:x+14]=r180(s)
        a[14:19,43:58]=r180(T[:,c]); a[33:43,43:58]=r180(B[:,c]); a[14:19,14:29]=r180(TT[:,ct]); a[33:43,14:29]=r180(BT[:,ct])
        col=k[::-1,0 if nome=='right' else 1]; e=col.copy(); e[:,:3]*=.86
        a[1:5,3]=col; a[1:5,1]=col; a[1:5,0]=e; a[1:5,2]=e; a[0,1]=k[3,0]; a[0,2]=k[0,0]
        out[nome]=np.rint(a)
    return out
def pecas(m,ang):
    q=[]
    for n,x,lx in(('right',1,15),('left',16,16)):
        a=m[n]; b=caixa(a,0,19,(x,0,1),(15,10,14))
        if ang==0: b=[k for k in b if not all(p[1]>=9 for p in k[0])]
        b+=caixa(a,0,0,(x,9,1),(15,5,14),(9,1),ang)+caixa(a,0,0,(lx,7,15),(1,4,1),(9,1),ang)
        q+=[k for k in b if not all(abs(p[0]-16)<1e-6 for p in k[0])]
    return q
def render_d(m,ang,e,W,H,cy,pit=30):
    velho=bau1.caixa; q=pecas(m,ang); q=[([(p[0]-8,p[1],p[2]) for p in P],c,s) for P,c,s in q]
    n=[0]
    def falso(*_,**__): n[0]+=1; return q if n[0]==1 else []
    bau1.caixa=falso
    try: return render({}, 1e-9 if ang==0 else ang, e,W=W,H=H,cy=cy,pit=pit)
    finally: bau1.caixa=velho
def prancha_d(ops,arq,tit):
    CW=560; o=Image.new('RGB',(CW*2+20,60+len(ops)//2*860),(90,110,80)); d=ImageDraw.Draw(o); d.text((24,14),tit,fill='white',font=_f(28))
    for i,(n,m) in enumerate(ops):
        x,y=10+i%2*CW,60+i//2*860; d.text((x+18,y),n,fill='white',font=_f(25))
        o.paste(render_d(m,0,14,CW-10,370,7),(x,y+34)); o.paste(render_d(m,1.75,11,CW-10,440,12.2,38),(x,y+404))
    o.save(arq)
if __name__=='__main__':
    nor={k:abrir(caminho('entity/chest/normal_'+k),False) for k in('left','right')}
    ops=[('atual (baú duplo GM)',nor)]+[(n,metades(i)) for i,n in enumerate(('8. Sem gavetas','9. Quatro gavetas','10. Duas gavetas largas'))]
    for i,(n,m) in enumerate(ops[1:],8):
        for k,a in m.items(): Image.fromarray(a.astype(np.uint8),'RGBA').save(f'{OUT}/copper_{k}-{i}.png')
    prancha_d(ops,f'{OUT}/duplo-rodada1.png','Baú duplo de cobre: teste das gavetas')
