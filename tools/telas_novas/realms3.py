# Tres desenhos do Realms (gui/realms/*, 64x36): tudo montado com pecas da GM
from cena_hud import *
rng=np.random.default_rng(3)
def nova():return np.zeros((36,64,4))
def cola_(o,a,x,y):
  h,w=a.shape[:2]
  for j in range(h):
    for i in range(w):
      if a[j,i,3]>0 and 0<=y+j<o.shape[0] and 0<=x+i<o.shape[1]:
        k=a[j,i,3]/255;b=o[y+j,x+i].copy();o[y+j,x+i,:3]=a[j,i,:3]*k+b[:3]*(1-k) if b[3] else a[j,i,:3];o[y+j,x+i,3]=max(b[3],a[j,i,3])
def ilha(o,x0=0,x1=64,y=28):
  t=g('block/grass_block_side')
  for x in range(x0,x1):
    b=min(x-x0,x1-1-x);cut=max(0,2-b)
    for j in range(8):
      if j>=8-cut:continue
      if j==0 and b==0:continue
      o[y+j,x]=t[4+j,(x+5)%16]
def esc_(a,k):
  a=a.copy();a[...,:3]=np.clip(a[...,:3]*np.array(k),0,255);return a
SK=g('entity/player/wide/steve')
def amigo(tipo=0):
  # sentado no toco, de frente: cabeca, tronco, coxa encurtada e canela
  a=SK.copy()
  if tipo:
    r=a[...,0];gg=a[...,1];b=a[...,2];m=a[...,3]>0
    azul=m&(b>r+8);ve=m&(gg>=r-2)&(gg>b+14)&(np.arange(64)[:,None]>=16);pele=m&(r>gg+22)&(r>110)
    l=a[...,:3].mean(2)
    def tom(n,mask,k=1.):
      w=g(n).reshape(-1,4)[:,:3];c=w[np.argsort(w.sum(1))][len(w)//2];a[mask,:3]=np.clip(c[None]*(l[mask]/l[mask].mean())[:,None]*k,0,255)
    tom('block/yellow_wool',azul,.95);tom('block/blue_wool',ve,.8)
    a[pele,:3]*=np.array([.66,.60,.55])
    cab=np.zeros_like(m);cab[0:16,0:32]=True;cab&=m&~pele&(l<125)&(l>45);a[cab,:3]*=np.array([.52,.47,.45])
    jq=m&~azul&~ve&~pele&~cab&(r>b+8)&(l>50)&(l<165);jq[:16]=False;tom('block/red_wool',jq,.85)
  o=np.zeros((28,16,4))
  c=lambda x,y,w,h:a[y:y+h,x:x+w]
  cola_(o,c(20,20,8,10),4,8);cola_(o,c(20,36,8,10),4,8)
  cola_(o,c(44,20,4,11),0,8);cola_(o,c(36,52,4,11),12,8)
  o[18,0:4]=c(44,31,4,1)[0];o[18,12:16]=c(36,63,4,1)[0]
  cola_(o,c(8,8,8,8),4,0)
  for x,(sx,sy) in((4,(4,20)),(8,(20,52))):
    L_=c(sx,sy,4,12);cola_(o,esc_(L_[5:8],(1.18,)*3),x,18);cola_(o,esc_(L_[5:12],(.74,)*3),x,21)
  o[21:28,7]=esc_(o[21:28,7:8],(.8,.8,.8))[:,0];return o
IL=np.array(Image.open(R+'../../../proximas/26.4/assets/minecraft/textures/gui/sprites/friends/illustrations_00.png').convert('RGBA')).astype(float)
def amigos():
  o=nova();ilha(o)
  tora=IL[22:32,24:48];fogo=IL[17:32,54:74]
  # toco: tora deitada com a ponta para a fogueira
  cola_(o,tora[:,3:24],0,18);cola_(o,tora[:,3:24][:,::-1],43,18)
  cola_(o,fogo,22,13)
  A=amigo(0);B_=amigo(1);cola_(o,A,1,0);cola_(o,B_[:,:],47,0)
  # pes na grama
  return o
def barraca():
  o=nova();ilha(o)
  tb=g('block/oak_planks');rd=g('block/red_wool')[3:13,3:13];wh=g('block/white_wool')[3:13,3:13];al=g('block/target_side')
  X0,X1=14,50
  for y in range(6,28):
    for x in range(X0+2,X1-2):o[y,x]=esc_(tb[y%16:y%16+1,x%16:x%16+1],(.42,.40,.40))[0,0]
  cola_(o,al[1:15],24,7)
  for y in range(6,28):
    for i,x in enumerate((X0+2,X0+3,X1-4,X1-3)):o[y,x]=esc_(g('block/oak_log')[y%16:y%16+1,8+i%2:9+i%2],(1.0,1.0,1.0) if i%2==0 else (.8,.8,.8))[0,0]
  for y in range(21,28):
    for x in range(X0+1,X1-1):
      k=1.22 if y==21 else .62 if y==22 else 1.0
      o[y,x]=esc_(tb[(y-20)%8:(y-20)%8+1,x%16:x%16+1],(k,)*3)[0,0]
  # toldo listrado em la
  for x in range(X0,X1):
    s=(x-X0)//4;t=rd if s%2==0 else wh;pos=(x-X0)%4
    top=0 if 2<=x-X0<X1-X0-2 else 1
    for y in range(top,9):
      if y==8 and pos in(0,3):continue
      k=1.1-.035*y;k*=1 if y<6 else .86
      o[y,x]=esc_(t[y%10:y%10+1,x%10:x%10+1],(k,)*3)[0,0];o[y,x,3]=255
  for x in range(X0+2,X1-2):o[9,x,:3]*=.6
  cola_(o,g('item/armor_stand')[0:16],-1,13)
  ch=np.zeros((14,14,4));c=g('entity/chest/normal')
  ch[0:5]=c[14:19,14:28];ch[4:14]=c[33:43,14:28];
  ch[3:7,6:8]=c[1:5,1:3];cola_(o,ch,50,14)
  return o
def reduz(a,n):
  i=Image.fromarray(a.clip(0,255).astype('uint8'));return np.array(i.resize((n,n),Image.BOX)).astype(float)
def disco_(n,qual):
  a=g('environment/sun') if qual=='sol' else g('environment/moon_phases')[:32,:32]
  yy,xx=np.nonzero(a[...,:3].sum(2)>330);c=a[yy.min():yy.max()+1,xx.min():xx.max()+1]
  o=reduz(c,n);r=n/2
  for y in range(n):
    for x in range(n):
      o[y,x,3]=255 if ((x+.5-r)**2+(y+.5-r)**2)**.5<=r+.05 else 0
  return o
def lua(n=13):
  o=disco_(n,'lua');b=g('environment/moon_phases')[:32,:32];liso=np.median(o[2:-2,2:-2,:3].reshape(-1,3),0)
  # rosto refeito no tamanho pequeno: palpebra 3 px, pupila 1 px, boca reta
  for y in range(n):
    for x in range(n):
      if o[y,x,3]:o[y,x,:3]=np.clip(np.array([222,222,222])*(1.04-.022*y-.01*abs(x-n//2)+.02*((x*7+y*5)%3-1)),0,255)
  k=(46,46,48)
  for x in(3,4,8,9):o[4,x,:3]=k
  o[5,4,:3]=k;o[5,9,:3]=k
  for x in range(4,9):o[8,x,:3]=k
  return o
def rampa_(n):
  a=g(n).reshape(-1,4);a=a[a[:,3]>200][:,:3];return a[np.argsort(a.sum(1))]
def arvore(o,folha,tronco='block/oak_log'):
  # copa em moitas redondas, como as folhas GM, luz de cima pela esquerda
  F_=rampa_(folha);tr=g(tronco);r=np.random.default_rng(8)
  mt=rampa_(tronco if 'cherry' not in tronco else 'block/oak_log')
  for y in range(12,28):
    for i,x in enumerate((52,53,54,55)):
      if y<27 or 1:o[y,x,:3]=mt[int((len(mt)-1)*np.clip((.92,.75,.5,.25)[i]+r.uniform(-.08,.08),0,1))]*(.72 if y<17 else 1);o[y,x,3]=255
  for x,y,q in((51,27,.8),(56,27,.3),(51,16,.6),(50,15,.6),(56,16,.3),(57,15,.3)):o[y,x,:3]=mt[int((len(mt)-1)*q)]*.85;o[y,x,3]=255
  # moitas de tras para a frente; cada uma tem claro em cima e sombra embaixo
  for cx,cy,R0,k in((54,8,5.5,.10),(49,10.5,3.6,.38),(59.2,10.5,3.4,.30),(54.2,11.8,3.6,.34),(50,5.6,3.9,.58),(58,5.6,3.8,.50),(54,3.4,3.4,.68),(54.2,8.2,3.3,.52)):
    for y in range(0,17):
      for x in range(43,64):
        dx,dy=x+.5-cx,y+.5-cy;e=(dx*dx+dy*dy)**.5/R0
        if e<=1:
          l=(-dx*.5-dy)/R0;q=k+l*.42+r.uniform(-.06,.06);o[y,x,:3]=F_[int((len(F_)-1)*np.clip(q,0,1))]*(1 if l>-.55 or e<.7 else .80);o[y,x,3]=255
DX=1
def girassol(o):
  # centro da flor espelhado com o centro do sol (casa no meio)
  f=g('block/sunflower_front');b=g('block/sunflower_bottom');xs=np.nonzero(f[...,3].max(0))[0];X=63-int(xs.max())
  cola_(o,b,X-DX,13);cola_(o,f,X-DX,1)
def casa(planta='carvalho'):
  o=nova();ilha(o)
  cola_(o,disco_(14,'sol'),1,1)

  tb=g('block/oak_planks');tj=g('block/bricks');lg=g('block/oak_log')
  X0,X1=21,43
  for y in range(14,28):
    for x in range(X0,X1):o[y,x]=esc_(tb[y%16:y%16+1,x%16:x%16+1],(1.08,)*3)[0,0]
  # empena
  for y in range(6,14):
    w=(y-4)
    for x in range(32-w-1,32+w+1):
      if X0<=x<X1:o[y,x]=esc_(tb[y%16:y%16+1,x%16:x%16+1],(1.0,)*3)[0,0]
  for y in range(14,28):
    for x in(X0,X1-1):o[y,x]=esc_(lg[y%16:y%16+1,9:10],(1,)*3)[0,0]
  # telhado de tijolo, em escadinha
  tel=[v for v in tj.reshape(-1,4)[:,:3] if v[0]>v[2]+45];tel=np.array(sorted(tel,key=lambda v:v.sum()))
  for i in range(14):
    y=2+i
    for s in(-1,1):
      for w in range(4):
        x=(31-i+w if s<0 else 32+i-w)
        if not 0<=x<64 or y+0>35:continue
        q=(.8,.6,.4,.08)[w]+rng.uniform(-.1,.1);o[y,x,:3]=tel[int((len(tel)-1)*np.clip(q,0,1))]*(1 if s<0 else .9);o[y,x,3]=255
  # chamine, encostada no telhado
  for y in range(1,12):
    for x in range(36,39):
      if o[y,x,3]==0:
        q=.8 if x==36 else .55 if x==37 else .3;o[y,x,:3]=tel[int((len(tel)-1)*q)]*(1.12 if y==1 else .86 if y%3==1 else 1);o[y,x,3]=255
  # porta e janela acesa
  dr=np.array(sorted(g('block/oak_door_bottom').reshape(-1,4)[:,:3].tolist(),key=sum));Q=lambda f:dr[int((len(dr)-1)*f)]
  for y in range(18,28):
    for x in range(29,35):
      bd=x in(29,34) or y==18;o[y,x,:3]=Q(.93) if bd else Q(.45 if y<23 else .3)
  o[23,33,:3]=(232,232,232)
  y0=np.array([254,233,138.]);y1=np.array([254,194,73.])
  for y in range(19,23):
    for x in range(30,34):
      if y>19 and y<22:o[y,x,:3]=y0 if (x+y)%3 else y1
  for X in(23,37):
    for y in range(18,23):
      for x in range(X,X+4):o[y,x,:3]=(y0 if y<20 else y1) if (y not in(18,22)) else Q(.15)
  for x in(31,32):
    for y in(10,11):o[y,x,:3]=y0 if y==10 else y1
  # cerca: terreno so seu
  for a_,b_,p_ in((2,20,2),(44,62,45)):
    for x in range(a_,b_):
      for y in(22,25):o[y,x]=esc_(tb[1:2,x%16:x%16+1],(1.12 if y==22 else .95,)*3)[0,0]
    for x in range(p_,b_,5):
      for d in(0,1):
        for y in range(20,28):
          if x+d<b_:o[y,x+d]=esc_(tb[2:3,(x*3+y)%16:(x*3+y)%16+1],((1.25,1.0)[d],)*3)[0,0]
  # a planta fica na frente da cerca
  if planta=='carvalho':arvore(o,'block/oak_leaves')
  elif planta=='cerejeira':arvore(o,'block/cherry_leaves','block/cherry_log')
  else:girassol(o)
  return o
RE={'friends':amigos(),'minigames':barraca(),'private_server':casa()}
if __name__=='__main__':
  S=Image.new('RGB',(64*12*2+30,36*12*2+30),(60,48,38))
  for i,k in enumerate(RE):
    b=im(RE[k]).resize((768,432),0);S.paste(b,(10+i%2*778,10+i//2*442),b)
  S.save('/tmp/w/r3.png')
