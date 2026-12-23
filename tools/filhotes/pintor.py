"""Pintor dos filhotes da floresta: cada face tem nome e e desenhada em letras.
Lados sao escritos da FRENTE para TRAS (o pintor espelha). Topo e barriga: a 1a linha e a de TRAS."""
import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']; sys.dont_write_bytecode=True
from gm_tools import *; from render3d import *
_p=lambda n,x,z,u,v:dict(n=n,o=(x,0,z),s=(2,2,2),uv=(u,v))
RAPOSA=[dict(n='cabeca',o=(-4,3.5,-8),s=(8,6,6),uv=(1,5)),dict(n='orelha',o=(-4,9.5,-7),s=(2,2,1),uv=(8,1)),dict(n='orelha',o=(2,9.5,-7),s=(2,2,1),uv=(15,1)),
 dict(n='focinho',o=(-2,3.49,-11),s=(4,2,3),uv=(6,18)),dict(n='corpo',o=(-3,-7,-9.5),s=(6,11,6),uv=(24,15),rot=90,pv=(0,8,-6)),
 dict(n='perna',o=(-3,0,6),s=(2,6,2),uv=(13,24)),dict(n='perna',o=(1,0,6),s=(2,6,2),uv=(4,24)),
 dict(n='perna',o=(-3,0,-1),s=(2,6,2),uv=(13,24)),dict(n='perna',o=(1,0,-1),s=(2,6,2),uv=(4,24)),
 dict(n='rabo',o=(-2,-16,-8),s=(4,9,5),uv=(30,0),rot=90,pv=(0,8,-6))]
RAPOSINHA=[dict(n='cabeca',o=(-3,3,-5),s=(6,5,5),uv=(0,0)),dict(n='focinho',o=(-1,3,-7),s=(2,2,2),uv=(18,20)),
 dict(n='orelha1',o=(-3,8,-4),s=(2,2,1),uv=(22,8)),dict(n='orelha2',o=(1,8,-4),s=(2,2,1),uv=(22,11)),
 _p('perna1',-2.5,3,22,4),_p('perna2',.5,3,22,0),_p('perna1',-2.5,-1,22,4),_p('perna2',.5,-1,22,0),
 dict(n='corpo',o=(-2.5,2,-1),s=(5,4,6),uv=(0,10)),dict(n='rabo',o=(-1.5,2.98,4),s=(3,3,6),uv=(0,20))]
FACES=('frente','dir','esq','tras','cima','baixo')
def nomes(c):                                           # nomes das faces que existem (peca chata nao tem todas)
    w,h,d=c['s']; return [n for n,(a,b) in zip(FACES,((w,h),(d,h),(d,h),(w,h),(w,d),(w,d))) if a and b]
def pintar(molde,arte,fam,tam=(32,32),seed=5,ruido=.009):
    """arte[nome][face]=linhas (ou linhas,luz por linha). fam[letra]=(cores GM, claridade)."""
    t=np.zeros((*tam,4)); R=np.random.default_rng(seed); ja=set()
    lab={k:oklab(c)[:,0] for k,(c,_) in fam.items()}
    for c in molde:
        if c['n'] in ja: continue
        ja.add(c['n'])
        for nf,((u,v),(w,h),*_) in zip(nomes(c),faces(c)):
            a=arte[c['n']]; a=a.get(nf,a.get('dir') if nf=='esq' else None); luz=(0,)
            if isinstance(a,tuple): a,luz=a
            assert len(a)==h and all(len(s)==w for s in a),(c['n'],nf,(w,h),a)
            for j,s in enumerate(a):
                for i,k in enumerate(s[::-1] if nf=='dir' else s):
                    if k=='.': continue                 # ponto = vazio
                    px,L=fam[k]; alvo=L+luz[min(j,len(luz)-1)]+R.normal(0,ruido); y,x=v+j,u+i
                    o=np.argsort(abs(lab[k]-alvo))[:6]; viz=[t[y,x-1,:3] if i else None,t[y-1,x,:3] if j else None]
                    b=[q for q in o if not any(z is not None and (px[q]==z).all() for z in viz)] or list(o)
                    t[y,x]=[*px[R.choice(b[:4])],255]
    return t
def prancha(ops,linhas,saida,adulto,mA,mF,ea=14,ef=26,fundo=((136,158,104),(122,143,92)),antigo=None):
    """linhas=[(raca,a,b)]; ops[n]=(Image,texto)."""
    F=lambda t:ImageFont.truetype(FONTE,t); W=1500; o=Image.new('RGB',(W,620*len(linhas)),fundo[0]); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for l,(r,a,b) in enumerate(linhas):
        y0=l*620; d.rectangle((0,y0,W,y0+620),fill=fundo[l%2]); d.text((20,y0+28),'o adulto no molde novo' if antigo else 'o adulto, já na GM',font=F(24),fill='white')
        cola(render(adulto(r),mA,38,20,ea),200,y0+400)
        if antigo:
            cola(render(antigo[0](r),antigo[1],38,20,ea*.55),105,y0+565); cola(render(adulto(r),mA,215,28,ea*.6),285,y0+565)
            for x,tx in((105,'como é hoje'),(285,'de costas')): d.text((x,y0+585),tx,font=F(18),fill='white',anchor='mm')
        else: cola(render(adulto(r),mA,0,14,ea*.7),200,y0+590)
        for n,cx in((a,650),(b,1210)):
            im,tx=ops[n]; d.text((cx-230,y0+12),str(n),font=F(44),fill='white'); d.text((cx-(170 if n<10 else 155),y0+28),tx,font=F(24),fill='white')
            cola(render(im,mF,38,20,ef),cx,y0+390)
            for dx,y in zip((-235,-110,65,215),(0,-90,90,215)): cola(render(im,mF,y,14 if y!=215 else 28,ef*.35),cx+dx,y0+590)
    o.save(saida)
def arvore(partes):
    """Molde igual ao do jogo, com pecas dentro de pecas. partes=[(nome,pai,(x,y,z),(rx,ry,rz),[(uv,origem,tamanho)])], medidas do Java."""
    S=np.diag([1,-1,1,1.]); mats={None:np.eye(4)}; out=[]
    for nome,pai,(x,y,z),(a,b,g),cx in partes:
        ca,sa,cb,sb,cg,sg=np.cos(a),np.sin(a),np.cos(b),np.sin(b),np.cos(g),np.sin(g)
        X=np.array([[1,0,0],[0,ca,-sa],[0,sa,ca]]); Y=np.array([[cb,0,sb],[0,1,0],[-sb,0,cb]]); Z=np.array([[cg,-sg,0],[sg,cg,0],[0,0,1]])
        T=np.eye(4); T[:3,:3]=Z@Y@X; T[:3,3]=x,y,z; mats[nome]=mats[pai]@T
        M=S@mats[nome]@S; M[1,3]+=24
        out+=[dict(n=nome,o=(o[0],-(o[1]+s[1]),o[2]),s=s,uv=uv,M=M) for uv,o,s in cx]
    return out

def recorta(origem,molde_o,destino,mapa,tam,seed=2):
    """Leva o pelo do adulto para outro molde, face por face, sem repetir pixel quando estica. mapa: {peca nova: peca velha}."""
    t=np.zeros((*tam,4)); R=np.random.default_rng(seed); po={}; pal=np.unique(origem[opaco(origem)][:,:3],axis=0); lp=oklab(pal)
    for c in molde_o: po.setdefault(c['n'],c)
    for c in {d['n']:d for d in destino}.values():
        for nf,((u,v),(w,h),*_),((a,b),(ww,hh),*_) in zip(FACES,faces(c),faces(po[mapa[c['n']]])):
            ix=lambda n,m:np.arange(n) if n==m else np.minimum(((np.arange(n)+.5)*m/n).astype(int),m-1)
            X,Y=ix(w,ww),ix(h,hh)
            for j in range(h):
                for i in range(w):
                    p=origem[b+Y[j],a+X[i],:3]; rep=(i and X[i]==X[i-1]) or (j and Y[j]==Y[j-1])
                    if rep:
                        o=np.argsort(np.linalg.norm(lp-oklab(p),axis=1))[:5]; viz=[t[v+j,u+i-1,:3] if i else p,t[v+j-1,u+i,:3] if j else p]
                        o=[q for q in o if not any((pal[q]==z).all() for z in viz)]; p=pal[R.choice(o)] if o else p
                    t[v+j,u+i]=[*p,255]
    return t
def mescla(t,molde,arte,alvo,seed=4):
    """Pinta por cima em degrade: arte[peca][face]=linhas de 0 (fica) a 9 (cor nova inteira). alvo = cores da GM. Lados da frente para tras."""
    t=t.copy(); R=np.random.default_rng(seed); alvo=np.asarray(alvo,float)
    for c in {d['n']:d for d in molde}.values():
        a=arte.get(c['n']) or arte.get(c['n'][:-1])
        if not a: continue
        for nf,((u,v),(w,h),*_) in zip(nomes(c),faces(c)):
            m=a.get(nf,a.get('dir') if nf=='esq' else None) if isinstance(a,dict) else a*h if len(a)==1 else a
            if m is None: continue
            if not isinstance(a,dict): m=[str(a[min(j,len(a)-1)])*w for j in range(h)]
            assert len(m)==h and all(len(s)==w for s in m),(c['n'],nf,(w,h),m)
            for j,s in enumerate(m):
                for i,k in enumerate(s[::-1] if nf=='dir' else s):
                    f=int(k)/9; t[v+j,u+i,:3]=t[v+j,u+i,:3]*(1-f)+alvo[R.integers(len(alvo))]*f
    return t
