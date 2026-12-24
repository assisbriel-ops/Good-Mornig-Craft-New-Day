# Prateleiras (1.21.9), rodada 1: conceitos 1 a 3 no carvalho. Rodar na raiz do repo.
# Folha 32x32 do jogo: frente (0..15,0..15), costas/lados/topo (16..31,0..15; o topo le as linhas 7 a 11),
# ligada com redstone: esquerda+direita (linhas 16..23), meio e sozinha (24..31).
import sys,os,json;sys.path[:0]=['tools',os.path.dirname(os.path.abspath(__file__)),'/mnt/project-files/atril']
from gm_tools import *; from gm_tools import _img,_f
from mc3d import render
OUT='/mnt/project-files/prateleiras/';B_='assets/minecraft/textures/block/'
MADEIRAS=['oak','spruce','birch','jungle','acacia','dark_oak','mangrove','cherry','pale_oak','bamboo','crimson','warped']
def tab(m):
    p=B_+m+'_planks.png'
    return abrir(p if os.path.exists(p) else 'proximas/1.21.4/'+p)[:16]
def tons(m):                                # escada de tons da tabua: 0 = fresta, 1 = luz
    l=oklab(tab(m)[...,:3]).reshape(-1,3);l=l[np.argsort(l[:,0])];q=[l[int(a*256):max(int(b*256),int(a*256)+1)].mean(0) for a,b in((0,.06),(.06,.16),(.16,.3),(.3,.45),(.45,.6),(.6,.75),(.75,.88),(.88,.96),(.96,1))]
    return np.array(q)
def pinta(V,m,fundo):                       # V 0..1; fundo = interior, na sombra
    q=tons(m);x=np.linspace(0,1,len(q));l=np.stack([np.interp(V,x,q[:,i]) for i in range(3)],-1)
    med=q[4,0];alvo=max(med*.50,.185);v=np.clip(V,0,1)
    d=np.stack([alvo+(v-.4)*.11,np.full(V.shape,q[2,1]*.7),np.full(V.shape,q[2,2]*.7)],-1)
    l=np.where(fundo[...,None],d,l);return np.dstack([np.clip(np.rint(rgb(l)),0,255),np.full(V.shape,255.)])
def grao(h,w,s,deitado=True):               # fibra em tracos, correndo no comprimento da peca
    r=np.random.default_rng(s);g=r.normal(0,1,(h,w));e=1 if deitado else 0
    g=(g+np.roll(g,1,e)+.6*np.roll(g,2,e))/1.55;return g*.055+r.normal(0,.05,(h,1) if deitado else (1,w))
FERRO=np.array([[168,168,168],[128,128,128]],float)
def base(s):
    V=np.zeros((32,32));F=np.zeros((32,32),bool)
    V[:16,16:]=.62+grao(16,16,s)            # costas: tres tabuas deitadas
    V[6,16:]=V[12,16:]=.10+grao(1,16,s+1)[0]*.6
    for y in(0,7,13): V[y,16:]+=.12
    for y in(5,15): V[y,16:]-=.12
    V[11,16:]+=.16                          # quina da frente do topo
    for x,y in((25,1),(20,13),(20,14),(20,15),(25,2),(25,3),(25,4),(25,5)): V[y,x]=.2
    return V,F
def regua(V,y,s,x0=0,x1=16):                # tabua da frente, 4 de altura
    V[y:y+4,x0:x1]=.60+grao(4,x1-x0,s);V[y,x0:x1]+=.24;V[y+3,x0:x1]-=.26
def vao(V,F,y,x0,x1,h,s,luz=True):          # abertura funda: sombra em cima e a esquerda
    V[y:y+h,x0:x1]=.45+grao(h,x1-x0,s)*1.2;F[y:y+h,x0:x1]=True;V[y,x0:x1]-=.35;V[y+1,x0:x1]-=.12;V[y+1:y+h,x0]-=.18
LIG=[(16,0,1,16),(16,16,0,15),(24,0,0,16),(24,16,1,15)]     # y,x, comeco e fim do vao em cada painel ligado
def nichos(m,s=11):
    V,F=base(s);regua(V,0,s+2);regua(V,12,s+3);V[4:12,:16]=.55+grao(8,16,s+4,False)
    for i,x in enumerate((1,6,11)): vao(V,F,4,x,x+4,8,s+5+i)
    for x in(0,5,10,15): V[4,x]-=.1
    for k,(y,x,a,b) in enumerate(LIG): V[y:y+8,x:x+16]=.55+grao(8,16,s+9+k,False);vao(V,F,y,x+a,x+b,8,s+14+k)
    o=pinta(V,m,F);lat=abrir(B_+'chiseled_bookshelf_empty.png')
    for x in(1,7,13): o[13,x:x+2]=lat[7,2:4]           # plaquinha de latao da nossa estante entalhada
    return o
def suporte(m,s=41):
    V,F=base(s);regua(V,0,s+2);regua(V,12,s+3);G=np.zeros((32,32))
    def costas(y,x,sd):
        V[y:y+8,x:x+16]=.30+grao(8,16,sd);V[y,x:x+16]=.02;V[y+1,x:x+16]=.12;V[y+4,x:x+16]=.04;V[y+5,x:x+16]+=.08
    costas(4,0,s+4)
    for x in(0,15):                                 # mao francesa nas pontas
        V[4:12,x]=.62+grao(8,1,s+6,False)[:,0]
    for x,d in((1,1),(14,-1)): V[4:6,x]=.55;V[4,x+d]=.5;V[6,x]=.05
    for k,(y,x,a,b) in enumerate(LIG):
        costas(y,x,s+9+k)
        if a: V[y:y+8,x]=.62;V[y:y+2,x+1]=.55;V[y,x+2]=.5
        if b==15: V[y:y+8,x+15]=.62;V[y:y+2,x+14]=.55;V[y,x+13]=.5
    o=pinta(V,m,F)
    for y in(1,13):
        for x in(1,14): o[y,x,:3]=FERRO[0];o[y+1,x,:3]*=.8
    return o
def caixote(m,s=71):
    V,F=base(s)
    for y in(0,12):
        V[y:y+4,:16]=.60+grao(4,16,s+y);V[y,:16]+=.22;V[y+3,:16]-=.22
    def ripas(y,x,sd,a,b):
        V[y:y+8,x:x+16]=.26+grao(8,16,sd);F[y:y+8,x:x+16]=False
        for k in(0,3,6): V[y+k,x:x+16]=.3+np.random.default_rng(sd+k).normal(0,.16,16);F[y+k,x:x+16]=True
        V[y,x:x+16]=.0
        for k in(1,4,7): V[y+k,x:x+16]+=.14
    ripas(4,0,s+4,0,0)
    def poste(x,y0,y1,sd): V[y0:y1,x:x+2]=.66+grao(y1-y0,2,sd,False);V[y0:y1,x+(1 if x%16==0 else 0)]-=.0;F[y0:y1,x:x+2]=False
    for x,q in((0,1),(14,15)): poste(x,0,16,s+7+x);V[:16,q]-=.2;V[0,x:x+2]+=.15
    for k,(y,x,a,b) in enumerate(LIG):
        ripas(y,x,s+9+k,a,b)
        if a: poste(x,y,y+8,s+20+k);V[y:y+8,x+1]-=.2
        if b==15: poste(x+14,y,y+8,s+25+k);V[y:y+8,x+15]-=.2
    o=pinta(V,m,F)
    for y in(1,13):
        for x in(0,15): o[y,x,:3]=FERRO[0];o[y+1,x,:3]=o[y+1,x,:3]*.82
    return o
# ---- o bloco no jogo
M=OUT+'modelos/template_shelf_'
def modelo(folha,itens=(),dx=0,parte='unpowered'):
    els=[]
    for p in('body',parte):
        for e in json.load(open(f'{M}{p}.json'))['elements']:
            e=json.loads(json.dumps(e));e['from'][0]+=dx;e['to'][0]+=dx
            for f in e['faces'].values(): f['texture']=folha
            els.append(e)
    for i,n in enumerate(itens):              # o jogo mostra cada item com 1/4 de bloco, no meio do vao
        if n: c=(13,8,3)[i]+dx;els.append({'from':[c-2,6,12],'to':[c+2,10,12],'faces':{'north':{'texture':'i:'+n}}})
    return els
def busca(folhas):
    def t(n): return folhas[n] if n in folhas else abrir('assets/minecraft/textures/item/'+n[2:]+'.png')
    return t
def parede(m,x0,x1,y0,y1):
    return [{'from':[x,y,16],'to':[x+16,y+16,32],'faces':{'north':{'texture':'P'+m}}} for x in range(x0,x1,16) for y in range(y0,y1,16)]
CON=[('1 · Nichos','irmã da nossa estante entalhada',nichos),('2 · Tábua na parede','aberta, com apoio e prego de ferro',suporte),('3 · Caixote de feira','ripas com fresta e cantos pregados',caixote)]
if __name__=='__main__':
    van=abrir('/mnt/project-files/prateleiras/vanilla/oak_shelf.png')
    cols=[('Vanilla','o que aparece hoje',lambda m:abrir(f'/mnt/project-files/prateleiras/vanilla/{m}_shelf.png'))]+CON
    C=400;P=Image.new('RGB',(C*4+20,1300),(90,112,80));d=ImageDraw.Draw(P)
    for i,(n,s,f) in enumerate(cols):
        X=10+i*C;d.text((X+10,14),n,font=_f(26),fill='white');d.text((X+10,48),s,font=_f(16),fill='#E3E8DA')
        fo={m:f(m) for m in MADEIRAS};fo.update({'P'+m:tab(m) for m in MADEIRAS})
        if i:
            for m in('oak',): _img(fo[m]).save(OUT+f'{m}-{i}.png')
        t=busca(fo);it=('apple','clock_00','bread')
        P.paste(render(modelo('oak',it),t,28,24,17,390,centro=(8,8,12)),(X,75))
        w=parede('oak',-16,32,0,16)
        P.paste(render(w+modelo('oak',('book','','potion'),16)+modelo('oak',(),0)+modelo('oak',('','honey_bottle',''),-16),t,18,18,7.6,390,centro=(8,8,14)).crop((0,95,390,295)),(X,470))
        P.paste(render(w+modelo('oak',('iron_pickaxe','iron_axe','iron_shovel'),16,'left')+modelo('oak',('iron_sword','','bow'),0,'center')+modelo('oak',('carrot','apple','bread'),-16,'right'),t,18,18,7.6,390,centro=(8,8,14)).crop((0,95,390,295)),(X,710))
        for k,m in enumerate(('spruce','birch','cherry','pale_oak','dark_oak','warped')):
            P.paste(render(modelo(m),t,28,24,6.4,190,centro=(8,8,12)).crop((30,20,160,170)),(X+k%3*130,960+k//3*170))
    for y,s in((452,'Lado a lado'),(692,'Ligadas com redstone, viram uma só'),(932,'Em outras madeiras')): d.text((20,y),s,font=_f(18),fill='#FFE08A')
    P.save(OUT+'prateleira-rodada1.png')
