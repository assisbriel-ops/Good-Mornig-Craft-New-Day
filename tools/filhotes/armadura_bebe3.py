"""Armaduras de bebe da 26.1, rodada 3: malha, couro (com a camada por cima) e tartaruga (so capacete). Rodar na raiz do repositorio."""
import sys; sys.path.insert(0,'/mnt/project-files/bebes/armaduras'); sys.dont_write_bytecode=True
import armadura1 as mod; from armadura1 import *
FILEIRAS.update(chainmail=dict(peito=[1,3,5,8,11],braco=[0,1,2,3,4],perna=[0,1,2,3],pe=8,cintura=[10,11]),leather=dict(peito=[0,2,6,9,11],braco=[0,2,5,7,8],perna=[0,3,5,8],pe=10,cintura=[10,11]))
COURO=np.array([0xA0,0x65,0x40])/255                       # cor padrao do couro no jogo
lerp=lambda n:abrir(M+n+'.png')[:32,:64].copy()
def bebe3(n):
    if n=='turtle':
        t=np.zeros((64,64,4)); F=ler(lerp('turtle_layer_1'),(0,0),(8,8,8)); H=[0,1,2,3,3,4,5,6,7]
        for nf,((u,v),(w,h),*_) in zip(FACES,faces(dict(o=(0,0,0),s=(9,8,8),uv=(0,0)))): t[v:v+h,u:u+w]=F[nf] if F[nf].shape[1]==w else F[nf][:,H]
        return t
    return bebe(n)
def couro_cima():
    """a camada de cima do couro: onde a aba do chapeu (camada de fora) tapa a cinta, vale a aba"""
    b,c=lerp('leather_layer_1'),lerp('leather_layer_1_overlay'); m=b[0:16,32:64,3]>127; h=c[0:16,0:32]; h[m]=c[0:16,32:64][m]; c[0:16,32:64]=0
    v=mod.camadas; mod.camadas=lambda n:(c,np.zeros((32,64,4)),c)
    try: return bebe('leather')
    finally: mod.camadas=v
def tinge(t,cima):
    t=t.copy(); t[...,:3]*=COURO; m=cima[...,3]>127; t[m]=cima[m]; return t
def img(n,adulto):
    G=np.zeros((128,64,4)); G[64:]=np.tile(abrir('assets/minecraft/textures/block/stripped_birch_log.png'),(4,4,1))
    if adulto:
        a=lerp(n+'_layer_1'); b=lerp(n+'_layer_2') if n!='turtle' else np.zeros((32,64,4))
        if n=='leather': a=tinge(a,lerp('leather_layer_1_overlay')); b=tinge(b,np.zeros((32,64,4)))
        G[:32]=a; G[32:64]=b
    else: G[:64]=tinge(bebe3(n),couro_cima()) if n=='leather' else bebe3(n)
    return Image.fromarray(np.clip(np.rint(G),0,255).astype(np.uint8),'RGBA')
if __name__=='__main__':
    F=lambda s:ImageFont.truetype(FONTE,s); W,H=1500,1500; o=Image.new('RGB',(W,H),(134,158,104)); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for l,(n,k,nm) in enumerate((('chainmail',21,'malha'),('leather',22,'couro'),('turtle',23,'tartaruga'))):
        y=l*500
        if l%2: d.rectangle((0,y,W,y+499),fill=(122,142,92))
        ad,be=img(n,1),img(n,0); salvar(bebe3(n),f'{OUT}{n}-{k}.png')
        if n=='leather': salvar(couro_cima(),f'{OUT}leather_overlay-{k}.png')
        d.text((20,y+16),'o adulto, já na GM',font=F(22),fill='white'); d.text((560,y+4),str(k),font=F(42),fill='white'); d.text((626,y+18),'bebê, '+nm,font=F(24),fill='white')
        cola(render(ad,ADULTO_V,30,14,11.5),160,y+485); cola(render(ad,ADULTO_V,210,14,9),390,y+485)
        MB=BONECO+BEBE_A; cola(render(be,MB,30,14,24),735,y+485)
        for x,yw,p in((1000,0,6),(1190,90,8),(1380,210,14)): cola(render(be,MB,yw,p,13),x,y+485)
    o.save(OUT+'armaduras-rodada3.png')
