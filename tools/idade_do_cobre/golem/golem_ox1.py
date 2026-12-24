# Golem de cobre envelhecendo. Uso: python3 golem_ox1.py <repo> <saida>
import sys; REPO,OUT=sys.argv[1],sys.argv[2]; sys.path.insert(0,REPO+'/tools')
from gm_tools import *; from gm_tools import _f,_img
from PIL import Image,ImageDraw
G=REPO+'/proximas/1.21.9/assets/minecraft/textures/entity/copper_golem/'
# caixas do modelo do jogo: uv, origem (y para baixo, frente = z menor), tamanho w,h,d
CX={'corpo':((0,15),(-4,-11,-3),(8,6,6)),'cab':((0,0),(-4,-16,-5),(8,5,10)),'bd':((36,16),(-7,-12,-2),(3,10,4)),'be':((50,16),(4,-12,-2),(3,10,4)),'pd':((0,27),(-4,-5,-2),(4,5,4)),'pe':((16,27),(0,-5,-2),(4,5,4))}
# ---------- cor dos estagios: mesmas curvas do bau de cobre aprovado
def refs(s):
    g=abrir(caminho('block/'+s+'copper_grate')); b=abrir(caminho('block/'+(s+'copper' if s else 'copper_block')))
    return oklab(np.concatenate([g[opaco(g)][:,:3],b.reshape(-1,4)[:,:3]]))
def curva(l,n=12): l=l[np.argsort(l[:,0])]; return np.array([np.median(x,0) for x in np.array_split(l,n)])
w_=refs('weathered_'); R0=curva(refs('')); RP={'e':curva(refs('exposed_')),'w':curva(w_[w_[:,1]>.01]),'o':curva(refs('oxidized_'))}
def leva(Rp,L):
    q=np.interp(L,R0[:,0],np.linspace(0,1,12)); t=np.linspace(0,1,12); return np.stack([np.interp(q,t,Rp[:,k]) for k in range(3)],-1)
# ---------- manchas do bloco desgastado GM (as mesmas do bau 13)
BL=abrir(caminho('block/weathered_copper')); VB=oklab(BL[...,:3])[...,1]<-.01
def carimbo(x,y,w,h): s=np.ix_(range(y,y+h),[c%16 for c in range(x,x+w)]); return BL[s][...,:3],VB[s]
S={'A':carimbo(1,2,4,4),'B':carimbo(10,2,2,2),'C':carimbo(12,5,2,2),'D':carimbo(5,7,4,4),'E':carimbo(11,7,6,6),'F':carimbo(2,12,4,4),'G':carimbo(8,12,4,4)}
# (mancha, volta, altura): a volta comeca no lado direito dele, depois frente, lado esquerdo e costas; altura negativa dobra para cima
S['a']=tuple(q[:,::-1] for q in S['A']); S['e']=tuple(q[:,::-1] for q in S['E'])   # espelhadas: a luz continua em cima
POS={'cab':[('E',19,-2),('C',9,-1),('B',13,-6),('e',29,0),('C',26,3),('a',2,1)],
 'corpo':[('A',5,2),('B',12,1),('G',16,2),('a',21,1),('C',27,4)],
 'bd':[('a',2,4),('G',9,-1),('B',11,6)],
 'be':[('A',5,-2),('E',6,5),('a',12,2)],
 'pd':[('A',2,1),('B',10,2)],
 'pe':[('G',6,2),('C',13,1)]}
def lugar(n,p,q):   # volta/altura -> pixel da textura, dobrando nas quinas de cima e de baixo
    (u,v),_,(w,h,d)=CX[n]; p%=2*(w+d)
    if 0<=q<h: return v+d+q,u+p
    k=-q-1 if q<0 else q-h
    if p<d: lx,lz=k,d-1-p
    elif p<d+w: lx,lz=p-d,k
    elif p<2*d+w: lx,lz=w-1-k,p-d-w
    else: lx,lz=2*w+2*d-1-p,d-1-k
    if not(0<=lx<w and 0<=lz<d): return None
    return v+d-1-lz,u+d+lx+(0 if q<0 else w)
def olhos(a): return (a[...,3]>0)&(a[...,0]-a[...,2]>95)&(a[...,1]>140)
def fundos(a):   # face de baixo de cada peca: vazia no golem salvo. Continua a ultima fileira, um tom abaixo
    o=a.copy()
    for (u,v),_,(w,h,d) in CX.values():
        for z in range(d):
            for x in range(w):
                y,X=v+d-1-z,u+d+w+x
                if o[y,X,3]: continue
                pr=min((z,v+d+h-1,u+d+x),(d-1-z,v+d+h-1,u+2*d+2*w-1-x),(x,v+d+h-1,u+d-1-z),(w-1-x,v+d+h-1,u+d+w+z)); o[y,X]=ajustar(a[pr[1],pr[2]][None,None],dL=-.035)[0,0]; o[y,X,3]=255
    return np.rint(o)
def estagio(a,e):
    o=a.copy(); M=(a[...,3]>0)&~olhos(a); l=leva(RP[e],oklab(a[...,:3])[...,0]); troca={}; som=set()
    if e=='w':
        for n,ps in POS.items():
            for m,p,q in ps:
                c,k=S[m]
                for j in range(k.shape[0]):
                    for i in range(k.shape[1]):
                        if not k[j,i]: continue
                        t=lugar(n,p+i,q+j)
                        if t: troca[t]=c[j,i]
                        if j+1==k.shape[0] or not k[j+1,i]: som.add(lugar(n,p+i,q+j+1))
        for t in som-set(troca)-{None}: l[t][0]-=.055
    o[M,:3]=rgb(l[M])
    for t,c in troca.items():
        if M[t]: o[t][:3]=c
    return np.rint(o)
# ---------- olhos: 1 = ambar aceso sempre; 2 = vai apagando (cores tiradas de pixels ambar da GM)
PAL=np.concatenate([(lambda a:a[opaco(a)][:,:3])(abrir(caminho(n))) for n in ('entity/iron_golem/iron_golem','block/gold_block','block/raw_gold_block','block/honeycomb_block','item/honeycomb','item/gold_ingot')])
def perto(c): l=oklab(PAL); return PAL[np.argmin(((l-oklab(np.array(c)))**2).sum(-1))]
AMB=de_hex(['#D5AB5E','#C29C56'])
def par(dL,k): return np.array([perto(ajustar(np.concatenate([c,[255]])[None,None],dL=dL,kC=k)[0,0,:3]) for c in AMB])
APAGA={'e':par(-.06,.95),'w':par(-.13,.88),'o':par(-.21,.8)}
def apagar(o,a,e):
    o=o.copy(); m=olhos(a); ys,xs=np.where(m)
    for y,x in zip(ys,xs): o[y,x,:3]=APAGA[e][0 if not m[y-1,x] else 1]
    return o
# ---------- vista 3D por raio
def ver(a,giro=30,alto=20,E=15,W=360,H=360,fundo=(150,190,230),centro=-8):
    g,t=np.radians(giro),np.radians(alto); xs=(np.arange(W*2)-W+.5)/(2*E); ys=(np.arange(H*2)-H+.5)/(2*E); X,Y=np.meshgrid(xs,ys)
    r=np.array([np.cos(g),0,-np.sin(g)]); f=np.array([np.sin(g)*np.cos(t),np.sin(t),np.cos(g)*np.cos(t)]); dn=np.cross(f,r); dn=dn if dn[1]>0 else -dn
    O=X[...,None]*r+Y[...,None]*dn-f*60+np.array([0,centro,0]); olhos_m=np.zeros(a.shape[:2],bool); olhos_m[10:15,10:18]=olhos(a)[10:15,10:18]; olhos_m|=(oklab(a[...,:3])[...,1]<-.012)&(oklab(a[...,:3])[...,0]>.74)&(oklab(a[...,:3])[...,2]<0); best=np.full(X.shape,1e9); im=np.ones(X.shape+(3,))*fundo
    for (u,v),o0,(w,h,d) in CX.values():
        p0=np.array(o0,float); dim=(w,h,d)
        for ax in range(3):
            for s in (0,1):
                if abs(f[ax])<1e-9: continue
                T=(p0[ax]+s*dim[ax]-O[...,ax])/f[ax]; l=O+T[...,None]*f-p0; ok=(T<best)
                for b in range(3):
                    if b!=ax: ok&=(l[...,b]>=0)&(l[...,b]<dim[b])
                yy,xx=np.where(ok); q=l[yy,xx]; lx,ly,lz=[np.clip(np.floor(q[:,b]).astype(int),0,dim[b]-1) for b in range(3)]
                if ax==2: U,Vv=(u+d+lx if s==0 else u+2*d+2*w-1-lx),v+d+ly
                elif ax==0: U,Vv=(u+d-1-lz if s==0 else u+d+w+lz),v+d+ly
                else: U,Vv=u+d+lx+(w if s else 0),v+d-1-lz
                c=a[Vv,U]; z=c[:,3]>0; som=np.where(olhos_m[Vv,U][z],1,[.80,(1,.72)[s],.94][ax])[:,None]
                im[yy[z],xx[z]]=c[z,:3]*som; best[yy[z],xx[z]]=T[yy[z],xx[z]]
    return Image.fromarray(np.rint(im).astype(np.uint8)).resize((W,H),Image.BOX)
    
NOMES=[('novo',''),('exposto','e'),('desgastado','w'),('oxidado','o')]
def prancha(arq):
    g=abrir(G+'copper_golem.png',False); f=fundos(g); T=[f]+[estagio(f,e) for e in 'ewo']; K=380
    o=Image.new('RGB',(230+4*K,60+4*K+290),(90,110,80)); d=ImageDraw.Draw(o); t=lambda x,y,q,z=26:d.multiline_text((x,y),q,fill='white',font=_f(z),spacing=8)
    for i,(n,e) in enumerate(NOMES):
        x=220+i*K; t(x+8,16,n)
        for j,(gi,al) in enumerate(((-30,18),(150,18))): o.paste(ver(T[i],gi,al,17,K-10,K-10),(x,60+j*K))
        for j,a in enumerate((T[i],apagar(T[i],f,e) if e else T[i])):
            c=ver(a,-12,8,30,K-10,250,centro=-12.2); o.paste(c,(x,60+2*K+20+j*300+40))
    t(20,200,'frente'); t(20,200+K,'costas'); t(20,60+2*K+20+130,'1.\nolhos\nsempre\nacesos'); t(20,60+2*K+20+430,'2.\nolhos vão\napagando')
    y=60+2*K+20+640; t(20,y+120,'conserto\nembaixo')
    for i,(n,a) in enumerate((('antes: vazado',g),('depois: fechado',f))): t(228+i*K,y,n); o.paste(ver(a,-30,-28,15,K-10,K-60),(220+i*K,y+40))
    o.save(arq)
if __name__=='__main__':
    prancha(OUT+'/golem-rodada1.png')
    f=fundos(abrir(G+'copper_golem.png',False)); salvar(f,OUT+'/copper_golem.png'); m=olhos(f)
    for n,e in (('exposed','e'),('weathered','w'),('oxidized','o')):
        a=estagio(f,e)
        for k,b in (('1',a),('2',apagar(a,f,e))):
            salvar(b,f'{OUT}/{n}_copper_golem-{k}.png'); y=b.copy(); y[~m]=0; salvar(y,f'{OUT}/{n}_copper_golem_eyes-{k}.png')
        c=a[opaco(a)][:,:3]; print(n,opaco(a).sum(),opaco(f).sum(),hexs(APAGA[e]))
