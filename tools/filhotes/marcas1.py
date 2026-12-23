"""Lhaminha cinza e a primeira marca branca dos potros (estrela e meias). A marca e uma camada translucida por cima de qualquer pelagem."""
from lhamas1 import *
import lhamas1
def marca(alfa,nome='white',seed=3):
    a=abrir(H+f'horse_markings_{nome}.png'); C=np.unique(a[a[...,3]>200][:,:3],axis=0); LC=lum(C); R=np.random.default_rng(seed); t=np.zeros((64,64,4)); vis=set()
    C=C[LC>np.quantile(LC,.45)]
    for q in POTRO:
        for F,((u,v),(w,h),o,di,dj,n) in enumerate(faces(q)):
            for j in range(h):
                for i in range(w):
                    y,x=v+j,u+i
                    if (y,x) in vis: continue
                    vis.add((y,x)); s=alfa(q['n'],o+di*(i+.5)+dj*(j+.5),F,i,j)
                    if s>0: t[y,x]=[*C[R.integers(len(C))],round(255*min(1,s))]
    return t
def meia(alt):                                          # sobe do casco e some aos poucos
    return lambda Y,F,i:0 if Y<2 else float(np.interp(Y,(2,alt-2,alt+.6),(.97,.93,0)))
def m20(k,p,F,i,j):
    if k=='perna' and F<4: return meia(6)(p[1],F,i)
    if k=='cabeca' and F==4:                            # estrela
        return {(3,2):.97,(3,3):.97,(4,2):.97,(4,3):.97,(2,2):.55,(2,3):.55,(5,2):.6,(5,3):.6,(3,1):.4,(4,1):.4,(3,4):.4,(4,4):.4}.get((j-1,i),0)
    return 0
def m21(k,p,F,i,j):
    if k=='perna' and F<4: return meia(4.5)(p[1],F,i)
    if k=='cabeca':                                     # frente aberta: da testa ate o focinho
        if F==4 and i in(2,3): return (0,0,.5,.85,.97,.97,.97,.97,.97)[j]
        if F==4 and i in(1,4): return (0,0,0,.15,.35,.2,.2,.3,.45)[j]
        if F==0: return .95 if i in(2,3) and j<2 else .5 if i in(2,3) and j==2 else .4 if i in(1,4) and j==0 else 0
    return 0
def junta(base_,m): b=Image.open(base_).convert('RGBA'); b.alpha_composite(Image.open(m).convert('RGBA')); return b
def prancham(linhas,nome,h=600):
    F=lambda t:ImageFont.truetype(FONTE,t); W=1640; o=Image.new('RGB',(W,h*len(linhas)),(136,158,104)); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for l,(ad,G,g,ea,tit,ops) in enumerate(linhas):
        y=l*h
        if l%2: d.rectangle((0,y,W,y+h),fill=(122,143,92))
        d.text((24,y+16),tit,font=F(26),fill='white'); cola(render(ad,G,38,20,ea),210,y+h-40)
        for c,(n,im,txt) in enumerate(ops):
            x=430+c*605; im=im.copy()
            if g is POTRO: [im.paste((0,0,0,0),(0,q,24,q+1)) for q in(37,49)]
            d.text((x+10,y+10),str(n),font=F(46),fill='white'); d.text((x+80,y+26),txt,font=F(23),fill='white')
            for yw,p,e,dx,b in((38,20,12.8,130,40),(0,8 if g is LHAMINHA else 30,8.5,430,325),(90,8,8.5,335,40),(215,28,8.5,520,40)): cola(render(im,g,yw,p,e),x+dx,y+h-b)
    o.save(OUT+nome)
if __name__=='__main__':
    f,_=faml('gray'); w,_=faml('white'); esc=med(w['pe'])*[1,.3,.3]; O=oklab(f['O']); escg=O[O[:,0]<np.quantile(O[:,0],.05)].mean(0)
    branco=oklab(w['O']); branco=branco[branco[:,0]>np.quantile(branco[:,0],.8)].mean(0)
    salvar(pintal('gray',marcas(med(f['foc']),escg,escg,med(f['pe']))),OUT+'lhama-gray-18.png'); salvar(pintal('gray',marcas(branco,escg,escg,branco,.85,6)),OUT+'lhama-gray-19.png')
    for n,m in((20,m20),(21,m21)): salvar(marca(m),f'{OUT}marca-white-{n}.png')
    I=lambda a:Image.open(a).convert('RGBA'); b=OUT+'potro-chestnut-6.png'
    prancham([(I(LL+'gray.png'),LHAMA,LHAMINHA,11.5,'cinza, adulta atual',[(18,I(OUT+'lhama-gray-18.png'),'igual à mãe'),(19,I(OUT+'lhama-gray-19.png'),'carinha e patas de leite')]),
              (junta(H+'horse_chestnut.png',H+'horse_markings_white.png'),CAVALO,POTRO,12,'meias brancas, adulto atual',[(20,junta(b,OUT+'marca-white-20.png'),'estrela e meias altas'),(21,junta(b,OUT+'marca-white-21.png'),'risca até o focinho, meias curtas')])],'lhama-marcas-rodada6.png')
