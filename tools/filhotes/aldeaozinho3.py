"""Aldeaozinhos da 26.1, rodada 3: as outras 5 regioes. Topete (6) nos lugares quentes, touca (8) na taiga. Rodar na raiz do repositorio."""
import sys; sys.path.insert(0,'/mnt/project-files/bebes/aldeao'); sys.dont_write_bytecode=True
import aldeaozinho2 as v; from aldeaozinho2 import *
def filtra(reg,x,y,w,h,cond):
    a=fam(reg,x,y,w,h)[0]; l=oklab(a); c=np.hypot(l[:,1],l[:,2]); g=np.degrees(np.arctan2(l[:,2],l[:,1])); a=a[cond(l[:,0],c,g)]; assert len(a),(reg,x,y); return a,np.median(oklab(a)[:,0])
TD=lambda s:s   # so para ler melhor
def tudo(n,j):  return dict(frente=j,dir=[s[:n] for s in j],tras=j)
perna=lambda a,b,c:dict(frente=[a*2,b*2,c*2],dir=[a*2,b*2,c*2],tras=[a*2,b*2,c*2],cima=[a*2]*2,baixo=[c*2]*2)
mao=lambda *r:dict(frente=[k*2 for k in r],dir=[k*2 for k in r],tras=[k*2 for k in r],cima=[r[0]*2]*2,baixo=[r[3]*2]*2)
mm=dict(frente=['mmmm']*2,dir=['mm']*2,tras=['mmmm']*2,cima=['mmmm']*2,baixo=['ssss']*2)
def corpo_(gola='kpqk'): return dict(frente=[gola,'llll','llll','xxxx','tttt'],dir=['kkk','lll','lll','xxx','ttt'],tras=['kkkk','llll','llll','xxxx','tttt'],cima=['kkkk','kppk','kppk'],baixo=['tttt']*3)
def casaco(fr,di,tr): return dict(frente=fr,dir=di,tras=tr,cima=['....']*3,baixo=['....']*3)
N='....'; n3='...'
R={
 'desert':dict(corpo=corpo_(),casaco=casaco(['k..k','lbll','llll','lbll','llll','lbll'],['lll']*6,['kkkk']+['llll']*5),mao=mao('l','l','l','k'),meio=mm,perna=perna('w','w','S')),
 'savanna':dict(corpo=corpo_(),casaco=casaco(['w..w','wwBw','BwBB','BBww','wwwB',N],['www','Bpw','BpB','wBB','wBw',n3],['wBBw','BBww','wBwB','wwBB','BwwB',N]),mao=mao('p','p','p','m'),meio=mm,perna=perna('t','t','p')),
 'jungle':dict(corpo=corpo_(),casaco=casaco(['l..l','lBlB','BllB','lBll','llBl',N],['lBl','Bll','lBl','llB','Bll',n3],['lBll','BllB','llBl','lBlB','Blll',N]),mao=mao('l','p','c','p'),meio=mm,perna=perna('t','t','p')),
 'swamp':dict(corpo=corpo_(),casaco=casaco(['k..k','llll','llll','llll','kkkk',N],['kkk','lll','lll','lll','kkk',n3],['kkkk','llll','llll','llll','kkkk',N]),mao=mao('l','l','l','k'),meio=mm,perna=perna('t','t','S')),
 'taiga':dict(corpo=corpo_(),casaco=casaco(['g..g','gllg','gggg','gllg','gggg',N],['lll']*4+['ggg',n3],['gllg','lggl','lggl','gllg','gggg',N]),mao=mao('l','l','l','k'),meio=mm,perna=perna('g','p','S'))}
def cores5(r):
    t='type/'+r; F=cores('plains'); alto=lambda L,c,h:L>.6
    pl=dict(desert=(46,38,8,4),savanna=(0,8,8,4),jungle=(46,38,8,4),swamp=(0,12,8,3),taiga=(46,38,8,4))[r]
    F['p']=fam(t,*pl); F['q']=(F['p'][0],F['p'][1]-.03); F['m']=fam(t,46,38,8,4); F['s']=(F['m'][0],F['m'][1]-.04); F['n']=fam(t,11,10,2,2); F['N']=fam(t,11,13,2,1)
    r0=cores('plains')['r'][0]; b=F['p'][0].mean(0); F['r']=(np.concatenate([r0*.5+b*.5+d for d in(-2,0,2)]),); F['r']=(F['r'][0],np.median(oklab(F['r'][0])[:,0]))
    F['H']=fam('type/plains',9,15,6,1) if r=='savanna' else fam(t,8,0,8,7)
    if r=='desert': F.update(l=fam(t,28,28,12,5),k=fam(t,16,28,8,1),b=filtra(t,26,28,1,9,lambda L,c,h:c<.06),w=fam(t,0,32,16,4),S=fam(t,0,36,16,2),t=fam(t,0,28,16,4),x=fam(t,28,34,12,3))
    if r=='savanna': F.update(w=filtra(t,16,27,28,8,lambda L,c,h:(L>.7)&(c<.03)),B=filtra(t,16,27,28,8,lambda L,c,h:(L<.4)&(c<.03)),t=fam(t,0,26,16,7)); F['l']=F['w'];F['k']=F['w'];F['x']=F['t']
    if r=='jungle': F.update(l=filtra(t,16,26,28,8,lambda L,c,h:(L>.7)&(c>.1)),B=filtra(t,16,26,28,8,lambda L,c,h:L<.5),t=fam(t,0,26,16,7),c=filtra(t,44,27,16,5,lambda L,c,h:L<.55)); F['k']=F['l'];F['x']=F['t']
    if r=='swamp': F.update({k_:cores('plains')[k_] for k_ in 'pqr'}); F.update(l=fam(t,16,28,28,5),k=fam(t,16,34,28,1),t=fam(t,0,26,16,7),S=fam(t,0,36,16,2)); F['x']=F['t']
    if r=='taiga': F.update(l=fam(t,28,27,6,6),k=fam(t,44,32,16,2),g=fam(t,0,27,16,4),S=fam(t,0,36,16,2)); F.update(w=F['l'],t=F['g'],x=F['g'],L=F['g'],G=clara(F['l'],.02)); F['g2']=F['l']
    return F
def bebe(r,seed=7):
    F=cores5(r); c=R[r]; cb,ch=cabeca(3 if r=='taiga' else 1); L=dict(F)
    if r=='taiga':                                  # a barra da touca usa o creme da camisa, o verde do suspensorio fica no corpo
        L['j']=clara(F['l'],-.05); ch={k:[s.replace('g','j') for s in x] for k,x in((k,(a[0] if isinstance(a,tuple) else a)) for k,a in ch.items())}
    art=dict(corpo=c['corpo'],casaco=c['casaco'],maoD=c['mao'],maoE=c['mao'],meio=c['meio'],pernaD=c['perna'],pernaE=c['perna'],cabeca=cb,chapeu=ch,
      nariz=dict(frente=['..','..'],dir=['.','.'],tras=['..','..'],cima=['..'],baixo=['..']))
    return pintar(BEBE,art,L,(64,64),seed)
ORD=(('desert',11,'deserto'),('savanna',12,'savana'),('jungle',13,'selva'),('swamp',14,'pântano'),('taiga',15,'taiga'))
if __name__=='__main__':
    f=lambda s:ImageFont.truetype(FONTE,s); W,H=1700,850; o=Image.new('RGB',(W,H),(134,158,104)); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for i,(r,n,nm) in enumerate(ORD):
        x=i*340
        if i%2: d.rectangle((x,0,x+339,H),fill=(122,142,92))
        p=f'{OUT}{r}-{n}.png'; salvar(bebe(r),p); m=Image.open(p); a=Image.open(A+f'type/{r}.png')
        d.text((x+14,6),str(n),font=f(42),fill='white'); d.text((x+80,22),nm,font=f(24),fill='white')
        cola(render(a,ADULTO,30,14,7),x+90,320); cola(render(a,ADULTO,210,14,7),x+240,320)
        cola(render(m,BEBE,30,14,17),x+170,660)
        for dx,yw,pt in((70,0,6),(170,90,8),(270,205,22)): cola(render(m,BEBE,yw,pt,8.5),x+dx,835)
    o.save(OUT+'aldeaozinhos-rodada3.png')
