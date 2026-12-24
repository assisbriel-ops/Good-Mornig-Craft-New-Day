"""Armaduras de bebe da 26.1 (equipment/humanoid_baby): a mesma fantasia do adulto da GM, no molde do bebe. Rodar na raiz do repositorio.
Cada peca le o adulto fileira por fileira; as fileiras escolhidas a mao estao em FILEIRAS."""
import sys; sys.path.insert(0,'/mnt/project-files/bebes/aldeao'); sys.dont_write_bytecode=True
import aldeaozinho1 as az; from aldeaozinho1 import *
OUT='/mnt/project-files/bebes/armaduras/'; M='assets/minecraft/textures/models/armor/'
def cx(n,p,o,s,uv,**k): return (n,p,o,s,uv,k)
def molde(L):
    out=[]
    for n,p,o,s,uv,k in L: c=arvore([(n,None,p,(0,0,0),[(uv,o,s)])])[0]; c.update(k); out.append(c)
    return out
def humano(y,i1=0,**k): return [cx('corpo',(0,0,0),(-4,0,-2),(8,12,4),(16,16+y),**k),cx('braco',(-5,2,0),(-3,-2,-2),(4,12,4),(40,16+y),**k),cx('braco',(5,2,0),(-1,-2,-2),(4,12,4),(40,16+y),esp=1,**k)]
def pernas(y,**k): return [cx('perna',(-1.9,12,0),(-2,0,-2),(4,12,4),(0,16+y),**k),cx('perna',(1.9,12,0),(-2,0,-2),(4,12,4),(0,16+y),esp=1,**k)]
a1=dict(inf=1,aberto=True,frente=3); a2=dict(inf=.5,aberto=True,frente=1.5)
ADULTO_V=molde([cx('cabeca',(0,0,0),(-4,-8,-4),(8,8,8),(0,64)),*humano(64),*pernas(64),
 cx('corpo',(0,0,0),(-4,0,-2),(8,12,4),(16,48),**a2),*pernas(32,**a2),*pernas(0,**a1),*humano(0,**a1),
 cx('cabeca',(0,0,0),(-4,-8,-4),(8,8,8),(0,0),**a1),cx('cabeca',(0,0,0),(-4,-8,-4),(8,8,8),(32,0),inf=1.5,aberto=True,frente=4)])
f1=dict(aberto=True,frente=2); f2=dict(aberto=True,frente=1,inf=.1); f3=dict(aberto=True,frente=1.6,inf=.15)
BEBE_A=molde([cx('cabeca',(0,15,0),(-4.5,-7,-4.5),(9,8,8),(0,0),**f1),cx('corpo',(0,18,0),(-3,-3,-1.5),(6,5,3),(0,17),**f1),cx('cintura',(0,19,0),(-3,-1.2,-1.5),(6,2,3),(0,36),**f2),
 cx('bracoD',(-3.5,15.5,0),(-1,0,-1.53),(2,5,3),(30,25),**f1),cx('bracoE',(3.5,15.5,0),(-1,0,-1.53),(2,5,3),(30,17),**f1),
 cx('pernaE',(1.5,20,.5),(-2,-.2,-2),(3,4,3),(18,24),**f2),cx('pernaD',(-1.5,20,.5),(-1,-.2,-2),(3,4,3),(18,17),**f2),
 cx('peD',(-1.5,20,.5),(-1,2.9,-2),(3,1,3),(0,25),**f3),cx('peE',(1.5,20,.5),(-2,2.9,-2),(3,1,3),(0,29),esp=1,**f3)])
z=64
BONECO=molde([cx('b',(0,17.5,0),(-2,-2.5,-1),(4,5,2),(0,z)),cx('b',(0,15.25,0),(-3,-6.25,-3),(6,6,6),(0,z)),cx('b',(-3,15.5,0),(-1,-.5,-1),(2,5,2),(0,z)),cx('b',(3,15.5,0),(-1,-.5,-1),(2,5,2),(0,z)),
 cx('b',(-1,20,0),(-1,0,-1),(2,4,2),(0,z)),cx('b',(1,20,0),(-1,0,-1),(2,4,2),(0,z))])
# fileiras do adulto (0 a 11) que viram as 5 do peito, 5 do braco, 4 da perna, 1 do pe e 2 da cintura
FILEIRAS=dict(iron=dict(peito=[1,4,5,7,11],braco=[0,1,3,-1,-1],perna=[0,1,2,3],pe=10,cintura=[10,11]),
              gold=dict(peito=[0,3,6,9,11],braco=[0,1,2,4,-1],perna=[0,3,6,8],pe=8,cintura=[10,11]))
FILEIRAS.update(netherite=dict(peito=[0,3,6,8,11],braco=[0,1,2,-1,-1],perna=[0,3,6,9],pe=9,cintura=[8,10]),diamond=dict(peito=[0,2,5,8,11],braco=[0,1,2,4,-1],perna=[0,1,3,5],pe=9,cintura=[10,11]))
def camadas(n):
    a,b=(abrir(f'{M}{n}_layer_{k}.png')[:32,:64].copy() for k in(1,2)); h=a[0:16,32:64]; m=h[...,3]>127
    j=a.copy(); j[0:16,0:32][m]=h[m]; return a,b,j
def ler(t,uv,s):
    c=dict(o=(0,0,0),s=s,uv=uv); return {nf:t[v:v+h,u:u+w] for nf,((u,v),(w,h),*_) in zip(FACES,faces(c))}
def bebe(n):
    f=FILEIRAS[n]; a,b,j=camadas(n); t=np.zeros((64,64,4))
    H=[0,1,2,3,3,4,5,6,7]; D3=[0,1,2] if n=='iron' else [0,1,3]; pega=lambda F,Y,X:np.stack([F[y][X] if y>=0 else np.zeros((len(X),4)) for y in Y])
    def poe(uv,s,F):
        for nf,((u,v),(w,h),*_) in zip(FACES,faces(dict(o=(0,0,0),s=s,uv=uv))): assert F[nf].shape[:2]==(h,w),(nf,F[nf].shape,h,w); t[v:v+h,u:u+w]=F[nf]
    esp=lambda F:dict(frente=F['frente'][:,::-1],tras=F['tras'][:,::-1],dir=F['esq'][:,::-1],esq=F['dir'][:,::-1],cima=F['cima'][:,::-1],baixo=F['baixo'][:,::-1])
    def corta(F,Y,X,D):
        r=dict(frente=pega(F['frente'],Y,X),tras=pega(F['tras'],Y,X),dir=pega(F['dir'],Y,D),esq=pega(F['esq'],Y,D))
        for k in('cima','baixo'): r[k]=pega(F[k],D,X)
        return r
    R8=list(range(8)); poe((0,0),(9,8,8),corta(ler(j,(0,0),(8,8,8)),R8,H,R8))
    poe((0,17),(6,5,3),corta(ler(a,(16,16),(8,12,4)),f['peito'],[1,2,3,4,5,6],D3))
    poe((0,36),(6,2,3),corta(ler(b,(16,16),(8,12,4)),f['cintura'],[1,2,3,4,5,6],D3))
    B=corta(ler(a,(40,16),(4,12,4)),f['braco'],[1,2],D3); poe((30,25),(2,5,3),B); poe((30,17),(2,5,3),esp(B))
    P=corta(ler(b,(0,16),(4,12,4)),f['perna'],D3,D3); poe((18,17),(3,4,3),P); poe((18,24),(3,4,3),esp(P))
    S=corta(ler(a,(0,16),(4,12,4)),[f['pe']],D3,D3); poe((0,25),(3,1,3),S); poe((0,29),(3,1,3),S)
    return t
def cheio(n,adulto):
    """imagem so para a previa: armadura em cima, boneco de madeira embaixo"""
    G=np.zeros((128,64,4)); w=abrir('assets/minecraft/textures/block/stripped_birch_log.png')
    G[64:128]=np.tile(w,(4,4,1))
    if adulto: a,b,_=camadas(n); G[:32]=a; G[32:64]=b
    else: G[:64]=bebe(n)
    return Image.fromarray(np.clip(np.rint(G),0,255).astype(np.uint8),'RGBA')
if __name__=='__main__':
    NM={'iron':'ferro','gold':'ouro','netherite':'netherita','diamond':'diamante'}; F=lambda s:ImageFont.truetype(FONTE,s); W,H=1500,1000; o=Image.new('RGB',(W,H),(134,158,104)); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for l,(n,k) in enumerate((('netherite',9),('diamond',10))):
        y=l*500
        if l: d.rectangle((0,y,W,H),fill=(122,142,92))
        ad,be=cheio(n,1),cheio(n,0); salvar(bebe(n),f'{OUT}{n}-{k}.png')
        d.text((20,y+16),'o adulto, já na GM',font=F(22),fill='white'); d.text((560,y+4),str(k),font=F(42),fill='white'); d.text((570+28*len(str(k)),y+18),'bebê, '+NM[n],font=F(24),fill='white')
        cola(render(ad,ADULTO_V,30,14,11.5),160,y+485); cola(render(ad,ADULTO_V,210,14,9),390,y+485)
        MB=BONECO+BEBE_A; cola(render(be,MB,30,14,24),735,y+485)
        for x,yw,p in((1000,0,6),(1190,90,8),(1380,210,14)): cola(render(be,MB,yw,p,13),x,y+485)
    o.save(OUT+'armaduras-rodada2.png')
