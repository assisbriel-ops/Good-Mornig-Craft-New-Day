"""Jardim Palido (3), rodada 3: o que faltava na madeira palida (5 a 9). So muda a cor dos desenhos aprovados. Rodar na raiz do repo."""
import sys,os
P_='/mnt/project-files/';sys.path[:0]=[P_+'ajustes/cercas',P_+'revisor-entd/ferramentas','tools']
import cercas3 as C3,portao2 as P2,portao3 as P3
from cercas1 import cerca,mover,CUBO,render
from gm_tools import *;from gm_tools import _img,_f
import ent3d as E,json
J=P_+'jardim-palido/restante/';A='assets/minecraft/textures/';X4='proximas/1.21.4/'+A;PL=P_+'choupo/placa-10/'
tab=abrir(X4+'block/pale_oak_planks.png');casca=abrir(X4+'block/pale_oak_log.png')
lt=oklab(tab).reshape(-1,3);MED=np.median(lt[:,0]);o_=np.argsort(lt[:,0]);Lx=lt[o_,0]+np.arange(256)*1e-7
sm=lambda v:np.convolve(np.pad(v,12,mode='edge'),np.ones(25)/25,'valid')
ka,kb=sm(lt[o_,1]),sm(lt[o_,2])
def cor(L):                                    # cor da propria tabua para cada claridade
    L=np.minimum(L,.95);k=1+.4*np.clip(Lx[0]-L,0,.3)/.3
    return np.clip(np.rint(rgb(np.dstack([L,np.interp(L,Lx,ka)*k,np.interp(L,Lx,kb)*k]))),0,255)
def vestir(a,fixo,med,g=1.,piso=0):
    o=a.copy();m=(a[...,3]>0)&~fixo;L=oklab(a)[...,0];o[m,:3]=cor(np.maximum(MED+(L-med)*g,piso))[m];return o
igual=lambda a,b:(a==b).all(-1)
bL=lambda n:np.median(oklab(abrir(caminho(n)))[...,0])
BET=bL('block/birch_planks');S={}
# 5 cerca e portao: recorte literal da tabua, como em todas
ant=[(m,m.T) for m in(C3,P2,P3)]
for m,_ in ant: m.T=lambda n:tab
S['1.21.4/block/pale_oak_fence'],S['1.21.4/block/pale_oak_fence_gate']=C3.folha3('x',82),P3.folha88('x')
for m,t in ant: m.T=t
# 6 placas: as do choupo (10), estaca e viga na mesma madeira
OK='proximas/26.2/'+A
for n,ref,d in(('block/%s_sign',OK,'26.2'),('block/%s_hanging_sign',OK,'26.2'),('gui/signs/%s',OK,'26.2'),('gui/hanging_signs/%s',A,'1.21.4'),('item/%s_sign',A,'1.21.4'),('item/%s_hanging_sign',A,'1.21.4')):
    a=abrir(PL+n%'poplar'+'.png');S[d+'/'+n%'pale_oak']=vestir(a,igual(a,abrir(ref+n%'oak'+'.png')),.905,1.25,.44)
for n in('entity/signs/%s','entity/signs/hanging/%s'):
    a=abrir(caminho(n%'birch'));S['1.21.4/'+n%'pale_oak']=vestir(a,igual(a,abrir(caminho(n%'cherry'))),BET,.95,.60)
# 7 barcos
for n in('entity/boat/%s','entity/chest_boat/%s','item/%s_boat','item/%s_chest_boat'):
    a=abrir(caminho(n%'birch'));S['1.21.4/'+n%'pale_oak']=vestir(a,igual(a,abrir(caminho(n%'cherry'))),BET,.95)
# 8 coracao seco (1.21.5): as costelas sem seiva
for n in('creaking_heart','creaking_heart_top'):
    a=abrir(X4+f'block/{n}.png');L,C,H=lch(a);m=C>.03;o=a.copy();g=np.median(oklab(casca).reshape(-1,3),0);l=L[m]
    N=.265+.055*(L-l.min())/(l.max()-l.min());v=np.clip(np.rint(rgb(np.dstack([N,np.full(L.shape,g[1]),np.full(L.shape,g[2])]))),0,255);o[m,:3]=v[m];S['1.21.5/block/'+n]=o
# 9 paleta de enfeite de resina: 4 degraus do bloco de resina + 4 de grao, como nas outras
R=rampa(abrir(X4+'block/resin_block.png'),9);l=oklab(R[None])[0];q=np.argsort(l[:,0]);hi=min(l[-1,0]+.02,.80)
al=np.array([hi-.055*i for i in range(4)]+[hi-.018,hi-.04,hi-.085,hi-.125])
r=np.zeros((1,8,4));r[...,3]=255
r[0,:,:3]=np.clip(np.rint(rgb(np.dstack([al]+[np.interp(al,l[q,0],l[q,k]) for k in(1,2)]))),0,255)[0];S['1.21.4/trims/color_palettes/resin']=S['26.3/palettes/trim/resin']=r
if __name__=='__main__':
    for n,a in S.items():
        v,f=n.split('/',1);p=J+f'{v}/{f}.png';os.makedirs(os.path.dirname(p),exist_ok=True);_img(a).save(p)
        w=vanilla(f,v)
        if w is None or w.shape!=a.shape: print('molde',n,a.shape,None if w is None else w.shape)
    print(hexs(r[0]))
    W=Image.new('RGB',(1600,1500),'#6B7D5C');D=ImageDraw.Draw(W);T=lambda x,y,t,z=26:D.text((x,y),t,font=_f(z),fill='white')
    T(25,14,'O que faltava do carvalho pálido: posso salvar 5 a 9?',38)
    T(25,76,'5 · Cerca e portão, igual às outras madeiras')
    musgo=abrir(X4+'block/pale_moss_block.png');M='assets/minecraft/models/block/gm_fence_gate';gate=lambda t:json.load(open(M+t+'.json'))['elements'];L=[]
    def bl(x,y,z,t): e=mover(CUBO,x*16,z*16,t);e['from'][1]+=y*16;e['to'][1]+=y*16;return e
    for x in range(7):
        for z in(-1,0,1): L.append(bl(x,-1,z,'#g'))
    for y in(0,1): L+=[bl(6,y,0,'#l'),bl(0,y,0,'#p')]
    for x in(5,3,1): L+=[mover(e,x*16,0,'#c') for e in cerca('ew')]
    L+=[mover(e,64,0,'#q') for e in gate('')]+[mover(e,32,0,'#q') for e in gate('_open')]
    tx={'#c':S['1.21.4/block/pale_oak_fence'],'#q':S['1.21.4/block/pale_oak_fence_gate'],'#p':tab,'#l':casca,'#g':musgo}
    im=render(L,lambda k:tx[k],18,17,9.1,1060,fundo=(169,184,189),centro=(56,10,8));W.paste(im.crop((10,345,1050,725)),(25,115))
    def slot(a,x,y,z=128,f='#8B8B8B',e=None):
        D.rectangle((x,y,x+z+15,y+z+15),fill=f);q=_img(a);k=e or z//max(q.size);q=q.resize((q.width*k,q.height*k),0);W.paste(q,(x+(z+16-q.width)//2,y+(z+16-q.height)//2),q)
    T(1090,76,'8 · Coração seco (sem seiva)')
    for i,(n,b) in enumerate((('creaking_heart','creaking_heart'),('creaking_heart_top','creaking_heart_top'))):
        slot(S['1.21.5/block/'+n],1090+i*240,115,208);slot(abrir(X4+f'block/{b}.png'),1090+i*240,360,128)
    T(1090,512,'embaixo: o aprovado, com seiva',18)
    T(25,520,'6 · Placas, tudo na mesma madeira, como a do choupo')
    slot(S['26.2/gui/signs/pale_oak'],25,560,320,'#A9B8BD',12);slot(S['1.21.4/gui/hanging_signs/pale_oak'],381,560,320,'#A9B8BD',18)
    slot(S['1.21.4/item/pale_oak_sign'],737,560,144);slot(S['1.21.4/item/pale_oak_hanging_sign'],737,736,144)
    for i,a in enumerate((abrir(PL+'item/poplar_sign.png'),abrir(caminho('item/birch_sign')))): slot(a,917,560+i*176,144)
    T(737,904,'ao lado do choupo e da bétula',18)
    T(1110,560,'9 · Enfeite de armadura em resina')
    for i,c in enumerate(r[0]): D.rectangle((1110+(i%4)*110,600+(i//4)*110,1110+(i%4)*110+106,600+(i//4)*110+106),fill=tuple(int(k) for k in c[:3]))
    T(25,945,'7 · Barco e barco com baú')
    for i,d in enumerate(('boat','chest_boat')):
        a=S[f'1.21.4/entity/{d}/pale_oak'];D.rectangle((25+i*560,985,565+i*560,1465),fill='#A9B8BD')
        q=E.render([(f'{d}/birch',a.astype('uint8'))],40,28,13,sem=('water_patch',));q=q.crop(q.getbbox());k=min(520/q.width,460/q.height,1);q=q.resize((int(q.width*k),int(q.height*k)),0) if k<1 else q
        W.paste(q,(295+i*560-q.width//2,1225-q.height//2),q)
        slot(S[f'1.21.4/item/pale_oak_{d}'],1150,985+i*200,160);slot(abrir(caminho(f'item/birch_{d}')),1350,985+i*200,160)
    T(1150,1390,'ao lado da bétula',18);W.save(J+'../restante-rodada1.png')
