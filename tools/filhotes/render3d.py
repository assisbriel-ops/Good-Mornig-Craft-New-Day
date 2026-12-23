"""Mostra um bicho em 3D a partir do molde (caixas: origem, tamanho, uv, pivo+rotacao em X)."""
import numpy as np
from PIL import Image, ImageDraw

def faces(c):
    (x0,y0,z0),(w,h,d),(u,v)=c['o'],c['s'],c['uv']; xt,yt,zt=x0+w,y0+h,z0+d
    P=lambda x,y,z:np.array([x,y,z],float)
    F=[((u+d,v+d),(w,h),P(x0,yt,z0),P(1,0,0),P(0,-1,0),P(0,0,-1)),
       ((u,v+d),(d,h),P(x0,yt,zt),P(0,0,-1),P(0,-1,0),P(-1,0,0)),
       ((u+d+w,v+d),(d,h),P(xt,yt,z0),P(0,0,1),P(0,-1,0),P(1,0,0)),
       ((u+2*d+w,v+d),(w,h),P(xt,yt,zt),P(-1,0,0),P(0,-1,0),P(0,0,1)),
       ((u+d,v),(w,d),P(x0,yt,zt),P(1,0,0),P(0,0,-1),P(0,1,0)),
       ((u+d+w,v),(w,d),P(x0,y0,zt),P(1,0,0),P(0,0,-1),P(0,-1,0))]
    if 'inf' in c:                                     # caixa inflada (camada de pelo)
        k=np.array([x0+w/2,y0+h/2,z0+d/2]); e=1+2*c['inf']/np.array([w,h,d],float); F=[(a,b,(o-k)*e+k,i*e,j*e,n) for a,b,o,i,j,n in F]
    if c.get('esp'):                                   # caixa espelhada (mirror)
        E=np.array([-1,1,1.]); k=np.array([2*x0+w,0,0.]); F=[(a,b,o*E+k,i*E,j*E,n*E) for a,b,o,i,j,n in F]
    return [f for f in F if f[1][0] and f[1][1]]

def render(tex, cubos, yaw=35, pitch=22, e=20, luz=True):
    """yaw 0 = de frente. tex = Image RGBA. Devolve Image RGBA recortada."""
    t=np.asarray(tex.convert('RGBA')); a,b=np.radians(yaw),np.radians(pitch); q=[]
    def tela(p):
        x=p[0]*np.cos(a)-p[2]*np.sin(a); z=p[0]*np.sin(a)+p[2]*np.cos(a)
        return x*e, -(p[1]*np.cos(b)-z*np.sin(b)*-1*-1)*e if False else (-(p[1]*np.cos(b)+z*np.sin(b))*e), z*np.cos(b)-p[1]*np.sin(b)
    for c in cubos:
        def rot(p,vec=False):
            if 'M' in c: return c['M'][:3,:3]@p+(0 if vec else c['M'][:3,3])   # molde em arvore (pintor.arvore)
            for eixo,g,pv in c.get('giros',()):        # varios giros em ordem: (eixo 'x' ou 'z', graus, pivo)
                r=np.radians(g); k=np.array(pv,float)*(0 if vec else 1); s=p-k; C,S=np.cos(r),np.sin(r)
                p=(np.array([s[0],s[1]*C+s[2]*S,-s[1]*S+s[2]*C]) if eixo=='x' else np.array([s[0]*C+s[1]*S,-s[0]*S+s[1]*C,s[2]]))+k
            if 'rotz' in c:                            # giro de lado (orelha do potro), antes do giro em X
                r=np.radians(c['rotz']); k=np.array(c['pvz'],float)*(0 if vec else 1); s=p-k
                p=np.array([s[0]*np.cos(r)+s[1]*np.sin(r),-s[0]*np.sin(r)+s[1]*np.cos(r),s[2]])+k
            if 'rot' not in c: return p
            r=np.radians(c['rot']); k=np.array(c.get('pv',(0,0,0)),float)*(0 if vec else 1); s=p-k
            return np.array([s[0],s[1]*np.cos(r)+s[2]*np.sin(r),-s[1]*np.sin(r)+s[2]*np.cos(r)])+k
        px_fecha=not c.get("aberto",False) and 0 not in c["s"]
        for (u,v),(w,h),o,di,dj,n in faces(c):
            n=rot(n,True); prof=n[0]*np.sin(a)*np.cos(b)+n[2]*np.cos(a)*np.cos(b)-n[1]*np.sin(b)
            if prof>=-1e-6 and px_fecha: continue
            s=(1.0 if n[1]>.5 else .62 if n[1]<-.5 else .90 if abs(n[2])>.5 else .80) if luz else 1
            for j in range(h):
                for i in range(w):
                    if v+j>=t.shape[0] or u+i>=t.shape[1]: continue
                    px=t[v+j,u+i]
                    if px[3]<128: continue
                    k=[tela(rot(o+di*x+dj*y)) for x,y in((i,j),(i+1,j),(i+1,j+1),(i,j+1))]
                    q.append((np.mean([m[2] for m in k]),[(m[0],m[1]) for m in k],tuple(int(x*s) for x in px[:3])+(255,)))
    q.sort(key=lambda m:-m[0]); X=[p for m in q for p in m[1]]
    x0,y0=min(p[0] for p in X),min(p[1] for p in X); x1,y1=max(p[0] for p in X),max(p[1] for p in X)
    im=Image.new('RGBA',(int(x1-x0)+3,int(y1-y0)+3)); d=ImageDraw.Draw(im)
    for _,k,cor in q: d.polygon([(round(p[0]-x0)+1,round(p[1]-y0)+1) for p in k],fill=cor)
    return im

GALINHA_BEBE=[dict(o=(-2,2,-2),s=(4,4,4),uv=(0,0)),dict(o=(-1,3,-3),s=(2,1,1),uv=(10,8)),
 dict(o=(-1.5,0,.5),s=(1,2,0),uv=(0,2)),dict(o=(-1.5,0,-.5),s=(1,0,1),uv=(0,0)),
 dict(o=(.5,0,.5),s=(1,2,0),uv=(2,2)),dict(o=(.5,0,-.5),s=(1,0,1),uv=(0,1)),
 dict(o=(-3,4,-1),s=(1,0,2),uv=(4,8)),dict(o=(2,4,-1),s=(1,0,2),uv=(6,8))]
GALINHA=[dict(o=(-3,4,-3),s=(6,8,6),uv=(0,9),rot=90,pv=(0,8,0)),dict(o=(-2,9,-6),s=(4,6,3),uv=(0,0)),
 dict(o=(-1,9,-7),s=(2,2,2),uv=(14,4)),dict(o=(-2,11,-8),s=(4,2,2),uv=(14,0)),
 dict(o=(-3,0,-2),s=(3,5,3),uv=(26,0),aberto=True),dict(o=(0,0,-2),s=(3,5,3),uv=(26,0),aberto=True),
 dict(o=(-4,7,-3),s=(1,4,6),uv=(24,13)),dict(o=(3,7,-3),s=(1,4,6),uv=(24,13))]
GALINHA_FRIA=[dict(o=(-3,12,5),s=(6,8,6),uv=(0,9),rot=90,pv=(0,8,8)),dict(o=(0,10,7),s=(0,3,5),uv=(38,9),rot=90,pv=(0,8,8)),
 dict(o=(-3,13,-6.015),s=(6,3,4),uv=(44,0))]+GALINHA[1:]

VACA=[dict(o=(-6,11,-5),s=(12,18,10),uv=(18,4),rot=90,pv=(0,19,2)),dict(o=(-4,16,-14),s=(8,8,6),uv=(0,0)),
 dict(o=(-3,16,-15),s=(6,3,1),uv=(1,33)),dict(o=(-5,22,-12),s=(1,3,1),uv=(22,0)),dict(o=(4,22,-12),s=(1,3,1),uv=(22,0)),
 dict(o=(-6,0,5),s=(4,12,4),uv=(0,16)),dict(o=(2,0,5),s=(4,12,4),uv=(0,16),esp=1),
 dict(o=(-6,0,-7),s=(4,12,4),uv=(0,16)),dict(o=(2,0,-7),s=(4,12,4),uv=(0,16),esp=1)]
BEZERRO=[dict(n='corpo',o=(-4,6,-6),s=(8,6,12),uv=(0,0)),dict(n='cabeca',o=(-3,9,-10),s=(6,6,5),uv=(0,18)),
 dict(n='orelha',o=(3,14,-9),s=(1,2,1),uv=(8,29)),dict(n='orelha',o=(-4,14,-9),s=(1,2,1),uv=(4,29),esp=1),
 dict(n='focinho',o=(-2,9,-11),s=(4,3,1),uv=(12,29)),
 dict(n='perna',o=(-3.975,0,2),s=(3,6,3),uv=(22,27)),dict(n='perna',o=(.975,0,2),s=(3,6,3),uv=(34,27)),
 dict(n='perna',o=(-3.975,0,-5),s=(3,6,3),uv=(22,18)),dict(n='perna',o=(.975,0,-5),s=(3,6,3),uv=(34,18))]
_t=dict(rot=90,pv=(0,18,20))
VACA_CALOR=[dict(o=(-6,29,14),s=(12,18,10),uv=(18,4),**_t),dict(o=(-4,16,-15),s=(8,8,6),uv=(0,0)),dict(o=(-3,16,-16),s=(6,3,1),uv=(1,33)),
 dict(o=(-8,21,-14),s=(4,2,2),uv=(27,0)),dict(o=(-8,23,-14),s=(2,2,2),uv=(39,0)),
 dict(o=(4,21,-14),s=(4,2,2),uv=(27,0),esp=1),dict(o=(6,23,-14),s=(2,2,2),uv=(39,0),esp=1),
 dict(o=(-6,0,4),s=(4,12,4),uv=(0,16)),dict(o=(2,0,4),s=(4,12,4),uv=(0,16),esp=1),
 dict(o=(-6,0,-8),s=(4,12,4),uv=(0,16)),dict(o=(2,0,-8),s=(4,12,4),uv=(0,16),esp=1)]

_c=lambda **k: dict(rot=90,**k)
VACA_FRIO=[dict(o=(-6,29,14),s=(12,18,10),uv=(18,4),**_t),dict(o=(-6,29,14),s=(12,18,10),uv=(20,32),inf=.5,**_t),
 dict(o=(-4,16,-15),s=(8,8,6),uv=(0,0)),dict(o=(-3,16,-16),s=(6,3,1),uv=(9,33)),
 _c(o=(-6,21,-13),s=(2,6,2),uv=(0,32),pv=(-4.5,22.5,-12.5),esp=1),_c(o=(4,19.5,-14.5),s=(2,6,2),uv=(0,32),pv=(5.5,22.5,-14))]+VACA_CALOR[-4:]
_q=dict(rot=90,pv=(0,10,0))
PORCO=[dict(o=(-5,2,-4),s=(10,16,8),uv=(28,8),**_q),dict(o=(-5,2,-4),s=(10,16,8),uv=(28,32),inf=.5,**_q),
 dict(o=(-4,8,-14),s=(8,8,8),uv=(0,0)),dict(o=(-2,9,-15),s=(4,3,1),uv=(16,16)),
 dict(o=(-5,0,5),s=(4,6,4),uv=(0,16)),dict(o=(1,0,5),s=(4,6,4),uv=(0,16),esp=1),
 dict(o=(-5,0,-7),s=(4,6,4),uv=(0,16)),dict(o=(1,0,-7),s=(4,6,4),uv=(0,16),esp=1)]
PORQUINHO=[dict(n='corpo',o=(-3.5,2,-4),s=(7,6,9),uv=(0,0)),dict(n='cabeca',o=(-3.51,4,-7),s=(7,6,6),uv=(0,15)),
 dict(n='focinho',o=(-1.5,5,-8),s=(3,2,1),uv=(6,27)),
 dict(n='perna',o=(-3.475,0,3),s=(2,2,2),uv=(23,4)),dict(n='perna',o=(1.475,0,3),s=(2,2,2),uv=(0,4)),
 dict(n='perna',o=(1.475,0,-4),s=(2,2,2),uv=(0,0)),dict(n='perna',o=(-3.475,0,-4),s=(2,2,2),uv=(23,0))]
_o=dict(rot=90,pv=(0,19,2))
OVELHA=[dict(o=(-4,13,-5),s=(8,16,6),uv=(28,8),**_o),dict(o=(-4,13,-5),s=(8,16,6),uv=(28,40),inf=1.75,**_o),
 dict(o=(-3,16,-14),s=(6,6,8),uv=(0,0)),dict(o=(-3,16,-12),s=(6,6,6),uv=(0,32),inf=.6)]+[
 dict(o=(x,0,z),s=(4,12,4),uv=(0,16)) for x in(-5,1) for z in(5,-7)]+[dict(o=(x,6,z),s=(4,6,4),uv=(0,48),inf=.5) for x in(-5,1) for z in(5,-7)]   # la na metade de baixo da imagem 64x64
CORDEIRO=[dict(n='corpo',o=(-3,5,-4),s=(6,4,9),uv=(0,10)),dict(n='cabeca',o=(-2.5,8,-6),s=(5,5,5),uv=(0,0)),
 dict(n='perna',o=(-2.975,0,2),s=(2,5,2),uv=(0,23)),dict(n='perna',o=(.975,0,2),s=(2,5,2),uv=(24,12)),
 dict(n='perna',o=(-2.975,0,-3),s=(2,5,2),uv=(8,23)),dict(n='perna',o=(.975,0,-3),s=(2,5,2),uv=(24,5))]

# cachorro (medidas do jogo Java 26.1; rabo do filhote: a ponta fica no alto da textura)
_l=lambda x,z,**k:dict(o=(x,0,z),s=(2,8,2),uv=(0,18),**k)
LOBO=[dict(o=(-3,3,-1),s=(6,9,6),uv=(18,14),rot=90,pv=(0,10,2)),dict(o=(-4,7,-6),s=(8,6,7),uv=(21,0),rot=90,pv=(-1,10,-3)),
 dict(o=(-3,7.5,-9),s=(6,6,4),uv=(0,0)),dict(o=(-3,13.5,-7),s=(2,2,1),uv=(16,14)),dict(o=(1,13.5,-7),s=(2,2,1),uv=(16,14)),
 dict(o=(-1.5,7.5,-12),s=(3,3,4),uv=(0,10)),_l(-2.5,6),_l(.5,6,esp=1),_l(-2.5,-5),_l(.5,-5,esp=1),
 dict(o=(-1,4,7),s=(2,8,2),uv=(9,18),rot=70,pv=(0,12,8))]
LOBINHO=[dict(n='corpo',o=(-3,3,-4),s=(6,4,8),uv=(0,0)),dict(n='cabeca',o=(-2.99,4,-7),s=(6,5,5),uv=(0,12)),
 dict(n='focinho',o=(-1.5,3.99,-9),s=(3,2,2),uv=(17,12)),
 dict(n='orelha',o=(-3,9,-5),s=(2,2,1),uv=(0,5)),dict(n='orelha',o=(1,9,-5),s=(2,2,1),uv=(20,5)),
 dict(n='perna',o=(-2.5,0,2),s=(2,3,2),uv=(0,22)),dict(n='perna',o=(.5,0,2),s=(2,3,2),uv=(8,22)),
 dict(n='perna',o=(-2.5,0,-4),s=(2,3,2),uv=(0,0)),dict(n='perna',o=(.5,0,-4),s=(2,3,2),uv=(20,0)),
 dict(n='rabo',o=(-1,5.3,2.2),s=(2,6,2),uv=(22,16),rot=248,pv=(0,5.6,3.2))]

# gato (medidas do jogo Java 26.1; no rabo do filhote a ponta fica no alto da textura)
GATO=[dict(n='corpo',o=(-2,-7,-18),s=(4,16,6),uv=(20,0),rot=90,pv=(0,12,-10)),dict(n='cabeca',o=(-2.5,7,-12),s=(5,4,5),uv=(0,0)),
 dict(n='focinho',o=(-1.5,7,-13),s=(3,2,2),uv=(0,24)),dict(n='orelha',o=(-2,11,-9),s=(1,1,2),uv=(0,10)),dict(n='orelha',o=(1,11,-9),s=(1,1,2),uv=(6,10)),
 dict(n='tras',o=(-2.1,0,6),s=(2,6,2),uv=(8,13)),dict(n='tras',o=(.1,0,6),s=(2,6,2),uv=(8,13)),
 dict(n='frente',o=(-2.1,0,-5),s=(2,10,2),uv=(40,0)),dict(n='frente',o=(.1,0,-5),s=(2,10,2),uv=(40,0)),
 dict(n='rabo',o=(-.5,1,8),s=(1,8,1),uv=(0,15),rot=51.6,pv=(0,9,8)),dict(n='rabo2',o=(-.5,-4,14),s=(1,8,1),uv=(4,15),rot=99,pv=(0,4,14))]
GATINHO=[dict(n='corpo',o=(-2,2,-3),s=(4,3,7),uv=(0,8)),dict(n='cabeca',o=(-2.5,3,-6),s=(5,4,4),uv=(0,0)),
 dict(n='focinho',o=(-1.5,2.99,-7),s=(3,2,1),uv=(18,3)),dict(n='orelha',o=(-2,7,-4),s=(1,1,2),uv=(18,0)),dict(n='orelha',o=(1,7,-4),s=(1,1,2),uv=(24,0)),
 dict(n='perna',o=(-1.5,0,-2.5),s=(1,2,2),uv=(12,18)),dict(n='perna',o=(.5,0,-2.5),s=(1,2,2),uv=(18,18)),
 dict(n='perna',o=(-1.5,0,1.5),s=(1,2,2),uv=(12,22)),dict(n='perna',o=(.5,0,1.5),s=(1,2,2),uv=(18,22)),
 dict(n='rabo',o=(-.5,4,4),s=(1,1,5),uv=(0,18),rot=-32.5,pv=(0,4.893,3.915))]


# cavalo (medidas do jogo Java 26.1; o adulto aparece no jogo 10% maior que o molde; no filhote a crina e pintada no pescoco)
_h=dict(rot=30,pv=(0,20,-12)); _hb=dict(rot=30,pv=(0,14,-6))
CAVALO=[dict(n='corpo',o=(-5,11,-12),s=(10,10,22),uv=(0,32)),dict(n='pescoco',o=(-2.05,14,-14),s=(4,12,7),uv=(0,35),**_h),
 dict(n='cabeca',o=(-3,26,-14),s=(6,5,7),uv=(0,13),**_h),dict(n='crina',o=(-1,15,-6.99),s=(2,16,2),uv=(56,36),**_h),
 dict(n='focinho',o=(-2,26,-19),s=(4,5,5),uv=(0,25),**_h),dict(n='orelha',o=(.55,30,-8),s=(2,3,1),uv=(19,16),**_h),dict(n='orelha',o=(-2.55,30,-8),s=(2,3,1),uv=(19,16),**_h),
 dict(n='perna',o=(1,0,6),s=(4,11,4),uv=(48,21),esp=1),dict(n='perna',o=(-5,0,6),s=(4,11,4),uv=(48,21)),
 dict(n='perna',o=(1,0,-11.9),s=(4,11,4),uv=(48,21),esp=1),dict(n='perna',o=(-5,0,-11.9),s=(4,11,4),uv=(48,21)),
 dict(n='rabo',o=(-1.5,4,7),s=(3,14,4),uv=(42,36),rot=30,pv=(0,18,7))]
POTRO=[dict(n='corpo',o=(-4,8,-7),s=(8,7,14),uv=(0,13)),dict(n='pescoco',o=(-2,12,-8),s=(4,8,4),uv=(30,0),**_hb),
 dict(n='cabeca',o=(-3,20,-13),s=(6,4,9),uv=(0,0),**_hb),
 dict(n='orelha',o=(1,23.8,-5.15),s=(2,3,1),uv=(0,4),rotz=15,pvz=(2,24.3,-4.35),**_hb),dict(n='orelha',o=(-3,23.8,-5.15),s=(2,3,1),uv=(0,0),rotz=-15,pvz=(-2,24.3,-4.65),**_hb),
 dict(n='perna',o=(.9,0,3.9),s=(3,9,3),uv=(12,46)),dict(n='perna',o=(-3.9,0,3.9),s=(3,9,3),uv=(0,46)),
 dict(n='perna',o=(.9,0,-6.9),s=(3,9,3),uv=(12,34)),dict(n='perna',o=(-3.9,0,-6.9),s=(3,9,3),uv=(0,34)),
 dict(n='rabo',o=(-1.5,11,6),s=(3,3,8),uv=(24,34),rot=-60,pv=(0,12.5,7))]

# burro e mula (Java 26.1). Adulto: molde do cavalo com orelhas compridas; no jogo o burro sai a 87% e a mula a 92%
def _oa(x,g): return dict(n='orelha',o=(x-1,30,-8),s=(2,7,1),uv=(0,12),giros=[('x',15,(x,30,-8)),('z',g,(x,30,-8)),('x',30,(0,20,-12))])
BURRO=[c for c in CAVALO if c['n']!='orelha']+[_oa(1.25,15),_oa(-1.25,-15)]
_bn=dict(rot=22.5,pv=(0,13,-5)); _bc=dict(rot=22.5,pv=(0,19,-7))
BURRINHO=[dict(n='corpo',o=(-4,7,-7),s=(8,6,14),uv=(0,13)),dict(n='pescoco',o=(-2,11,-8),s=(4,8,4),uv=(30,9),**_bn),
 dict(n='cabeca',o=(-3,18.6,-15.4),s=(6,4,9),uv=(0,0),**_bc),
 dict(n='orelha',o=(1,21,-9.3),s=(2,7,1),uv=(0,0),giros=[('x',27.5,(3,21.5,-9)),('z',27.5,(3,21.5,-9))]),
 dict(n='orelha',o=(-3,21,-9.3),s=(2,7,1),uv=(22,0),esp=1,giros=[('x',27.5,(-1,21.5,-9)),('z',-27.5,(-1,21.5,-9))]),
 dict(n='perna',o=(.75,0,3.75),s=(3,8,3),uv=(12,44)),dict(n='perna',o=(-3.9,0,3.9),s=(3,8,3),uv=(0,44)),
 dict(n='perna',o=(.9,0,-6.8),s=(3,8,3),uv=(12,33)),dict(n='perna',o=(-3.9,0,-6.9),s=(3,8,3),uv=(0,33)),
 dict(n='rabo',o=(-1.5,9.5,6),s=(3,3,8),uv=(24,33),rot=-57.5,pv=(0,11.5,6.5))]

# lhama (Java 26.1). A textura do adulto tem 128x64; o rabinho e pintado na parte de tras do corpo
_ll=lambda x,z:dict(n='perna',o=(x,0,z),s=(4,14,4),uv=(29,29))
LHAMA=[dict(n='corpo',o=(-6,11,-5),s=(12,18,10),uv=(29,0),rot=90,pv=(0,19,2)),dict(n='pescoco',o=(-4,15,-12),s=(8,18,6),uv=(0,14)),
 dict(n='cabeca',o=(-2,27,-16),s=(4,4,9),uv=(0,0)),dict(n='orelha',o=(-4,33,-10),s=(3,3,2),uv=(17,0)),dict(n='orelha',o=(1,33,-10),s=(3,3,2),uv=(17,0)),
 _ll(-5.5,4),_ll(1.5,4),_ll(-5.5,-7),_ll(1.5,-7)]
LHAMINHA=[dict(n='corpo',o=(-4,7,-6),s=(8,6,13),uv=(0,15)),dict(n='pescoco',o=(-3,10,-8),s=(6,11,4),uv=(0,0)),
 dict(n='focinho',o=(-1.5,16,-11),s=(3,3,3),uv=(0,15)),dict(n='orelha',o=(.5,21,-7),s=(2,2,2),uv=(20,4)),dict(n='orelha',o=(-2.5,21,-7),s=(2,2,2),uv=(20,0)),
 dict(n='perna',o=(-3.9,0,3),s=(3,8,3),uv=(0,45)),dict(n='perna',o=(.9,0,3),s=(3,8,3),uv=(12,45)),
 dict(n='perna',o=(-3.9,0,-5),s=(3,8,3),uv=(0,34)),dict(n='perna',o=(.9,0,-5),s=(3,8,3),uv=(12,34))]
