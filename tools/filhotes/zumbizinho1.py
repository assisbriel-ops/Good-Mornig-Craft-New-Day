"""Aldeaozinhos zumbis da 26.1, rodada 1: o proprio aldeaozinho com a pele, os olhos e o sangue do aldeao zumbi GM; roupa 20% menos saturada, como no adulto.
Rodar na raiz do repositorio."""
import sys; sys.path.insert(0,'/mnt/project-files/bebes/aldeao'); sys.dont_write_bytecode=True
import aldeaozinho3 as t3; from aldeaozinho3 import *
Z='assets/minecraft/textures/entity/zombie_villager/type/'
ADULTO_Z=arvore([('cabeca',None,(0,0,0),(0,0,0),[((0,0),(-4,-10,-4),(8,10,8))]),('corpo',None,(0,0,0),(0,0,0),[((16,20),(-4,0,-3),(8,12,6))]),
 ('braco',None,(-5,2,0),(-1.4,0,0),[((44,22),(-3,-2,-2),(4,12,4))]),('bracoE',None,(5,2,0),(-1.4,0,0),[((44,22),(-1,-2,-2),(4,12,4))]),
 ('perna',None,(-2,12,0),(0,0,0),[((0,22),(-2,0,-2),(4,12,4))]),('perna',None,(2,12,0),(0,0,0),[((0,22),(-2,0,-2),(4,12,4))])])
ZUMBI=arvore([('corpo',None,(0,18.75,0),(0,0,0),[((0,15),(-2,-2.75,-1.5),(4,5,3))]),('casaco',None,(0,18.75,0),(0,0,0),[((16,22),(-2,-2.75,-1.5),(4,6,3))]),
 ('cabeca',None,(0,16,0),(0,0,0),[((0,0),(-4,-8,-3.5),(8,8,7))]),('chapeu',None,(0,12,0),(0,0,0),[((0,31),(-4,-4,-3.5),(8,8,7))]),
 ('bracoD',None,(-3,15.5,0),(-1.4,0,0),[((24,15),(-1,-.5,-1),(2,5,2))]),('bracoE',None,(3,15.5,0),(-1.4,0,0),[((16,15),(-1,-.5,-1),(2,5,2))]),
 ('pernaD',None,(-1,21.5,0),(0,0,0),[((8,23),(-1,-.5,-1),(2,3,2))]),('pernaE',None,(1,21.5,0),(0,0,0),[((0,23),(-1,-.5,-1),(2,3,2))])])
for c in ZUMBI:
    if c['n']=='casaco': c['inf']=.1; c['aberto']=True
    if c['n']=='chapeu': c['inf']=.3; c['aberto']=True
SANGUE=np.array([(155,48,48),(160,50,52),(150,45,46)],float)
def verde(x,y,w,h):
    a=abrir(Z+'plains.png')[y:y+h,x:x+w]; a=np.unique(a[opaco(a)][:,:3],axis=0); l=oklab(a); g=np.degrees(np.arctan2(l[:,2],l[:,1])); m=(g>95)&(g<130)&(np.hypot(l[:,1],l[:,2])>.05); a=a[m]; return a,np.median(oklab(a)[:,0])
def desbota(f):
    l=oklab(f[0]); l[:,1:]*=.8; return np.clip(np.rint(rgb(l)),0,255),f[1]
def cores_z(r):
    F=cores(r) if r in('plains','snow') else cores5(r)
    if r in('plains','snow'): F['H']=fam(*SK[r]['H']); F['L'],F['G']=(F['l'],clara(F['l'],.03)) if r=='plains' else (F['l'],F['w']); F['g']=F['k'] if r=='plains' else clara(F['w'],-.06)
    F={k:desbota(f) if k not in 'HrpqnNms' else f for k,f in F.items()}
    P=verde(0,8,32,10); B=verde(44,30,16,8); F['p']=P; F['q']=(P[0],P[1]-.06); F['m']=B; F['s']=(B[0],B[1]-.05); F['n']=(P[0],P[1]-.09); F['N']=(P[0],P[1]-.13); F['d']=(P[0],P[1]-.15)
    F['o']=(np.array([[255,255,255.]]),1.); F['v']=(SANGUE,float(np.median(oklab(SANGUE)[:,0]))); F['j']=desbota(clara(F['l'],-.05)); return F
def tom(a): return a[0] if isinstance(a,tuple) else a
def poe(a,face,j,i,k): L=tom(a[face]); L[j]=L[j][:i]+k+L[j][i+1:]
from copy import deepcopy
def zumbi(r,seed=7):
    F=cores_z(r); c=deepcopy(t3.R[r] if r in t3.R else corpo[r]); touca=r in('snow','taiga'); cb,ch=cabeca(3 if touca else 1)
    f=tom(cb['frente']); f[5]=f[5].replace('o','d'); f[4]='pdppppdp'; f[6]='dppNNppd'; f[7]='pppvvppp'
    poe(cb,'frente',5,1,'o'); poe(cb,'frente',5,6,'o')                       # olho branco na olheira escura
    for face,j,i in((('frente',0,5),('frente',1,5),('frente',2,5),('cima',6,5),('cima',5,5),('dir',2,3),('dir',3,3),('dir',3,4),('tras',1,2),('tras',2,2),('tras',2,3),('tras',3,3)) if not touca else (('dir',5,2),('dir',6,2),('tras',5,3),('tras',6,3),('tras',6,4),('frente',3,5))): poe(cb,face,j,i,'v')
    if r=='taiga': ch={k:[s.replace('g','j') for s in tom(x)] for k,x in ch.items()}
    if touca: poe(ch,'frente',1,5,'v'); poe(ch,'frente',2,5,'v'); poe(ch,'tras',1,2,'v'); poe(ch,'frente',2,2,'.')
    cs,co=c['casaco'],c['corpo']                                             # rasgos: some o casaco e aparece a pele
    for face,j,i,k in(('frente',2,2,'v'),('frente',3,1,'p'),('frente',4,0,'p'),('tras',2,1,'p'),('tras',3,2,'v'),('dir',3,1,'p')): poe(cs,face,j,i,k)
    pn=c['perna']; A_=pn['frente'][0][0]; pe=pn['frente'][2][0]
    PN=dict(frente=[A_*2,A_+'p',pe*2],dir=[A_*2,'p'+A_,pe*2],esq=[A_*2,A_*2,pe*2],tras=[A_*2,'p'+A_,pe*2],cima=[A_*2]*2,baixo=[pe*2]*2)
    m=c['mao']['frente']; s1,s2=m[0][0],m[1][0]; ult='l' if s2!='p' else 'm'
    if r=='savanna': s1=s2=ult='m'
    s2='m' if s2 in'pm' else s2
    BR=dict(frente=[s1*2,s2*2,ult+'m','mm','mm'],dir=[s1*2,s2*2,ult*2,'mm','mm'],esq=[s1*2,s2*2,'m'+ult,'mm','mm'],tras=[s1*2,s2*2,'m'+ult,'vm','mm'],cima=[s1*2]*2,baixo=['ss']*2)
    return pintar(ZUMBI,dict(corpo=co,casaco=cs,cabeca=cb,chapeu=ch,bracoD=BR,bracoE=BR,pernaD=PN,pernaE=PN),F,(64,64),seed)
if __name__=='__main__':
    f=lambda s:ImageFont.truetype(FONTE,s); W,H=1500,1000; o=Image.new('RGB',(W,H),(134,158,104)); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for l,(r,n,nm,vivo) in enumerate((('plains',16,'planície','plains-6'),('snow',17,'neve','snow-8'))):
        y=l*500
        if l: d.rectangle((0,y,W,H),fill=(122,142,92))
        p=f'{OUT}zumbi-{r}-{n}.png'; salvar(zumbi(r),p); m=Image.open(p)
        d.text((20,y+16),'aldeão zumbi, já na GM',font=f(22),fill='white'); cola(render(Image.open(Z+r+'.png'),ADULTO_Z,30,14,11),165,y+480)
        d.text((330,y+16),'o bebê vivo',font=f(22),fill='white'); cola(render(Image.open(OUT+vivo+'.png'),BEBE,30,14,13),410,y+480)
        d.text((590,y+4),str(n),font=f(42),fill='white'); d.text((655,y+18),'bebê zumbi, '+nm,font=f(24),fill='white')
        cola(render(m,ZUMBI,30,14,24),760,y+480)
        for x,yw,pt in((1040,0,6),(1210,90,8),(1390,210,18)): cola(render(m,ZUMBI,yw,pt,12),x,y+480)
    o.save(OUT+'zumbizinhos-rodada1.png')
