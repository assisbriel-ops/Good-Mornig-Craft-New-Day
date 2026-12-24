# Lancas GM, rodada 2: escolhidas, cabo da 13 em preto, icone de slot. Rodar na raiz do repositorio.
# "salvar" como argumento grava as aprovadas; "tudo" grava tambem netherita e slot.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lancas1 as q
from lancas1 import *
from gm_tools import _f
antigo=faz(q.l13); antiga_mao=faz(q.l13,32,True)
def hn(s,d,F):
    if d in(0,1) and s>=15: return('preto',.6-.35*d)
q.hn=hn
OK={'wooden':q.l2,'stone':q.l3,'copper':q.l5,'iron':q.l7,'golden':q.l10,'diamond':q.l11}
NOVO={'netherite':q.l13}
SL='proximas/1.21.11/assets/minecraft/textures/gui/sprites/container/slot/spear.png'
prov=Image.open(SL).convert('RGBA')
b=np.array(prov).astype(float); pal=b[b[...,3]>0][:,:3]; pal=np.unique(pal,axis=0); pal=pal[np.argsort(oklab(pal)[:,0])]
l=np.array(faz(q.l5)).astype(float); m=l[...,3]>0; k=oklab(l[...,:3])[...,0]; o=np.zeros((16,16,4))
r=np.zeros((16,16),int); r[m]=(np.argsort(np.argsort(k[m],kind='stable'),kind='stable')*len(pal)//m.sum())
o[m,:3]=pal[r[m]]; o[m,3]=255; slot=Image.fromarray(o.astype(np.uint8),'RGBA')
def grava(d):
    for n,f in d.items():
        t='proximas/1.21.11/assets/minecraft/textures/item/'
        faz(f).save(t+n+'_spear.png'); faz(f,32,True).save(t+n+'_spear_in_hand.png')
if 'salvar' in sys.argv or 'tudo' in sys.argv: grava(OK)
if 'tudo' in sys.argv: grava(NOVO); slot.save(SL)
if len(sys.argv)==1:
    im=Image.new('RGB',(1000,760),(60,60,60)); D=ImageDraw.Draw(im)
    def cel(x,y,a,e,t,L=208,fundo=(139,139,139)):
        D.text((x+L//2,y-16),t,font=_f(18),fill=(255,220,120),anchor='mm'); D.rectangle((x,y,x+L-1,y+L-1),fill=fundo)
        a=a.resize((a.width*e,a.height*e),0); im.paste(a,(x+(L-a.width)//2,y+(L-a.height)//2),a)
    n=faz(q.l13); h=faz(q.l13,32,True)
    for i,(a,e,t) in enumerate([(antigo,12,'13 antes'),(n,12,'15 cabo preto'),(antiga_mao,6,'13 na mão, antes'),(h,6,'15 na mão')]): cel(30+i*240,50,a,e,t)
    cel(30,320,prov,12,'espaço vazio, antes'); cel(270,320,slot,12,'16 espaço vazio, novo')
    D.text((30,565),'família escolhida',font=_f(18),fill='white')
    for i,f in enumerate([*OK.values(),q.l13]): cel(30+i*136,612,faz(f),8,str([2,3,5,7,10,11,15][i]),128)
    im.save('/mnt/project-files/lancas/lancas-rodada2.png')
