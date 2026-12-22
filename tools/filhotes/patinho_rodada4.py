import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']
from gm_tools import *; from render3d import *
OUT='/mnt/project-files/filhotes/patinho/'
P5='proximas/1.21.5/assets/minecraft/textures/entity/chicken/'; P26='proximas/26.1/assets/minecraft/textures/entity/chicken/'
frio=P5+'cold_chicken.png'
ad=abrir(frio); L,C,H=lch(ad); op=opaco(ad)
R=lambda m,n=6: rampa(ad,n,mascara=m&op)
OLHO=tuple(int(v) for v in ad[4,7,:3])
r={'c':R((L>.8)&(C<.03)),'m':R((L<.45)&(C>.015)&(H<90)),'b':R((L>.42)&(L<.62)&(C>.05))}  # branco, escuro do peito, bochecha castanha
cz,ro=ad[0,16:20,:3],ad[2,[16,17,18,18],:3]   # bico todo cinza: topo claro, frente mais escura
pn=np.zeros(op.shape,bool); pn[0:8,26:38]=True; pe=R(pn&(C>.06))
def monta(topo,baixo,faixa,asa):
    """letra = material, numero = degrau 0 (escuro) a 5 (claro); K = olho"""
    a=np.zeros((16,16,4)); 
    def p(x,y,s):
        for i,t in enumerate(s.split()): a[y,x+i]=[*(OLHO if t=='K' else r[t[0]][int(t[1])]),255]
    for j in range(4): p(4,j,topo[j]); p(8,j,baixo[j]); p(0,4+j,faixa[j])
    for j in range(2): p(6,8+j,asa[j]); p(8,8+j,asa[j]); a[j,1]=[*pe[2],255]; a[2+j,0]=a[2+j,2]=[*pe[3-j],255]
    a[8,11:15,:3]=[cz[0],cz[2],ro[1],ro[2]]; a[8,11:15,3]=255
    a[9,10:16,:3]=[ro[1],cz[3],cz[1],ro[2],ro[0],ro[1]]; a[9,10:16,3]=255
    g=np.random.default_rng(5).normal(0,.006,(16,16)); g=np.clip(g,-.012,.012)
    olho=(a[...,:3]==OLHO[0]).all(-1); lab=oklab(a); lab[...,0]+=g; o=a.copy()
    o[...,:3]=np.where(olho[...,None],OLHO,rgb(lab)); o[a[...,3]==0]=0; return o

baixo=[' '.join('c'+x for x in t) for t in('0101','1010','0101','1010')]
tb=['c4 c3 c5 c4','c5 c4 c3 c5','c3 c5 c4 c3','c4 c3 c5 c4']
fim='c1 c0 c1 c2 c2 c3 c2 c3 c2 c1 c0 c1 c0 c1 c0 c1'
ops={
 # bochecha castanha do adulto, corpo todo branco, asinha escura
 11:monta(tb,baixo,['c3 c4 c3 c4 c4 c5 c4 c5 c4 c3 c4 c3 c2 c3 c2 c3','c2 c3 c4 c5 K c5 c4 K c5 c4 c3 c2 c3 c2 c3 c2',
   'c2 c3 b2 b4 c3 c4 c3 c4 b4 b2 c3 c2 c1 c2 c1 c2',fim],['m4','m2']),
 # mesma capinha do irmao, no marrom escuro do peito
 12:monta(['m4 m3 m5 m4','m5 m4 m3 m5','m3 m5 m4 m3','m4 m3 m5 m4'],baixo,
   ['m2 m3 m2 m4 m4 m3 m4 m3 m4 m2 m3 m2 m1 m2 m1 m2','m1 m2 c3 c5 K c5 c4 K c5 c3 m2 m1 m2 m1 m2 m1',
    'm0 c3 c3 c4 c4 c3 c3 c4 c4 c3 c3 m0 m1 m0 m1 m0',fim],['m3','m2']),
 # risca do dorso do adulto: topo, costas; testa branca
 13:monta(['c4 m3 m5 c4','c5 m4 m3 c5','c3 m5 m4 c3','c4 c3 c5 c4'],baixo,
   ['c3 c4 c3 c4 c4 c5 c4 c5 c4 c3 c4 c3 c3 m2 m3 c2','c2 c3 c4 c5 K c5 c4 K c5 c4 c3 c2 c2 m3 m1 c3',
    'c2 c3 c3 c4 c3 c4 c3 c4 c4 c3 c3 c2 c1 m1 m2 c2',fim],['m4','m2'])}
nome={11:'bochecha castanha',12:'capinha escura',13:'risca nas costas'}
for n,a in ops.items(): salvar(a,f'{OUT}patinho-{n}.png')
F=lambda t:ImageFont.truetype(FONTE,t)
W,Hh=1290,900; o=Image.new('RGB',(W,Hh),(136,158,104)); d=ImageDraw.Draw(o)
d.rectangle((0,570,W,Hh),fill=(122,143,92))
def cola(im,cx,base): o.paste(im,(int(cx-im.width/2),int(base-im.height)),im)
for k,n in enumerate(nome):
    im=Image.open(f'{OUT}patinho-{n}.png'); cx=215+k*430
    d.text((cx-185,20),str(n),font=F(44),fill='white'); d.text((cx-115,36),nome[n],font=F(24),fill='white')
    cola(render(im,GALINHA_BEBE,35,22,36),cx,370)
    for dx,(y,pt) in zip((-125,0,125),((0,8),(75,12),(205,25))): cola(render(im,GALINHA_BEBE,y,pt,17),cx+dx,540)
d.text((20,585),'com o adulto',font=F(22),fill='white'); d.text((880,585),'irmãos já aprovados: 4 e 9',font=F(22),fill='white')
e=13; cola(render(Image.open(frio),GALINHA_FRIA,40,20,e),150,860)
for n,x in zip(ops,(360,540,720)): cola(render(Image.open(f'{OUT}patinho-{n}.png'),GALINHA_BEBE,40,20,e),x,840); d.text((x-14,850),str(n),font=F(24),fill='white')
for q,n,x in(('temperate','4',970),('warm','9',1130)): cola(render(Image.open(P26+f'chicken_{q}_baby.png'),GALINHA_BEBE,40,20,e),x,840); d.text((x-8,850),n,font=F(24),fill='white')
o.save(OUT+'patinho-rodada4.png')
