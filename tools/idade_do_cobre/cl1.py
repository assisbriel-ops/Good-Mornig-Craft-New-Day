# Corrente e lanterna de cobre, rodada 1. Uso: python3 cl1.py <repo>
import sys,os; REPO_=sys.argv[1]; OUT=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,REPO_+'/tools')
from gm_tools import *
from gm_tools import _f,_img
# rampas: so cores do bloco e da grelha GM de cada estagio
def refs(s):
    g=abrir(caminho('block/'+s+'copper_grate')); b=abrir(caminho('block/'+(s+'copper' if s else 'copper_block')))
    return oklab(np.concatenate([g[opaco(g)][:,:3],b.reshape(-1,4)[:,:3]]))
def curva(l,n=12): l=l[np.argsort(l[:,0])]; return np.array([np.median(x,0) for x in np.array_split(l,n)])
_w=refs('weathered_')
RP={'novo':curva(refs('')),'exposto':curva(refs('exposed_')),'desgastado':curva(_w[_w[:,1]>.01]),'verde':curva(_w[_w[:,1]<-.01]),'oxidado':curva(refs('oxidized_'))}
def cor(est,t):   # t 0..1 -> cor; passos iguais de claridade
    R=RP[est]; L=R[0,0]+np.asarray(t)*(R[-1,0]-R[0,0]); return rgb(np.stack([np.interp(L,R[:,0],R[:,k]) for k in range(3)],-1))
# azul da tocha de cobre GM (la azul-clara), 6 degraus como o laranja da lanterna GM
AZ=de_hex(['#417ECA','#528DD7','#78ABE9','#94BEF0','#B0D0F7','#E2EEFC'])
LAR=de_hex(['#FE9527','#FFA837','#FFBF59','#FFD080','#FFDE9F','#FCF4D8'])
FERRO=de_hex(['#9B9C94','#B4B5AD'])
# mapa = (t do cobre ou nan, indice do vidro ou -1, ferro ou -1)
def de_gm(a):
    h,w=a.shape[:2]; t=np.full((h,w),np.nan); v=np.full((h,w),-1); M=opaco(a); g=M&(np.ptp(a[...,:3],axis=-1)<3)
    L=oklab(a[...,:3])[...,0]; t[g]=np.clip((L[g]-.45)/.45,0,1)
    z=M&~g; v[z]=np.abs(a[z][:,None,:3]-LAR).sum(-1).argmin(-1); return t,v,np.full((h,w),-1)
def de_letras(rows,w=16):
    t=np.full((len(rows),w),np.nan); v=np.full(t.shape,-1); f=np.full(t.shape,-1)
    for y,r in enumerate(rows):
        assert len(r)<=w,(y,r)
        for x,c in enumerate(r):
            if c.isdigit(): t[y,x]=int(c)/9
            elif c in 'abcdef': v[y,x]='abcdef'.index(c)
            elif c in 'mn': f[y,x]='mn'.index(c)
    return t,v,f
def pinta(m,est,verde=()):
    t,v,f=m; o=np.zeros(t.shape+(4,)); M=~np.isnan(t); o[M,:3]=cor(est,t[M])
    for y,x in verde:
        if M[y,x]: o[y,x,:3]=cor('verde',t[y,x])
    o[v>=0,:3]=AZ[v[v>=0]]; o[f>=0,:3]=FERRO[f[f>=0]]; o[M|(v>=0)|(f>=0),3]=255; return np.rint(o)
GM=abrir(caminho('block/lantern'),False)
L1=de_gm(GM)
def troca_corpo(rows,quadros):   # mantem alca e tampa da lanterna GM; frente nova, com a chama viva em 8 quadros
    t,v,f=[x.copy() for x in L1]
    for q in range(8):
        a,b,c=de_letras([''.join(quadros[q].get(ch,ch) for ch in r) for r in rows],6)
        for alvo,n in ((t,a),(v,b),(f,c)): alvo[q*16+2:q*16+9,:6]=n
    return t,v,f
# chama: G miolo, H em volta, I canto (quadros seguem o pulso da lanterna GM)
PUL=[dict(G='e',J='e',H='c',I='b'),dict(G='f',J='e',H='c',I='b'),dict(G='f',J='f',H='d',I='c'),dict(G='e',J='f',H='c',I='b'),dict(G='e',J='d',H='b',I='a'),dict(G='e',J='e',H='b',I='b'),dict(G='e',J='f',H='c',I='b'),dict(G='f',J='e',H='c',I='b')]
L2=troca_corpo(['898876','87HH65','7HJGH5','6HGJH4','65HH44','54nm33','433322'],PUL)
L3=troca_corpo(['898876','IHHHHI','IHJHHI','IHJGHI','IHGGHI','IHGGHI','655443'],PUL)
I1=de_gm(abrir(caminho('item/lantern')))
I2=de_letras(['......7997......','.....86..65.....','.....6....4.....','.....5....4.....','.....888765.....','.....544433.....','....99888765....','....887cc654....','....87ceec54....','....7ceffec4....','....6ceffec4....','....66ceec43....','....655nm433....','....66555443....','.....433322.....','................'])
I3=de_letras(['......7997......','.....86..65.....','.....6....4.....','.....5....4.....','.....888765.....','.....544433.....','....99888765....','....bccddccb....','....bcdeddcb....','....bcdeedcb....','....bcdfedcb....','....bcdffdcb....','....77766554....','....55544433....','.....433322.....','................'])
C4=de_gm(abrir(caminho('block/chain'))); IC4=de_gm(abrir(caminho('item/chain')))
def elos():
    r=[['.']*16 for _ in range(16)]
    for x0,y0 in ((0,0),(0,8),(3,4),(3,12)):
        for j,s in enumerate(('.9.','8.6','7.5','7.5','6.4','.4.')):
            for i,c in enumerate(s):
                if c!='.': r[(y0+j)%16][x0+i]=c
    return de_letras([''.join(x) for x in r])
C5=elos()
IC5=de_letras(['......9987......','.....98..65.....','.....87..54.....','.....87..54.....','.....778654.....','.....668643.....','......5443......','.......75.......','.......64.......','......9987......','.....98..65.....','.....87..54.....','.....87..54.....','.....77..54.....','.....66..43.....','......5443......'])
# ---------- 3D ----------
def quad(fs,a,uv,p0,du,dv,luz=1.):   # uv (u,v,w,h) na textura; p0 canto de cima a esquerda, du/dv por pixel
    u,v,w,h=uv; p0,du,dv=map(lambda q:np.array(q,float),(p0,du,dv))
    for j in range(h):
        for i in range(w):
            c=a[v+j,u+i]
            if c[3]>0:
                p=p0+du*i+dv*j; fs.append((np.array([p,p+du,p+du+dv,p+dv]),c[:3]*luz))
def cruz(fs,a,y1,h,uvA,uvB,o):
    r=2**-.5; ox,oy,oz=o
    for (u,v),s in ((uvA,1),(uvB,-1)):
        d=np.array([r,0,-r*s]); quad(fs,a,(u,v,3,h),np.array([ox+8,oy+y1,oz+8])-1.5*d,d,(0,-1,0))
def cx(fs,a,o,x0,y0,z0,w,h,lado,topo):
    ox,oy,oz=o; X,Y,Z=ox+x0,oy+y0,oz+z0
    quad(fs,a,(*lado,w,h),(X,Y+h,Z+w),(1,0,0),(0,-1,0),.86); quad(fs,a,(*lado,w,h),(X+w,Y+h,Z+w),(0,0,-1),(0,-1,0),.68)
    quad(fs,a,(*topo,w,w),(X,Y+h,Z),(1,0,0),(0,0,1),1.)
def bloco(fs,a,o,t=None): cx(fs,a,o,0,0,0,16,16,(0,0),(0,0))
def lanterna(fs,a,o,pend):
    k=int(pend); a=a[:16]; cx(fs,a,o,5,k,5,6,7,(0,2),(0,9)); cx(fs,a,o,6,7+k,6,4,2,(1,0),(1,10))
    if pend: cruz(fs,a,15,4,(11,1),(11,1),o) if 0 else (cruz1(fs,a,15,4,(11,1),o,1),cruz1(fs,a,16,6,(11,6),o,-1))
    else: cruz1(fs,a,11,2,(11,1),o,1),cruz1(fs,a,11,2,(11,10),o,-1)
def cruz1(fs,a,y1,h,uv,o,s):
    r=2**-.5; d=np.array([r,0,-r*s]); quad(fs,a,(*uv,3,h),np.array([o[0]+8,o[1]+y1,o[2]+8])-1.5*d,d,(0,-1,0))
def corrente(fs,a,o): cruz(fs,a,16,16,(0,0),(3,0),o)
def render(fs,W,H,esc,c,yaw=28,pitch=12,ceu=(150,190,230)):
    y,p=np.radians(yaw),np.radians(pitch); S=2
    R=np.array([[np.cos(y),0,-np.sin(y)],[np.sin(p)*np.sin(y)*-1,np.cos(p),-np.sin(p)*np.cos(y)],[np.cos(p)*np.sin(y),np.sin(p),np.cos(p)*np.cos(y)]])
    im=Image.new('RGB',(W*S,H*S),ceu); d=ImageDraw.Draw(im); c=np.array(c,float)
    pr=[((q-c)@R.T,col) for q,col in fs]; pr.sort(key=lambda t:t[0][:,2].mean())
    for q,col in pr:
        pts=[(W*S/2+x*esc*S,H*S/2-yy*esc*S) for x,yy,_ in q]; col=tuple(int(v) for v in np.clip(col,0,255)); d.polygon(pts,fill=col,outline=col)
    return im.resize((W,H),Image.LANCZOS)
B=lambda n:abrir(caminho('block/'+n))
def cena_l(lan,cor_,W=390,H=640,esc=12.5):   # corrente, lanterna pendurada, e outra no chao
    fs=[]; corrente(fs,cor_,(0,32,0)); lanterna(fs,lan,(0,16,0),True)
    bloco(fs,B('stone_bricks'),(0,-18,0)); lanterna(fs,lan,(0,-2,0),False)
    return render(fs,W,H,esc,(8,16,8))
def cena_c(cor_,W=250,H=640,esc=12.5):
    fs=[]; [corrente(fs,cor_,(0,y,0)) for y in (32,16,0,-16)]
    return render(fs,W,H,esc,(8,16,8))
def slot(a,e=6):
    s=Image.new('RGB',(18*e,18*e),(139,139,139)); t=_img(a).resize((16*e,16*e),0); s.paste(t,(e,e),t); return s
def monta(op,arq):
    o=Image.new('RGB',(20+sum(q[0].width+15 for q in op),850),(90,110,80)); d=ImageDraw.Draw(o); x=20
    for c,it,a,b in op:
        d.text((x,10),a,fill='white',font=_f(36 if len(a)<3 else 26)); d.text((x+(36 if len(a)<3 else 0),22 if len(a)<3 else 38),b,fill=(235,235,220),font=_f(21)); o.paste(c,(x,66)); o.paste(slot(it),(x+c.width//2-54,724)); x+=c.width+15
    o.save(arq)
if __name__=='__main__':
    n=lambda m:pinta(m,'novo')
    op=[(cena_l(GM,B('chain')),abrir(caminho('item/lantern')),'GM de hoje','ferro')]
    op+=[(cena_l(n(a),n(C4)),n(i),str(k),q) for k,a,i,q in ((1,L1,I1,'irmã da GM'),(2,L2,I2,'lampião da tocha'),(3,L3,I3,'redoma de vidro'))]
    op+=[(cena_c(n(a)),n(i),str(k),q) for k,a,i,q in ((4,C4,IC4,'elos da GM'),(5,C5,IC5,'elos ovais'))]
    monta(op,OUT+'/rodada1.png')
