"""Picole refeito (19 a 21) e cristal de gelo (22 e 23). Rodar de dentro do repositorio."""
import sys; sys.path[:0]=['tools/gelo']; sys.dont_write_bytecode=True
from rodada5 import *
PK=pal(T_+'block/pink_wool.png'); RD=pal(T_+'block/red_wool.png')
CO.update({'1':(PK,.80),'2':(PK,.72),'3':(RD,.58),'4':(RD,.50),'5':(RD,.42),'.':None})
def escreve(ls,w=18):
    t=np.zeros((w,w,4))
    for j,s in enumerate(ls):
        for i,k in enumerate(s):
            if k!='.': t[j,i]=[*c_(*CO[k]),255]
    return img(t)
def vota(f,w,k=8):                                       # f(x,y)->letras; cada pixel fica com a letra mais votada
    g=(np.arange(w*k)+.5)/k; X,Y=np.meshgrid(g,g); L=f(X,Y).reshape(w,k,w,k).transpose(0,2,1,3).reshape(w,w,-1); o=[]
    for j in range(w):
        s=''
        for i in range(w): a,n=np.unique(L[j,i],return_counts=True); d=dict(zip(a,n)); s+='.' if d.get('.',0)>k*k*.5 else max((q for q in d if q!='.'),key=d.get)
        o.append(s)
    return o
def picole(ang,cx,cy,hw,alto,baixo,cabo,sabor=False,mordida=None):
    def f(X,Y):
        a=np.radians(ang); x,y=X-cx,cy-Y; u=x*np.cos(a)-y*np.sin(a); v=x*np.sin(a)+y*np.cos(a); L=np.full(X.shape,'.')
        L[(abs(u)<1.5)&(v>cabo)&(v<baixo+.5)]='m'; L[(u>.35)&(u<1.5)&(v>cabo)&(v<baixo+.5)]='M'
        r=hw*.8; q=np.hypot(np.maximum(abs(u)-(hw-r),0),np.maximum(v-(alto-r),0)); c=(q<r)&(v>baixo)&(v<alto)&~((abs(u)>hw-.7)&(v<baixo+.7))
        if mordida: mu,mv,mr=mordida; dm=np.hypot(u-mu,v-mv); c&=dm>mr
        esc='I','i','j','b'
        quente='1','2','3','4'
        for g,e in((None,esc),(sabor,quente)):
            z=c if g is None else c&(v>1.6+.8*np.sin(u*1.5)) if g else np.zeros_like(c)
            L[z]=e[1]; L[z&((u<-hw+1.5)|(q>r-1.2)&(u<1))]=e[0]; L[z&(u>hw-2.4)]=e[2]; L[z&(u>hw-1.2)]=e[3]
            if g is None or not sabor: L[z&(abs(u+.1)<.62)&(v>baixo+2.2)&(v<alto-3.6)]=e[2]
        L[c&(v<baixo+1.1)]='b'
        if mordida: L[c&(dm<mr+1.0)]='N'
        return L
    return [list(s) for s in vota(f,18)]
def poe(g,pts):
    for x,y,k in pts: g[y][x]=k
    return [''.join(s) for s in g]
P19=poe(picole(33,9.2,8.6,4.5,8,-3.6,-9.6,mordida=(4.6,6.0,3.1)),[])
P20=poe(picole(33,9.2,8.6,4.5,8,-3.6,-9.6,sabor=True),[])
P21=['.....NNNNNN.......','...NNNNNNNNNN.....','..NNNNNNNNNNNN....','..NnNNNnNNnNNn....','..InnNiinniniij...','..Iiiiiiiiiiijb...','..Iiddiiiiddijb...','..Iiiiddddiiijb...'.replace('dddd','iiii'),'..IxxiiiiiixxjB...'.replace('B','b'),'..Iiidididiiijb...','..Iiiidididiijb...','..Iiiiiiiiiijjb...','..jjjjjjjjjjbbb...','..b.jbmmMMbj.b....','..b...mmMM...b....','......mmMM........','......mmMM........','.......mM.........']
PIC={19:(P19,'inclinado e mordido'),20:(P20,'de morango, congelado'),21:(P21,'com frio')}
# ---------------------------------------------------------------- cristal de gelo
def pontas():
    """feixe de pontas gordinhas, a forma do nosso pingente virada para cima: (x da base, x da ponta, topo, meia largura, tom)"""
    fe=[(4.6,2.6,7.2,1.9,-.05),(11.6,13.6,5.8,2.0,-.05),(8.2,8.6,.8,2.7,0),(2.9,1.2,11,1.7,.0),(6.0,5.2,8.2,1.9,.012),(10.9,11.6,9.0,2.0,.012),(13.6,15.0,11.6,1.6,0)]
    t=np.zeros((16,16,4)); R=np.random.default_rng(4)
    for xb,xt,y0,hw,tom in fe:
        for y in range(16):
            v=(y+.5-y0)/(16-y0)
            if v<=0: continue
            w=max(hw*min(1,.20+1.35*v**.75),.55); c=xt+(xb-xt)*v
            for x in range(16):
                u=(x+.5-c)/w
                if abs(u)>1: continue
                L=.965-.075*(u+1)**1.15-.06*max(v-.45,0)+tom; p=GL if L>.90 else ICE
                nv=max(0,1-v/.30)
                if nv>.45: p,L=SN,.985+tom*.4-.02*(u+1)
                t[y,x]=[*c_(p,L+R.normal(0,.006)),255]
    return img(t)
def citrino():
    """mesma forma do citrino da GM (block/amethyst_cluster), nas cores do gelo, com as pontas de neve"""
    g=abrir(T_+'block/amethyst_cluster.png'); op=g[...,3]>128; o=oklab(g[...,:3].reshape(-1,3)).reshape(16,16,3)[...,0]; a,b=np.percentile(o[op],(3,97)); t=np.zeros((16,16,4)); R=np.random.default_rng(3)
    for y,x in np.argwhere(op):
        q=np.clip((o[y,x]-a)/(b-a),0,1); L=.76+.18*q+(.045 if x and not op[y,x-1] else 0)-(.05 if x<15 and not op[y,x+1] else 0); topo=next((k for k in range(1,4) if y-k<0 or not op[y-k,x]),9); ponta=topo<=2 and (y<4 or x<4 or x>11)
        t[y,x]=[*(c_(SN,.97-.03*(topo-1)) if ponta else c_(GL if L>.9 else ICE,L+R.normal(0,.007))),255]
    return img(t)
CRI={22:(pontas,'pontas gordinhas, primo do nosso pingente'),23:(citrino,'irmão do nosso citrino')}
def cruz(im,y,p,e):                                      # planta em cruz, como no jogo
    c=[dict(n='a',o=(0,0,-.001),s=(16,16,0),uv=(0,0))]; return im
if __name__=='__main__':
    ft=lambda s:ImageFont.truetype(FONTE,s); W=1720; o=Image.new('RGB',(W,1010),(74,96,112)); d=ImageDraw.Draw(o); d.rectangle((0,450,W,1010),fill=(58,66,78)); T=lambda x,y,s,f=26:d.text((x,y),s,font=ft(f),fill='white')
    cel=lambda im,x,y,e:(lambda q:o.paste(q,(x,y),q))(im.resize((im.width*e,im.height*e),0)); fundo=lambda x,y,s,c:d.rectangle((x,y,x+s,y+s),fill=c); CL,ES=(198,198,198),(43,43,43)
    T(24,22,'16, o anterior'); fundo(24,80,228,CL); cel(ic(PICO),30,86,12)
    for k,(n,(l,t)) in enumerate(PIC.items()):
        x=330+k*460; i=escreve(l); i.save(f'{E_}freezing-{n}.png'); T(x,8,str(n),48); T(x+75,26,t); fundo(x,80,300,CL); cel(i,x+6,86,16); fundo(x+312,80,96,CL); cel(i,x+324,92,4); fundo(x+312,186,96,ES); cel(i,x+324,198,4)
    T(24,472,'do jogo'); cel(Image.open(VJ+'block/ice_crystal.png').convert('RGBA'),24,520,12); T(24,740,'família na GM'); cel(Image.open(T_+'block/amethyst_cluster.png').convert('RGBA'),24,785,6)
    for k,n in enumerate(('base','tip')): cel(Image.open(f'proximas/26.4/{T_}block/icicle_{n}.png').convert('RGBA'),145,785+k*96,6)
    neve=Image.open(T_+'block/snow.png').convert('RGBA'); gc=Image.open(T_+'block/packed_ice.png').convert('RGBA')
    for k,(n,(f,t)) in enumerate(CRI.items()):
        x=330+k*700; i=f(); i.save(f'/mnt/project-files/gelo/cristal/ice_crystal-{n}.png'); T(x,458,str(n),48); T(x+75,476,t); cel(i,x,540,20)
        for q in range(4): cel(gc if q%2 else neve,x+350+q*72,860,4.5 if 0 else 4) if 0 else cel(gc if q in(1,2) else neve,x+350+q*64,860,4)
        cel(i,x+350,796,4); cel(i,x+478,796,4); fundo(x+350,560,84,(139,139,139)); cel(i,x+360,570,4); T(x+445,585,'no inventário',20); T(x+350,935,'no chão da caverna',20)
    o.save('/mnt/project-files/gelo/picole-e-cristal-rodada6.png')
