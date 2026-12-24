from icones_centro import *
import icones_centro as ic
TR=[c for c in((235,194,90),(200,155,60),(107,74,30))];PC.update(t=(*TR[0],255),T=(*TR[1],255),b=(*TR[2],255),q=(150,142,130,255))
BAL='''
....................
....................
....................
....................
.....cccccccccc.....
....ccccccccccccc...
...cccccccccccccdd..
...ccqqqqqqqqcccdd..
...cccccccccccccdd..
...ccqqqqqqqqqqcdd..
...cccccccccccccdd..
...ccqqqqqcccccddd..
....ccccccccccddd...
.....cddddddddde....
.....cce............
.....ce.............
....................
....................
....................
....................'''
BAL='''
....................
....................
....................
....cccccccccccc....
...cccccccccccccc...
..cccccccccccccccd..
..cccqqqqqqqqqcccd..
..cccccccccccccccd..
..cccqqqqqqqqqqccd..
..cccccccccccccccd..
..cccqqqqqqccccddd..
..ccccccccccccdddd..
...cccccccccddddd...
....cceeeeeeeeee....
....cce.............
....ce..............
....c...............
....................
....................
....................'''
P=dict(IC)
P['feedback']=L(BAL,20)
# tres amigos: o do meio na frente
fundo=art('''
..eee...
.eeeee..
.eeeee..
.eeeee..
..eee...
.eeeeee.
eeeeeeee
eeeeeeee'''.split(),PC)
def tres():
  o=np.zeros((16,16,4))
  peq='''
.ddd.
ddddd
ddddd
.ddd.
.ddd.
ddddd
ddddd
ddddd
eeeee'''
  o=cola(o,peq,1,4);o=cola(o,peq,10,4)
  o=cola(o,'''
..cccc..
.cccccd.
.cccccd.
.cccccd.
..cccd..
..cccd..
.ccccdd.
ccccccdd
ccccccdd
ccccccdd
cccccddd
eeeeeeee''',4,2)
  for y,x in((7,4),(8,4),(7,11),(8,11),(9,4),(9,11)):
    if not o[y,x,3]:o[y,x]=PC['e']
  return o
P['other_players']=tres()
r=np.zeros((14,15,4));p=pes2(-3)[2:15,:15];r[:13][p[...,3]>0]=p[p[...,3]>0]
P['player_reporting']=cola(r,'''
...tt...
..tttT..
..tbbT..
.ttbbtT.
.ttbbtT.
tttttttT
tttbbttT
TTTTTTTT''',6,5)
P['bug']=g('../../../proximas/26.2/assets/minecraft/textures/gui/sprites/pause_menu/bug')
def ma(a,k=(1,1,1)):return a
def tinge(a,dose,cor):
  # madeira do botao com tinta: mantem claro e escuro dos veios
  o=a.copy();l=(a[...,:3]@np.array([.3,.59,.11]));ref=l[a[...,3]>200].mean();lum=np.dot(cor,[.3,.59,.11])
  tint_=np.array(cor)[None,None]*(l/ref)[...,None]*1.0;o[...,:3]=a[...,:3]*(1-dose)+tint_*dose;return o
la=g('block/purple_wool').reshape(-1,4)[:,:3];la=la[np.argsort(la.sum(1))];roxo=la[int(len(la)*.6)]
A=lambda f:la[int((len(la)-1)*f)]*(.72+.62*f) # la roxa GM, com luz de tinta
bt,hi=g('gui/sprites/widget/button'),g('gui/sprites/widget/button_highlighted')
def r22(a):return tinge(a,.72,roxo*1.02 if a is bt else roxo*1.28)
def r23(a):
  o=a.copy();k=1.0 if a is bt else 1.22
  for y in range(2,18):
    for x in(0,):pass
  for x0,s in((4,1),(195,-1)):
    for j in range(4):
      x=x0+s*j
      for y in range(1,19):
        if a[y,x,3]>200:o[y,x,:3]=np.clip(A((.55,.85,.65,.25)[j])*k*(1.08 if y<5 else .82 if y>14 else 1),0,255)
  return o
def r24(a):
  o=a.copy();k=1.0 if a is bt else 1.2
  ys=np.nonzero(a[:,100,3]>200)[0];t,b_=ys.min(),ys.max()
  for x in range(200):
    for y in range(20):
      if a[y,x,3]<=200:continue
      if y in(t+1,b_-1) and 4<=x<=195 or x in(4,195) and t+1<=y<=b_-1:o[y,x,:3]=np.clip(A(.8 if y<10 else .45)*k,0,255)
  return o
R_={22:r22,23:r23,24:r24}

# ---- outros jogadores, rodada 2: os de tras mais escuros, com vao e sombra entre eles
ANTIGO=P['other_players']
def tres2():
  T1=(168,157,142,255);T2=(142,131,116,255);T3=(118,107,93,255)
  o=np.zeros((16,16,4));PC.update({'1':T1,'2':T2,'3':T3})
  lado="""
.111.
.1112
.1112
.1122
..12.
11112
11112
11122
11122
33333"""
  o=cola(o,lado,0,4);o=cola(o,"""
.111.
1112.
1112.
1122.
.12..
11122
11122
11222
11222
33333""",11,4)
  fr=art("""
..cccc..
..cccd..
..cccd..
..cccd..
...cd...
...cd...
.cccddd.
cccccddd
cccccddd
cccccddd
ccccdddd
eeeeeeee""".split(),PC)
  # vao: tira 1 px dos de tras em volta do da frente, onde aparece a madeira sombreada
  X,Y=4,2;m=np.zeros((16,16),bool);m[Y:Y+12,X:X+8]=fr[...,3]>0
  v=m.copy()
  for dy,dx in((0,1),(0,-1),(-1,0),(1,0)):v|=np.roll(np.roll(m,dy,0),dx,1)
  v[Y+12:]=False;an=o[...,3]>0;o[v&~m]=(0,0,0,0);o[v&~m&an]=(30,18,12,120);o[m]=fr[fr[...,3]>0];return o
P['other_players']=tres2()
# gomos da la deitados, para acompanhar o botao e nao cortar nas pontas
DESL=2
def la_roxa(claro=False):
  # botao de la: la roxa GM na forma do botao, com volume macio
  # um gomo so, comprido: o miolo da la espelhado de lado, sem as emendas do bloco
  w=g('block/purple_wool');mi=w[2:14,3:13];mi=np.concatenate([mi,mi[:,::-1]],1);mi=np.concatenate([mi,mi[::-1]],0)
  t=np.tile(mi,(1,10,1))[:20,:200].copy();o=bt.copy();m=bt[...,3]>200;ys=np.nonzero(m[:,100])[0];a,b=ys.min(),ys.max()
  k=np.ones(20)
  for i,q in enumerate((1.20,1.10,1.04)):k[a+i]=q
  for i,q in enumerate((.70,.83,.93)):k[b-i]=q
  t[...,:3]=np.clip(t[...,:3]*k[:,None,None]*(1.26 if claro else 1),0,255);o[m]=t[m];
  # cantos escuros da madeira viram la escura
  l=bt[...,:3].sum(2);c=m&(l<200);o[c,:3]=t[c,:3]*.55;return o
R_[25]=lambda a:la_roxa(a is not bt);R_[26]=lambda a:a

# ---- rodada 3: balao de opiniao = o que ja existe (icon/language); botao de la com pontas redondas
OPINIAO_ANTES=P['feedback'].copy()
def balao():
  i=g('gui/sprites/icon/language');ys,xs=np.nonzero(i[...,3]>200);i=i[ys.min():ys.max()+1,xs.min():xs.max()+1];h,w=i.shape[:2]
  o=np.zeros((20,20,4));y,x=(20-h)//2,(20-w)//2;o[y:y+h,x:x+w]=i;print('balao',w,h);return o
P['feedback']=balao()
def la_redonda(modo='normal',R0=9.0):
  nome={'normal':'purple_wool','claro':'purple_wool','apagado':'gray_wool'}[modo]
  w=g('block/'+nome);mi=w[2:14,3:13].copy();lum=mi[...,:3].sum(2);md=np.median(lum)
  # tira os pixels escuros soltos: puxa para o tom do meio
  f=np.clip(lum,md*.93,md*1.10)/lum;mi[...,:3]*=f[...,None]
  # fios curtos sorteados entre os tons da propria la, sem repetir desenho
  rr=np.random.default_rng(5);px=mi.reshape(-1,4);px=px[np.argsort(px[:,:3].sum(1))];n=rr.random((20,200));t=np.zeros((20,200,4))
  n=.5*n+.28*np.roll(n,1,1)+.22*np.roll(np.roll(n,1,1),1,0);n=(n-n.min())/(n.max()-n.min())
  t=px[(n*(len(px)-1)).astype(int)]
  o=np.zeros((20,200,4));T,Bt,Lf,Rt=1,18,1,198
  for y in range(T,Bt+1):
    for x in range(Lf,Rt+1):
      dx=max(Lf+R0-.5-x,x-(Rt-R0+.5),0);dy=max(T+R0-.5-y,y-(Bt-R0+.5),0);d=(dx*dx+dy*dy)**.5
      if d>R0:continue
      e=min(y-T,Bt-y,x-Lf,Rt-x,R0-d if dx and dy else 99)
      v=(y-T)/(Bt-T);k=1.10-.20*v
      if e<1:k*=1.06 if v<.5 else .90
      elif e<2 and v>.5:k*=.96
      o[y,x,:3]=np.clip(t[y,x,:3]*k*(1.22 if modo=='claro' else .8 if modo=='apagado' else 1),0,255);o[y,x,3]=255
  return o
R_[27]=lambda a:la_redonda('normal' if a is bt else 'claro')
