import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']
from gm_tools import *; from render3d import *
OUT='/mnt/project-files/filhotes/patinho/'
real=caminho('entity/chicken'); branco='proximas/1.21.5/assets/minecraft/textures/entity/chicken/temperate_chicken.png'
ad=abrir(real); L,C,H=lch(ad); op=opaco(ad)
corpo=np.zeros(op.shape,bool); corpo[9:23,:38]=True
R=lambda m,n=6: rampa(ad,n,mascara=m&op)
bico=np.zeros(op.shape,bool); bico[0:4,14:26]=True; perna=np.zeros(op.shape,bool); perna[0:8,26:38]=True
OLHO=tuple(int(v) for v in ad[4,7,:3])   # olho do pato-real
r={'a':R((bico|perna)&(L>.76)&(C>.08)),                    # amarelo claro do bico e da perna
   'c':R(corpo&(L>.78)),                                     # branco do pato-real
   'm':R(corpo&(H<80)&(C>.04)&(L>.43)&(L<.56)),              # marrom das penas
   'p':R(corpo&(H>100)&(H<140)&(L<.48))}                     # preto das penas
for k,v in r.items(): print(k,hexs(v))
bi=R(bico); pe=R(perna&(C>.06))
def monta(topo,baixo,faixa,asa):
    """letra = material, numero = degrau 0 (escuro) a 5 (claro); K = olho"""
    a=np.zeros((16,16,4)); 
    def p(x,y,s):
        for i,t in enumerate(s.split()): a[y,x+i]=[*(OLHO if t=='K' else r[t[0]][int(t[1])]),255]
    for j in range(4): p(4,j,topo[j]); p(8,j,baixo[j]); p(0,4+j,faixa[j])
    for j in range(2): p(6,8+j,asa[j]); p(8,8+j,asa[j]); a[j,1]=[*pe[2],255]; a[2+j,0]=a[2+j,2]=[*pe[3-j],255]
    for x,c in zip((11,12,13,14),(4,3,0,0)): a[8,x]=[*bi[c],255]
    for x,c in zip(range(10,16),(2,3,2,2,1,1)): a[9,x]=[*bi[c],255]
    g=np.random.default_rng(5).normal(0,.006,(16,16)); g=np.clip(g,-.012,.012)
    olho=(a[...,:3]==OLHO[0]).all(-1); lab=oklab(a); lab[...,0]+=g; o=a.copy()
    o[...,:3]=np.where(olho[...,None],OLHO,rgb(lab)); o[a[...,3]==0]=0; return o

c=['0101','1010','0101','1010']
B=lambda s:' '.join('c'+x for x in s)
def mix(s): return ' '.join('K' if t=='K' else t for t in s.split())
baixo=[B(x) for x in c]
base5='c3 c4 c4 c3'; 
ops={
 # touca: faixa igual em volta da cabeca
 8:monta(['m4 m3 m5 m4','m5 m4 m3 m5','m3 m5 m4 m3','m4 m3 m5 m4'],baixo,
   ['m2 m3 m2 m4 m4 m3 m4 m3 m4 m2 m3 m2 m1 m2 m1 m2','c3 c4 c3 c5 K c5 c4 K c5 c3 c4 c3 c2 c3 c2 c3',
    'c2 c3 c3 c4 c4 c3 c3 c4 c4 c3 c3 c2 c1 c2 c2 c1','c1 c0 c1 c2 c2 c3 c2 c3 c2 c1 c0 c1 c0 c1 c0 c1'],['m2 ','m1']),
 # capinha: desce em degrau pela lateral ate as costas
 9:monta(['m4 m3 m5 m4','m5 m4 m3 m5','m3 m5 m4 m3','m4 m3 m5 m4'],baixo,
   ['m2 m3 m2 m4 m4 m3 m4 m3 m4 m2 m3 m2 m1 m2 m1 m2','m1 m2 c3 c5 K c5 c4 K c5 c3 m2 m1 m2 m1 m2 m1',
    'm0 c3 c3 c4 c4 c3 c3 c4 c4 c3 c3 m0 m1 m0 m1 m0','c1 c0 c1 c2 c2 c3 c2 c3 c2 c1 c0 c1 c0 c1 c0 c1'],['m2','m1']),
 # bico de viuva: ponta na testa, abre no topo e fecha nas costas
 10:monta(['m4 m3 m5 m4','m5 m4 m3 m5','m3 m5 m4 m3','c5 m3 m5 c4'],baixo,
   ['m2 m3 c4 c5 c5 m3 m4 c4 c5 c4 m3 m2 m1 m2 m1 m2','m1 c3 c4 c5 K c5 c4 K c5 c4 c3 m1 m2 m1 m2 m1',
    'c2 c3 c3 c4 c4 c3 c3 c4 c4 c3 c3 c2 c1 m0 m1 c1','c1 c0 c1 c2 c2 c3 c2 c3 c2 c1 c0 c1 c0 c1 c0 c1'],['m2','m1'])}
nome={6:'antes',8:'touca',9:'capinha',10:'pontinha na testa'}
for n,a in ops.items(): salvar(a,f'{OUT}patinho-{n}.png')
F=lambda t:ImageFont.truetype(FONTE,t)
W,Hh=1400,900; o=Image.new('RGB',(W,Hh),(136,158,104)); d=ImageDraw.Draw(o)
d.rectangle((0,570,W,Hh),fill=(122,143,92)); d.line((350,20,350,550),fill=(200,212,175),width=2)
def cola(im,cx,base): o.paste(im,(int(cx-im.width/2),int(base-im.height)),im)
for k,n in enumerate(nome):
    im=Image.open(f'{OUT}patinho-{n}.png'); cx=175+k*350
    d.text((cx-150,20),str(n),font=F(44),fill='white'); d.text((cx-85,36),nome[n],font=F(24),fill='white')
    cola(render(im,GALINHA_BEBE,35,22,33),cx,350)
    for dx,(y,pt) in zip((-105,0,105),((0,8),(75,12),(205,25))): cola(render(im,GALINHA_BEBE,y,pt,16),cx+dx,530)
d.text((20,585),'com o adulto',font=F(22),fill='white')
e=13; cola(render(Image.open(real),GALINHA,40,20,e),175,860)
for n,x in zip(ops,(525,875,1225)): cola(render(Image.open(f'{OUT}patinho-{n}.png'),GALINHA_BEBE,40,20,e),x,840); d.text((x-8,850),str(n),font=F(24),fill='white')
o.save(OUT+'patinho-rodada3.png')
