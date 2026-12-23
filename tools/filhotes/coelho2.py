from coelho1 import *
import coelho1 as c1
def pelo(r):                                            # tom medio do lombo e dos lados do adulto
    v=velho(r); p=v[10:14,2:22,:3].reshape(-1,3); L=oklab(p)[:,0]; return np.unique(p[abs(L-np.median(L))<.04],axis=0)
def rabo_suave(t,r,molde):                              # claro so na ponta, em degrade ate a cor do corpo
    d=[c for c in molde if c['n']=='rabo'][0]['s'][0]
    if r=='salt':                                       # rabo de duas cores: marrom em cima desce em degrade para o claro, sem quina
        v=velho(r); t=mescla(t,molde,dict(rabo=[9]),np.unique(v[8:10,52:62,:3].reshape(-1,3),axis=0))
        a=dict(cima=['6666','7777','8888','9999'],dir=['9876','8765','7654','7543'],tras=['6666','5555','4444','3333'],frente=['9999']*4,baixo=['3333','4444','5555','7777']) if d==4 else \
          dict(cima=['666','777','999'],dir=['976','865','754'],tras=['666','555','444'],frente=['999']*3,baixo=['444','555','777'])
        return mescla(t,molde,dict(rabo=a),pelo(r))
    g='7654' if d==4 else '764'
    return mescla(t,molde,dict(rabo=dict(frente=['7'*d]*d,tras=['4'*d]*d,dir=[g]*d,cima=[k*d for k in g[::-1]],baixo=[k*d for k in g[::-1]])),pelo(r))
ad=lambda r:rabo_suave(adulto(r),r,COELHO)
fi=lambda f:lambda r:rabo_suave(f(r),r,COELHINHO)
def dourado(r):                                         # testa, focinho e patas no creme do proprio rabinho
    v=velho(r); W=np.unique(v[8:10,52:62,:3].reshape(-1,3),axis=0)
    return nariz(mescla(filhote(r),COELHINHO,dict(cabeca=dict(cima=['00000','00000','00600','00800'],frente=['00800','00700','05850','59995'],dir=['0000','0000','0000','4000'],baixo=['00000','05950','59995','99999']),
      corpo=dict(baixo=['4884']+['5995']*5,frente=['0440','5995','5995'],dir=['000000','000000','530000']),mao=[0,5,9],pe=[8]),W),r)
def coleira(r):                                         # faixa clara no ombro, como coelho holandes
    v=velho(r); W=np.unique(v[8:10,52:62,:3].reshape(-1,3),axis=0)
    return nariz(mescla(filhote(r),COELHINHO,dict(cabeca=dict(frente=['00000','00000','04940','49994'],baixo=['00000','05950','59995','99999']),
      corpo=dict(cima=['0000']*3+['4444','9999','9999'],dir=['994000','995000','999400'],frente=['9999']*3,baixo=['4884']+['5995']*3+['9999']*2),mao=[9],pe=dict(cima=['99','99','55'],frente=['99'],dir=['995'],tras=['55'],baixo=['99']*3)),W),r)
def monta(ops,linhas,nome,**k):
    im={}
    for r in {o[0] for o in ops.values()}: salvar(ad(r),f'{OUT}{r}-adulto.png')
    for n,(r,f,tx) in ops.items(): salvar(fi(f)(r),f'{OUT}{r}-{n}.png'); im[n]=(Image.open(f'{OUT}{r}-{n}.png'),tx)
    prancha(im,linhas,OUT+nome,lambda r:Image.open(f'{OUT}{r}-adulto.png'),COELHO,COELHINHO,ea=14,ef=22.5,antigo=(lambda r:Image.open(A+r+'.png'),COELHO_VELHO))
def rabos():                                            # antes e depois, de costas
    f=lambda t:ImageFont.truetype(FONTE,t); o=Image.new('RGB',(1500,860),(136,158,104)); d=ImageDraw.Draw(o); I=lambda a:Image.fromarray(np.rint(a).astype(np.uint8),'RGBA')
    d.text((20,16),'rabinho: antes',font=f(26),fill='white'); d.text((770,16),'agora',font=f(26),fill='white')
    d.rectangle((0,430,1500,860),fill=(122,143,92))
    for l,(r,fn,a,b) in enumerate((('brown',patinhas,6,9),('gold',pontas,8,10))):
        for x0,A_,B_,n in((0,adulto(r),fn(r),a),(750,ad(r),fi(fn)(r),b)):
            for m,x in((render(I(A_),COELHO,215,28,12),170),(render(I(B_),COELHINHO,215,28,17),390),(render(I(B_),COELHINHO,75,18,17),600)): o.paste(m,(int(x0+x-m.width/2),425+430*l-15-m.height),m)
            d.text((x0+20,60+430*l+(0 if l else 0)),str(n),font=f(44),fill='white')
    o.save(OUT+'coelho-rabos.png')
if __name__=='__main__':
    for n,r,f in((9,"brown",patinhas),(10,"gold",pontas)): salvar(ad(r),f"{OUT}{r}-adulto.png"); salvar(fi(f)(r),f"{OUT}{r}-{n}.png")
    rabos()
    monta({11:('toast',filhote,'igual ao adulto'),12:('toast',dourado,'risca na testa e patas creme'),13:('salt',filhote,'igual ao adulto'),14:('salt',coleira,'peito e patas claros')},[('toast',11,12),('salt',13,14)],'coelho-rodada4.png')
