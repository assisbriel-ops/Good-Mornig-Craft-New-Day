# Oxidacao do bau de cobre (simples e duplo). So o cobre muda; ferro, tapete e fundo ficam.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from duplo1 import *
from gm_tools import _f
def refs(s):
    g=abrir(caminho('block/'+s+'copper_grate')); b=abrir(caminho('block/'+(s+'copper' if s else 'copper_block')))
    return oklab(np.concatenate([g[opaco(g)][:,:3],b.reshape(-1,4)[:,:3]]))
def curva(l,n=12):   # rampa macia por quantil, so com cores do bloco e da grelha GM do estagio
    l=l[np.argsort(l[:,0])]; return np.array([np.median(x,0) for x in np.array_split(l,n)])
R0,RE_,RO_=curva(refs('')),curva(refs('exposed_')),curva(refs('oxidized_')); w_=refs('weathered_'); CW,VW=curva(w_[w_[:,1]>.01]),curva(w_[w_[:,1]<-.01])
def leva(Rp,L):
    q=np.interp(L,R0[:,0],np.linspace(0,1,12)); t=np.linspace(0,1,12); o=np.stack([np.interp(q,t,Rp[:,k]) for k in range(3)],-1)
    return o
def cobre(a): l=oklab(a[...,:3]); return (a[...,3]>0)&(l[...,1]>.045)&(l[...,0]>.38)
def posicoes(simples):   # textura -> posicao 3D de cada pixel
    e=np.zeros((64,64,4)); e[...,3]=255; e[...,0]=np.arange(64); e[...,1]=np.arange(64)[:,None]
    pcs={'s':[(0,19,(1,0,1),(14,10,14)),(0,0,(1,9,1),(14,5,14))]} if simples else {'right':[(0,19,(1,0,1),(15,10,14)),(0,0,(1,9,1),(15,5,14))],'left':[(0,19,(16,0,1),(15,10,14)),(0,0,(16,9,1),(15,5,14))]}
    out={}
    for n,cs in pcs.items():
        P=np.full((64,64,3),np.nan)
        for c in cs:
            for p,uv,_ in caixa(e,*c): P[int(uv[1]),int(uv[0])]=np.mean(p,0)
        out[n]=P
    return out
def manchas(P,larg,seed=11):   # bolotas redondas, contornam as quinas
    r=np.random.default_rng(seed); m=np.zeros(P.shape[:2],bool); luz=np.zeros(P.shape[:2]); pts=[]
    while len(pts)<(17 if larg==14 else 32):
        c=np.array([r.uniform(1,1+larg),r.uniform(0,14),r.uniform(1,15)]); f=r.integers(5)
        if f==0:c[0]=1
        if f==1:c[0]=1+larg
        if f==2:c[2]=15
        if f==3:c[2]=1
        if f==4:c[1]=14
        if all(np.linalg.norm(c-q)>4.6 for q,_ in pts): pts.append((c,r.uniform(1.5,2.5)))
        else: 
            if r.random()<.002: break
    for c,R_ in pts:
        d=P-c; k=np.linalg.norm(d,axis=-1)<R_; m|=k; luz[k]=np.clip((d[...,1]-d[...,0]*.6)/R_*.045,-.05,.05)[k]
    return m,luz
def escorrido(P,larg):   # nasce na emenda da tampa e na borda e escorre; pe do bau verde
    r=np.random.default_rng(5); per=np.where(np.abs(P[...,2]-15)<.01,P[...,0],np.where(np.abs(P[...,2]-1)<.01,60+P[...,0],np.where(P[...,0]<1.01,90+P[...,2],120+P[...,2]))); per=np.nan_to_num(per).astype(int)
    base=r.integers(0,5,200); base=np.where(r.random(200)<.45,base,0); cai=np.maximum(base,np.roll(base,1)-1); pe=r.integers(1,3,200); tp=r.integers(0,3,200)*(r.random(200)<.6)
    y=np.nan_to_num(P[...,1]); vert=(np.abs(y-14)>.01)&(np.abs(y)>.01)&(np.abs(y-9)>.01)&(np.abs(y-10)>.01)
    m=vert&(((y<9)&(9-y<cai[per]))|(y<pe[per])|((y>10)&(14-y<tp[per])))
    m|=(np.abs(y-14)<.01)&((np.minimum(np.minimum(P[...,0]-1,1+larg-P[...,0]),np.minimum(P[...,2]-1,15-P[...,2]))<1)&(tp[np.nan_to_num(P[...,0]*3+P[...,2]*5).astype(int)%200]>0))
    return m,np.where(m,-.0,0.)
def pinta(a,est,P=None,larg=14,modo=None):
    M=cobre(a); L=oklab(a[...,:3])[...,0]; o=a.copy()
    if est!='w': l=leva({'e':RE_,'o':RO_}[est],L)
    else:
        l=leva(CW,L); m,luz=modo(P,larg); m&=M; v=leva(VW,L+luz); l[m]=v[m]
    o[M,:3]=rgb(l[M]); return np.rint(o)
T=sys.argv[1]+'/proximas/1.21.9/assets/minecraft/textures/entity/chest/copper'
def estagio(est,modo=None):
    s=abrir(T+'.png',False); d={k:abrir(f'{T}_{k}.png',False) for k in('left','right')}; ps,pd=posicoes(True),posicoes(False)
    return pinta(s,est,ps['s'],14,modo),{k:pinta(d[k],est,pd[k],30,modo) for k in d}
def prancha_o(ops,arq,tit):
    CW=[330,470]; H=325; o=Image.new('RGB',(170+sum(CW),60+len(ops)*H),(90,110,80)); d=ImageDraw.Draw(o); d.text((24,14),tit,fill='white',font=_f(27))
    for i,(n,(s,m)) in enumerate(ops):
        y=60+i*H; d.multiline_text((20,y+110),n,fill='white',font=_f(23)); o.paste(render(s,0,12.5,W=CW[0],H=H),(170,y)); o.paste(render_d(m,0,11.5,CW[1],H,7),(170+CW[0],y))
    o.save(arq)
if __name__=='__main__':
    novo=(abrir(T+'.png',False),{k:abrir(f'{T}_{k}.png',False) for k in('left','right')})
    ops=[('atual\n(novo)',novo),('Exposto',estagio('e')),('11.\nDesgastado\nmanchas',estagio('w',manchas)),('12.\nDesgastado\nescorrido',estagio('w',escorrido)),('Oxidado',estagio('o'))]
    for n,(s,m) in zip(('exposed','weathered-11','weathered-12','oxidized'),ops[1:]) if False else zip(('exposed','weathered-11','weathered-12','oxidized'),[x[1] for x in ops[1:]]):
        for k,a in {'':s,'_left':m['left'],'_right':m['right']}.items(): Image.fromarray(a.astype(np.uint8),'RGBA').save(f'{OUT}/ox-{n}{k}.png')
    prancha_o(ops,f'{OUT}/oxidado-rodada1.png','Baú de cobre envelhecendo: simples e duplo')
