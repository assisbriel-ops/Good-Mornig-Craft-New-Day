import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']
from gm_tools import *; from render3d import *
OUT='/mnt/project-files/filhotes/patinho/'
real=caminho('entity/chicken'); branco='proximas/1.21.5/assets/minecraft/textures/entity/chicken/temperate_chicken.png'
ad=abrir(real); L,C,H=lch(ad); op=opaco(ad)
corpo=np.zeros(op.shape,bool); corpo[9:23,:38]=True
R=lambda m,n=6: rampa(ad,n,mascara=m&op)
bico=np.zeros(op.shape,bool); bico[0:4,14:26]=True; perna=np.zeros(op.shape,bool); perna[0:8,26:38]=True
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
        for i,t in enumerate(s.split()): a[y,x+i]=[*((47,47,47) if t=='K' else r[t[0]][int(t[1])]),255]
    for j in range(4): p(4,j,topo[j]); p(8,j,baixo[j]); p(0,4+j,faixa[j])
    for j in range(2): p(6,8+j,asa[j]); p(8,8+j,asa[j]); a[j,1]=[*pe[2],255]; a[2+j,0]=a[2+j,2]=[*pe[3-j],255]
    for x,c in zip((11,12,13,14),(4,3,0,0)): a[8,x]=[*bi[c],255]
    for x,c in zip(range(10,16),(2,3,2,2,1,1)): a[9,x]=[*bi[c],255]
    g=np.random.default_rng(5).normal(0,.006,(16,16)); g=np.clip(g,-.012,.012)
    olho=(a[...,:3]==47).all(-1); lab=oklab(a); lab[...,0]+=g; o=a.copy()
    o[...,:3]=np.where(olho[...,None],47,rgb(lab)); o[a[...,3]==0]=0; return o
def liso(k):
    f=lambda s:' '.join('K' if ch=='K' else k+ch for ch in s)
    return monta([f(s) for s in('4354','5445','4535','5454')],[f(s) for s in('0101','1010','0101','1010')],
      [f(s) for s in('4354'+'5445'+'4534'+'3443','3434'+'K45K'+'4343'+'2332','2323'+'3443'+'3232'+'2322','1012'+'2112'+'2101'+'1010')],[f('3'),f('2')])
def babador(k):   # corpo de uma cor so; cara e barriga no branco do pato-real
    e=lambda s:' '.join(k+ch for ch in s); c=lambda s:' '.join('K' if ch=='K' else 'c'+ch for ch in s)
    return monta([e(s) for s in('4354','5435','3545','4354')],[c(s) for s in('0101','1010','0101','1010')],
      [e('4354')+' '+e('5445')+' '+e('4534')+' '+e('3443'),
       e('3434')+' '+c('K54K')+' '+e('4343')+' '+e('2332'),
       e('2323')+' '+c('4334')+' '+e('3232')+' '+e('2312'),
       c('1012')+' '+c('2323')+' '+c('2101')+' '+c('1010')],[e('3'),e('2')])
ops={4:liso('a'),5:liso('c'),6:babador('m'),7:babador('p')}
nome={4:'amarelinho',5:'branco',6:'marrom',7:'preto'}
for n,a in ops.items(): salvar(a,f'{OUT}patinho-{n}.png')
F=lambda t:ImageFont.truetype(FONTE,t)
W,Hh=1400,900; o=Image.new('RGB',(W,Hh),(136,158,104)); d=ImageDraw.Draw(o)
d.rectangle((0,570,W,Hh),fill=(122,143,92)); d.line((350,20,350,Hh-20),fill=(200,212,175),width=2)
def cola(im,cx,base): o.paste(im,(int(cx-im.width/2),int(base-im.height)),im)
d.text((20,16),'filho do pato branco',font=F(22),fill='white'); d.text((370,16),'filho do pato-real',font=F(22),fill='white')
for k,n in enumerate(ops):
    im=Image.open(f'{OUT}patinho-{n}.png'); cx=175+k*350
    d.text((cx-150,50),str(n),font=F(44),fill='white'); d.text((cx-110,66),nome[n],font=F(24),fill='white')
    cola(render(im,GALINHA_BEBE,35,22,33),cx,375)
    for dx,(y,pt) in zip((-105,0,105),((0,8),(90,8),(205,25))): cola(render(im,GALINHA_BEBE,y,pt,15),cx+dx,535)
d.text((20,585),'com o adulto',font=F(22),fill='white')
e=13; cola(render(Image.open(branco),GALINHA,40,20,e),110,860); cola(render(Image.open(real),GALINHA,40,20,e),480,860)
for n,x in zip(ops,(275,700,900,1100)): cola(render(Image.open(f'{OUT}patinho-{n}.png'),GALINHA_BEBE,40,20,e),x,850); d.text((x-8,860),str(n),font=F(24),fill='white')
o.save(OUT+'patinho-rodada2.png')
