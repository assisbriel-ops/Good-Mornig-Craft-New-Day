"""Filhotes escuros: potrinhos marrom, marrom escuro e preto, lhaminha marrom e coelho preto. Rodar na raiz do repositorio."""
import sys; sys.path[:0]=['/mnt/project-files/filhotes/cavalo','/mnt/project-files/filhotes/floresta/coelho','/mnt/project-files/filhotes/floresta']
from marcas1 import *
from potros3 import peso9
import coelho2 as c
OUT='/mnt/project-files/filhotes/escuros/'
FUNDO=((190,203,162),(176,190,148)); TXT=(38,46,28)
def painel(linhas,nome,h=600):
    """linhas=[(titulo,[(img,molde,yaw,escala,cx,base)],molde do filhote,escala,[(n,arquivo,texto)])]"""
    F=lambda t:ImageFont.truetype(FONTE,t); W=1640; o=Image.new('RGB',(W,h*len(linhas)),FUNDO[0]); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for l,(tit,ads,g,e,ops) in enumerate(linhas):
        y=l*h; d.rectangle((0,y,W,y+h),fill=FUNDO[l%2]); d.text((24,y+20),tit,font=F(24),fill=TXT)
        for im,m,yw,ea,cx,b in ads: cola(render(im,m,yw,20,ea),cx,y+b)
        for k,(n,arq,txt) in enumerate(ops):
            x=430+k*605; im=Image.open(arq).convert('RGBA')
            if g is POTRO: [im.paste((0,0,0,0),(0,q,24,q+1)) for q in(37,49)]
            d.text((x+10,y+8),str(n),font=F(46),fill=TXT); d.text((x+(55 if n<10 else 85),y+24),txt,font=F(23),fill=TXT)
            for yw,p,s,dx,b in((38,20,1,140,h-40),(0,8,.68,430,h-320),(90,8,.68,335,h-40),(215,26,.68,520,h-40)): cola(render(im,g,yw,p,e*s),x+dx,y+b)
    o.save(OUT+nome)
A_=lambda a:Image.open(a).convert('RGBA'); I=lambda a:Image.fromarray(np.rint(a).astype(np.uint8),'RGBA')
def olhos(t,k):                                          # olhos e narinas no lugar certo, depois da pintura
    f=adulto(k)[0]; m=base(); cor=dict(E=f['E'][0],n=f['n'][0])
    if k=='black': pb=np.unique(abrir(H+'horse_gray.png')[...,:3][abrir(H+'horse_gray.png')[...,3]>0],axis=0); pb=pb[lum(pb)>=.24]; cor=dict.fromkeys('En',pb[lum(pb).argmin()])   # no preto, o tom mais escuro do cavalo cinza
    q=[z for z in POTRO if z['n']=='cabeca'][0]
    for F,((u,v),(w,h),o,di,dj,n) in enumerate(faces(q)):
        for j in range(h):
            for i in range(w):
                c_=m('cabeca',o+di*(i+.5)+dj*(j+.5),F,i,j)[0]
                if c_ in cor: t[v+j,u+i,:3]=cor[c_]
    return t
def solto(t,k,leite,peso):                               # degrade sem proteger cor nenhuma: os olhos voltam depois
    a=potros2.adulto; potros2.adulto=lambda c_:({'E':[(-1,)*3],'n':[(-1,)*3]},0)
    try: return olhos(degrade(t,leite,cor=k,peso=peso),k)
    finally: potros2.adulto=a
def clareia(m,x): return lambda k,p,f,i,j:(lambda a:(a[0],a[1]+x) if k=='cabeca' and a[0] in 'ON' else a)(m(k,p,f,i,j))   # carinha um tico mais clara, para o olho aparecer
def capuz(foc,esc,ore,pe):                               # cabeca toda escura, como a da mae, descendo em degrade pelo pescoco
    b=marcas(foc,esc,ore,pe)
    def m(k,p,F,i,j):
        if k=='orelha': return [(ore,.95)]
        if k=='pescoco': return [(foc,.88 if F==4 else float(np.interp(p[1],(13.5,18.5),(0,.88))))]
        return b(k,p,F,i,j)
    return m
def retoque(t,n):                                        # lhaminha: rabinho sem pixel solto; no 7, narinas e boca da mae
    O=np.unique(lhamas1.faml('brown')[0]['O'],axis=0); q={z['n']:z for z in LHAMINHA}
    (u,v),(w,h),*_=faces(q['corpo'])[3]
    for j in(2,3,4):
        for i in range(w):
            if lum(t[v+j,u+i,:3][None])[0]<.32: t[v+j,u+i,:3]=O[np.argsort(abs(lum(O)-.35))[(i+j)%5]]
    if n==7:
        a=abrir(LL+'brown.png'); (u,v),*_=faces(q['focinho'])[0]
        t[v,u,:3]=t[v,u+2,:3]=a[10,9,:3]; t[v+2,u+1,:3]=a[12,10,:3]
    return t
def mult(p,cab,resto): return lambda k,*a:p(k,*a)*(cab if k=='cabeca' else resto)
def smoking(r):                                         # focinho, barriga e patas no cinza claro do coelho malhado
    import coelho3 as c3
    W=c3.cinzas(.60,.70)
    return c.nariz(c.mescla(c.filhote(r),c.COELHINHO,dict(cabeca=dict(frente=['00000','00000','05850','59995'],dir=['0000','0000','0000','4000'],baixo=['00000','05950','59995','99999']),
      corpo=dict(baixo=['4884']+['5995']*5,frente=['0440','5995','5995'],dir=['000000','000000','530000']),mao=[0,5,9],pe=[9]),W),r)
if __name__=='__main__':
    mel=px('llama/creamy.png',(.62,.80),(.05,.14)); lm=oklab(mel); q=np.hypot(lm[:,1],lm[:,2]); mel=mel[q>np.quantile(q,.6)]; can=np.unique(adulto('brown')[0]['O'],axis=0); lc=oklab(can); can=can[(lc[:,0]>.45)&(np.hypot(lc[:,1],lc[:,2])>.085)]
    cz=adulto('gray')[0]['O']; cz=cz[lum(cz)>.50]; print(len(mel),len(can),len(cz))
    P={1:('brown',pinta('brown',base())),2:('brown',solto(pinta('brown',base(),suave=.1),'brown',mel,peso=mult(peso,.8,.62))),
       3:('darkbrown',pinta('darkbrown',base())),4:('darkbrown',solto(pinta('darkbrown',base(),suave=.1),'darkbrown',can,peso=mult(peso,.9,.85))),
       5:('black',olhos(pinta('black',clareia(base(),.035)),'black')),6:('black',solto(pinta('black',base(),suave=.1),'black',cz,peso=mult(peso9,.9,.9)))}
    g={}
    for n,(k,t) in P.items(): g[n]=f'{OUT}potro-{k}-{n}.png'; salvar(t,g[n])
    potros2.BICHOS[:]=['llama/*.png','cow/*.png','camel/*.png']; fam0=lhamas1.faml
    def semescuro(k):                                    # sem o quase preto da sombra da barriga, que vira pixel solto
        a,b=fam0(k); a['O']=a['O'][lum(a['O'])>.29]; return a,b
    lhamas1.faml=semescuro
    f,_=faml('brown'); w,_=faml('white'); br=oklab(w['O']); br=br[br[:,0]>np.quantile(br[:,0],.8)].mean(0)
    O=oklab(f['O']); esc=O[O[:,0]<np.quantile(O[:,0],.05)].mean(0)
    for n,m in((7,capuz(med(f['foc']),esc,med(f['ore']),med(f['pe']))),(8,marcas(br,esc,med(f['ore']),br,.85,6))): g[n]=f'{OUT}lhama-brown-{n}.png'; salvar(retoque(pintal('brown',m),n),g[n])
    ad=c.ad('black'); salvar(ad,OUT+'coelho-black-adulto.png')
    for n,fn in((9,c.filhote),(10,smoking)): g[n]=f'{OUT}coelho-black-{n}.png'; salvar(c.fi(fn)('black'),g[n])
    cav=lambda k:[(A_(H+f'horse_{k}.png'),CAVALO,38,12.1,215,560)]
    painel([('marrom, adulto atual',cav('brown'),POTRO,12.8,[(1,g[1],'igual à mãe'),(2,g[2],'barriga e focinho cor de mel')]),
            ('marrom escuro, adulto atual',cav('darkbrown'),POTRO,12.8,[(3,g[3],'igual à mãe'),(4,g[4],'barriga e focinho cor de canela')])],'prancha1.png')
    painel([('preto, adulto atual',cav('black'),POTRO,12.8,[(5,g[5],'igual à mãe'),(6,g[6],'carinha e patas prateadas')]),
            ('lhama marrom, adulta atual',[(A_(LL+'brown.png'),LHAMA,38,11.5,210,560)],LHAMINHA,13.2,[(7,g[7],'igual à mãe'),(8,g[8],'carinha e patas de leite')])],'prancha2.png')
    painel([('adulto no molde novo',[(I(ad),c.COELHO,38,15,205,380),(A_(c.A+'black.png'),c.COELHO_VELHO,38,8,105,560),(I(ad),c.COELHO,215,8.5,300,560)],c.COELHINHO,22,[(9,g[9],'igual ao adulto'),(10,g[10],'barriguinha e patas claras')])],'prancha3.png')
