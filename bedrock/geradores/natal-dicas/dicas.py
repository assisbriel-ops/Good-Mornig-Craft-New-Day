"""34 dicas animadas do Bedrock com a Alex, os blocos e as pecas de interface da GM.
Mesmo tamanho de folha e mesmos quadros do original: os .json do jogo continuam valendo."""
from motor import *
import json,glob
O='/mnt/project-files/criacao-de-natal/bedrock-dicas/originais/ui/game_tip_animations/'
SK=pele()
px=lambda p:Image.open(p).convert('RGBA')
# cores tiradas da tecla de madeira da GM
_k=np.asarray(px(UI+'keyboard_tooltip_background.png'))
ESC,FACE,BEI=[tuple(int(v) for v in _k[y,x]) for x,y in((8,0),(8,6),(3,6))]
LADO=tuple(int(v) for v in _k[14,8]); LADO2=tuple(int(v) for v in _k[8,1])
PRE=tuple(int(v) for v in np.asarray(px(UI+'sneak_pressed.png'))[11,4])
CREME=(243,238,228,255)
L={'W':'10001 10001 10101 11011 10001','A':'01110 10001 11111 10001 10001','S':'01111 10000 01110 00001 11110','D':'11110 10001 10001 10001 11110',
 'Z':'11111 00010 00100 01000 11111','Q':'01110 10001 10101 10010 01101','B':'11110 10001 11110 10001 11110',
 'shift':'0001000 0011100 0111110 0001000 0001000','enter':'0000001 0010001 0111111 0010000 0000000'}
def letra(im,t,x,y,c=ESC):
    for j,l in enumerate(L[t].split()):
        for i,v in enumerate(l):
            if v=='1': im.putpixel((x+i,y+j),c)
def tecla(w,t=None,aperta=False,h=13):
    im=Image.new('RGBA',(w,h+2)); y0=2 if aperta else 0; b=h+2; lado=2 if aperta else 4
    a=np.zeros((h+2,w,4),np.uint8); a[y0:b,:]=ESC; a[y0,[0,-1]]=0; a[b-1,[0,-1]]=0
    a[y0+1:b-1,1:-1]=LADO2; a[b-1-lado:b-1,2:-2]=LADO
    f=PRE if aperta else FACE; a[y0+1:b-1-lado,2:-2]=f; a[y0+1,2:-2]=BEI
    im=Image.fromarray(a)
    if t: g=len(L[t].split()[0]); letra(im,t,(w-g)//2,y0+(b-1-lado-y0-5)//2+1)
    return im
def _mouse():
    a=np.asarray(px(SPR+'toast/mouse.png')).copy(); a[a[...,3]<200]=0; return a
M0=_mouse(); ys,xs=np.nonzero(M0[...,3]); BX=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
RC=np.asarray(px(SPR+'toast/right_click.png')).copy(); RC[RC[...,3]<200]=0
def mouse(b=None):
    a=M0.copy()
    if b=='d': a=RC.copy()
    if b=='e':
        d=(RC!=M0).any(-1)&(RC[...,3]>0); x=xs[ys>ys.max()-6]; e=x.min()+x.max()
        for j,i in zip(*np.nonzero(d)): a[j,e-i]=RC[j,i]
    return Image.fromarray(a).crop(BX)
def mao(toca=False):
    a=np.asarray(px(UI+'touch_glyph_color.png')).copy()
    if not toca: k=a[...,2].astype(int)-a[...,0]>40; a[k]=0
    ys,xs=np.nonzero(np.asarray(px(UI+'touch_glyph_color.png'))[...,3]); return Image.fromarray(a).crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def balao(n):
    """n: 0 nada, 1 pequeno, 2 medio, 3.. cheio com n-3 pontos"""
    if n<=0: return Image.new('RGBA',(1,1))
    f=px(UI+'flyout.png'); bb=f.getbbox(); f=f.crop(bb)
    if n==1: return f.resize((8,6),0)
    a=np.asarray(f).copy(); esc=(a[...,3]>0)&(a[...,:3].sum(-1)<250); cor=a[3,f.width//2-2] if False else np.array(CREME)
    cl=~esc&(a[...,3]>0); xs=np.nonzero(esc.any(0))[0]; grupos=np.split(xs,np.where(np.diff(xs)>1)[0]+1)
    base=a[1,f.width//2].copy()
    for k,g in enumerate(grupos):
        # apaga pontos (e a sombra ao lado) que ainda nao apareceram
        if k>=n-3:
            for j in np.nonzero(esc.any(1))[0]: a[j,max(g[0]-1,0):g[-1]+2]=base
    f=Image.fromarray(a)
    return f.resize((14,10),0) if n==2 else f
def poe(im,s,x,y): im.alpha_composite(s,(int(x),int(y))); return im
class F:
    """um quadro: cena 3D + pecas de tela"""
    def __init__(s,w,x0,oy=52,ox=11): s.w=w;s.x0=x0;s.c=Cena(w,64,x0+ox,oy,S=2);s.p=[]
    def alex(s,**k):
        k.setdefault('yaw',-20);k.setdefault('head',(0,-15)); boneco(s.c,SK,**k); return s
    def peca(s,i,x,y): s.p.append((i,x,y)); return s
    def fim(s):
        im=s.c.sai()
        for i,x,y in s.p: poe(im,i,x,y)
        if s.x0: im.paste((0,0,0,0),(0,0,s.x0,64))
        return im
DICAS={}
def dica(*n):
    def d(f):
        for x in n: DICAS[x]=f
        return f
    return d
anda=lambda t,a=38:dict(ra=(a*np.sin(t),0),la=(-a*np.sin(t),0),rl=(-a*np.sin(t),0),ll=(a*np.sin(t),0))
COL=(150,128,112)
@dica('break-block-mouse','break-block-touch')
def _(q,n,w,x0,nome):
    f=F(w,x0,oy=48); bate=2<=q<=11; k=q-12
    f.alex(e=1.18,ra=((30,75)[q%2],-12) if bate else (0,0),head=(8 if bate else 4,-15))
    if q<12: f.c.cubo((-5,0,15),'grama',quebra=min(9,q-2) if q>=2 else None)
    elif q<17:
        rng=np.random.default_rng(5)
        for i in range(12):
            v=rng.uniform(-1,1,3); t=k+.6; l=5.2-.75*t
            p=np.array([2,7,22])+v*[6,5,6]+t*v*[2.4,.6,2.4]+[0,2.6*t-1.15*t*t,0]; p[1]=max(p[1],0)
            f.c.cubo(p-l/2,'grama' if i%3==0 else 'dirt',l,M=Ry(20*i)) if l>1 else None
    if 'mouse' in nome: f.peca(mouse('e' if bate else None),w-11,28+(q==1))
    else: f.peca(mao(bate),w-12,30+(q==1))
    return f.fim()
@dica('camera-mouse','camera-touch')
def _(q,n,w,x0,nome):
    f=F(w,x0,ox=14); s=np.sin(q/n*2*np.pi)
    f.alex(yaw=-20-70*s,head=(-6*s,-15*np.cos(q/n*2*np.pi)),ra=(6,4),la=(-6,4))
    dx=round(5*s)
    if 'mouse' in nome: f.peca(mouse(),w-16+dx,28)
    else: f.peca(mao(),w-18+dx,30)
    return f.fim()
@dica('chat-open-mouse','chat-open-touch')
def _(q,n,w,x0,nome):
    f=F(w,x0); b=[0,0,1,2,3,4,5,6,6,6,6,6,6,6,6,6,6,6,5,4,3,2,2,1][q]
    fala=2<=q<=20
    f.alex(ra=(0,0),la=(78+8*np.sin(q*1.1),10) if fala else (0,0),head=(-3*(q%4<2) if fala else 0,-15))
    f.peca(balao(b),x0+24,4 if b>2 else 9)
    if 'mouse' in nome:
        f.peca(tecla(17,'enter',q in(1,2)),w-19,36)
    return f.fim()
def poebloco(f,q,b,pos):
    B=(b,7)
    if q<4: f.alex(e=1.18,segura=B,ra=(12,0))
    elif q<7: f.alex(e=1.18,segura=B,ra=((-30,-10,40)[q-4],14),head=(6,-15))
    else: f.alex(e=1.18,ra=((80,45,20,0)[q-7],-10),head=(6,-15)); f.c.cubo(np.array(pos)+[0,(3,-1,0,0)[q-7]*.8,0],b)
    if q<7: f.c.chao(pos,16,COL)
@dica('place-block-mouse','place-block-touch')
def _(q,n,w,x0,nome):
    f=F(w,x0,oy=46); f.c.cubo((2,0,15),'oak_planks')
    poebloco(f,q,'oak_planks',(-14,0,15))
    if 'mouse' in nome: f.peca(mouse('d' if q==2 else None),w-11,30+(q==1))
    elif q<7: f.peca(mao(q==2),x0+29,46+(q==1))
    return f.fim()
@dica('crafting-table-place-mouse','crafting-table-place-touch')
def _(q,n,w,x0,nome):
    f=F(w,x0,oy=48); poebloco(f,q,'bancada',(-5,0,15))
    if 'mouse' in nome: f.peca(mouse('d' if q==2 else None),w-13,28+(q==1))
    elif q<7: f.peca(mao(q==2),x0+28,42+(q==1))
    return f.fim()
@dica('crafting-table-use-mouse')
def _(q,n,w,x0,nome):
    f=F(w,x0,oy=48); f.c=Cena(w,64,x0+20,44,esc=1.7,S=2); e=(0,0,.6,0)[q]
    f.c.cubo((-8-e/2,0,-8-e/2),'bancada',16+e)
    f.peca(mouse('d' if q==2 else None),w-13,26+(q==1))
    return f.fim()
@dica('emote-mouse','emote-touch')
def _(q,n,w,x0,nome):
    f=F(w,x0,ox=12); on=3<=q<=12
    f.alex(ra=(178,24+16*np.sin(q*1.5)) if on else ((60 if q in(2,13) else 0),0),la=(0,8 if on else 0),rolo=-5 if on else 0,head=(-6 if on else 0,-15))
    if 'mouse' in nome: f.peca(tecla(15,'B',q in(1,2)),w-17,36)
    return f.fim()
def sombra(f,h):
    k=max(.45,1-h/26); l=17*k; f.c.chao((-l/2,-.5,-l/2),l,(92,74,66),True)
def voo(f,h,**k): sombra(f,h); f.alex(pos=(0,h,0),**k)
ch=lambda q:1.2*np.sin(q*.8)
@dica('fly-mouse','fly-touch')
def _(q,n,w,x0,nome):
    f=F(w,x0,oy=56); t=np.clip((q-5)/6,0,1); h=11*t*t*(3-2*t); 
    if q>18: h*=1-(q-18)/5
    voo(f,h+(ch(q) if 11<=q<=18 else 0),ra=(0,14*t),la=(0,14*t),rl=(8*t,0),ll=(-8*t,0))
    ap=q in(2,4)
    f.peca(tecla(38,None,ap,11),w-40,40) if 'mouse' in nome else f.peca(mao(ap),w-15,34+(q in(1,3)))
    return f.fim()
@dica('stop-fly-mouse','stop-fly-touch')
def _(q,n,w,x0,nome):
    f=F(w,x0,oy=56); t=np.clip((q-5)/5,0,1); h=11*(1-t*t)
    if q>15: u=(q-15)/7; h=11*u*u*(3-2*u)
    a=h/11; voo(f,h+(ch(q) if q<5 else 0),agacha=2 if q==10 else 0,ra=(0,14*a),la=(0,14*a),rl=(8*a,0),ll=(-8*a,0))
    ap=q in(2,4)
    f.peca(tecla(34,None,ap,11),w-35,40) if 'mouse' in nome else f.peca(mao(ap),w-14,34+(q in(1,3)))
    return f.fim()
@dica('fly-up-mouse')
def _(q,n,w,x0,nome):
    f=F(w,x0,oy=58); h=[3,3,3,3,1,0,1,7,11,12,12,8,5][q]; sobe=7<=q<=10; en=4<=q<=6
    sombra(f,h); f.alex(pos=(0,h,0),agacha=3 if en else 0,lean=14 if en else (-4 if sobe else 0),
        ra=(-25,8) if en else ((8,4) if sobe else (0,14)),la=(-25,8) if en else ((8,4) if sobe else (0,14)),head=(-14 if sobe else 0,-15),rl=(8,0),ll=(-8,0))
    if sobe:
        for i,(x,y) in enumerate([(-6,0),(5,1),(-1,3),(8,-2)]):
            k=q-7; s=3-(k+i%2)//2 if k<3 else 1
            f.peca(Image.new('RGBA',(max(s,1),)*2,CREME),x0+11+x*(1+.25*k),56+y-k)
    f.peca(tecla(38,None,4<=q<=10,11),w-40,40); return f.fim()
@dica('fly-down-mouse')
def _(q,n,w,x0,nome):
    f=F(w,x0,oy=58); h=np.interp(q,[0,2,9,11,17],[12,12,2,1.5,12]); d=2<=q<=8
    voo(f,h,lean=16 if d else 0,agacha=2 if d else 0,ra=(-18,12) if d else (0,14),la=(-18,12) if d else (0,14),head=(14 if d else 0,-15),rl=(8,0),ll=(-8,0))
    f.peca(tecla(19,'shift',1<=q<=9),w-21,38); return f.fim()
@dica('jump-mouse')
def _(q,n,w,x0,nome):
    f=F(w,x0,oy=55,ox=14); h=(0,5,9,5,0)[q]; sombra(f,h) if h else None
    f.alex(pos=(0,h,0),**(anda(1.2,34) if h else {})); f.peca(tecla(38,None,q in(1,2),11),w-41,38); return f.fim()
@dica('movement-mouse','movement-ZQSD-mouse','movement-touch')
def _(q,n,w,x0,nome):
    f=F(w,x0,ox=13); s=(0,1,.7,0,-1,-.7)[q]; f.alex(pos=(0,abs(s)*1.2,0),**anda(np.arcsin(s),40))
    if 'touch' in nome: return f.fim()
    c,b=('Z','QSD') if 'ZQSD' in nome else ('W','ASD')
    x=w-41; f.peca(tecla(13,c,q%3!=0),x+13,25)
    for i,l in enumerate(b): f.peca(tecla(13,l),x+13*i,39)
    return f.fim()
def agach(q0,q,f):
    if q<q0: f.alex()
    else: s=np.sin((q-q0)/6*2*np.pi)*26; f.alex(agacha=3,lean=24,ra=(s*.8-8,0),la=(-s*.8-8,0),rl=(-s,0),ll=(s,0),head=(0,-15))
@dica('sneak-mouse','sneak-touch','stop-sneaking-touch')
def _(q,n,w,x0,nome):
    f=F(w,x0,ox=13); agach(1 if nome=='sneak-touch' else 3,q,f)
    if nome=='sneak-mouse': f.peca(tecla(19,'shift',q>=2),w-22,38)
    if nome=='stop-sneaking-touch': f.peca(px(UI+('sneak_pressed.png' if q>=2 else 'sneak.png')),w-24,32)
    return f.fim()
@dica('swim-mouse','swim-touch')
def _(q,n,w,x0,nome):
    f=F(w,x0,ox=12,oy=54); t=q/8*2*np.pi; a=(q/8*360)%360; p=np.sin(2*t)*22
    f.alex(pos=(0,3+1.2*np.sin(t),0),lean=26,piv=1,head=(-18,-15),ra=(180-a,10),la=(180-a+180,10),rl=(p,0),ll=(-p,0),yaw=-10)
    AZ=[(88,150,226,255),(160,205,245,255)]
    for i,(x,y,fz) in enumerate([(1,20,0),(25,14,3),(4,44,5),(23,42,2),(28,28,6)]):
        k=(q+fz)%8
        if k<5: f.peca(Image.new('RGBA',(2 if k<3 else 1,)*2,AZ[i%2]),x0+x+(k//2)*(1 if x>10 else -1)*.5+.5,max(2,y+k*k//3))
    if 'mouse' in nome: f.peca(tecla(38,None,True,11),w-40,40)
    return f.fim()
# ---------- barra e inventario ----------
def item(p,s=16):
    i=px(T+p+'.png'); i=i.crop((0,0,i.width,i.width)); return i if s==i.width else i.resize((s,s),0)
def cubinho(b,s=10):
    c=Cena(s,s+2,s/2,s*.98,esc=s/22.8,S=8); c.cubo((-8,0,-8),b); return c.sai()
IT=['item/iron_sword','item/iron_pickaxe','item/iron_axe','item/iron_shovel','block/torch','block/oak_planks','item/bread','item/apple','item/water_bucket']
AN=(214,160,96,255);AN2=(150,92,46,255);SL=(110,92,82,255)
def barra(f,x,y,sel):
    for i in range(9):
        a=np.zeros((5,5,4),np.uint8);a[:]=SL;a[[0,0,4,4],[0,4,0,4]]=0
        c=np.asarray(item(IT[i])).reshape(-1,4); m=c[c[:,3]>200][:,:3].mean(0); a[1:4,1:4]=[*np.minimum(m*1.15,255),255]
        f.peca(Image.fromarray(a),x+6*i+1,y+1)
    if sel is not None:
        a=np.zeros((7,7,4),np.uint8);a[[0,6],1:6]=AN;a[1:6,[0,6]]=AN;a[6,1:6]=AN2;a[1:6,6]=AN2; f.peca(Image.fromarray(a),x+6*sel,y)
def icone(k): return cubinho('oak_planks',16) if 'planks' in IT[k] else item(IT[k])
@dica('hotbar-mouse','hotbar-touch')
def _(q,n,w,x0,nome):
    f=F(w,x0); x=w-56
    if 'mouse' in nome: barra(f,x,38,q); f.peca(icone(q),min(max(x+6*q-5,x),x+39),19)
    else:
        s=5 if q>=4 else 0; barra(f,x,30,s); f.peca(icone(s),min(max(x+6*s-5,x),x+39),11)
        if 1<=q<=4: f.peca(mao(q==3),x+26,(38,36,31,36)[q-1])
    return f.fim()
def painel(w,h):
    p=px(T+'gui/container/crafting_table.png').crop((4,70,4+w,70+h)) if False else px(T+'gui/container/inventory.png').crop((100,3,100+12,3+8))
    a=np.asarray(p)[...,:3].reshape(-1,3).mean(0); rng=np.random.default_rng(2)
    g=np.zeros((h,w,4)); g[...,:3]=a*(1+.05*np.sin(np.arange(h)*.9)[:,None,None]+.02*rng.standard_normal((h,w,1))); g[...,3]=255
    g[0,:,:3]*=1.12;g[-1,:,:3]*=.78;g[:,-1,:3]*=.86;g[[0,0,-1,-1],[0,-1,0,-1]]=0
    return Image.fromarray(g.clip(0,255).astype(np.uint8))
def furo(s):
    a=np.zeros((s,s,4),np.uint8);a[:]=(98,77,68,255);a[0,:]=(80,61,53,255);a[[0,0,-1,-1],[0,-1,0,-1]]=0;return Image.fromarray(a)
@dica('open-inventory-mouse','open-inventory-touch')
def _(q,n,w,x0,nome):
    f=F(w,x0); f.peca(painel(46,34),x0,16)
    for i in range(4):
        X,Y=x0+2+13*(i%2),20+13*(i//2); f.peca(furo(12),X,Y)
        if i%2: f.peca(cubinho('oak_planks',10),X+1,Y)
    a=np.zeros((5,5,4),np.uint8)
    for j,r in enumerate(('00100','00110','11111','00110','00100')): a[j,[c=='1' for c in r]]=(92,68,56,255)
    f.peca(Image.fromarray(a),x0+27,30); f.peca(furo(12),x0+33,26)
    s=px(T+'item/stick.png'); s=s.crop(s.getbbox()); s=s.resize((10,10),Image.BOX); sa=np.asarray(s).copy(); sa[...,3]=np.where(sa[...,3]>110,255,0); f.peca(Image.fromarray(sa),x0+34,27)
    return f.fim()
GR=['oak_planks','birch_planks','spruce_planks','jungle_planks', 'grama','sand','stone','bricks', 'red_wool','yellow_wool','lime_wool','light_blue_wool',
 'pink_wool','purple_wool','white_wool','orange_wool', 'gold_block','diamond_block','emerald_block','copper_block', 'melon','pumpkin','hay_block','tnt',
 'cherry_planks','warped_planks','crimson_planks','bamboo_planks','coal_ore','iron_ore','redstone_ore','lapis_ore']
_cb={}
@dica('open-inventory-creative-mouse','open-inventory-creative-touch')
def _(q,n,w,x0,nome):
    b,r=divmod(q,5); d=11*b+(0,2,5,8,10)[r]; W=44; f=F(w,x0); P=painel(W,37)
    g=Image.new('RGBA',(W,33))
    for i,bl in enumerate(GR):
        X,Y=1+i%4*10,1+i//4*11-d
        if -12<Y<34:
            if bl not in _cb: _cb[bl]=cubinho(bl,8)
            t=Image.new('RGBA',(W,33)); t.paste(furo(10),(X,Y)); t.paste(_cb[bl],(X+1,Y),_cb[bl]); g.alpha_composite(t)
    P.alpha_composite(g,(0,2)); a=np.asarray(P).copy(); a[2:-2,-3:-1,:3]=(104,82,72); y=2+int(d/55*24); a[y:y+9,-3:-1,:3]=(243,238,228)
    f.peca(Image.fromarray(a),x0,14); return f.fim()
def folha(nome):
    j=json.load(open(O+nome+'.json')); fr=j['frames']; w=fr[0]['sourceSize']['w']; n=len(fr); x0=fr[0]['frame']['x']
    t=px(O+nome+'.png').size; im=Image.new('RGBA',t)
    qs=[DICAS[nome](q,n,w,x0,nome) for q in range(n)]
    for q,i in enumerate(qs): im.paste(i,(q*w,0))
    return im,qs,[x['duration'] for x in fr],w,x0
if __name__=='__main__':
    S='/home/user/w/saida/textures/ui/game_tip_animations/'; os.makedirs(S,exist_ok=True)
    nomes=sorted(f.split('/')[-1][:-5] for f in glob.glob(O+'*.json')); assert set(nomes)==set(DICAS),set(nomes)^set(DICAS)
    so=sys.argv[1:]
    for n in nomes:
        if so and n not in so: continue
        folha(n)[0].save(S+n+'.png')
    from PIL import ImageDraw
    for k in range(0,len(nomes),12):
        c=Image.new('RGB',(1980,12*140),(45,34,32)); d=ImageDraw.Draw(c)
        for r,n in enumerate(nomes[k:k+12]):
            i=px(S+n+'.png'); w=json.load(open(O+n+'.json'))['frames'][0]['sourceSize']['w']; m=i.width//w; v=min(m,1980//(w*2+4)); d.text((2,r*140),n,'white')
            for q in range(v):
                u=q*(m-1)//max(1,v-1); t=i.crop((u*w,0,u*w+w,64)).resize((w*2,128),0); c.paste(t,(q*(w*2+4),r*140+12),t)
        c.save(f'/home/user/w/v{k//12}.png')
