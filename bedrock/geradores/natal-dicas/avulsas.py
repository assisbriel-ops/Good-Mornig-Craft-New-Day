"""39 imagens avulsas do Bedrock com a arte da GM."""
from bichos import *
from dicas import px,poe,cubinho,furo,mouse,CREME,SK,item
from PIL import ImageDraw,ImageChops
ORI='/mnt/project-files/criacao-de-natal/bedrock-dicas/originais/ui/'
OUT='/home/user/w/saida/textures/ui/'
P264=R+'proximas/'
ST=pele('wide/steve')
def im(a): return Image.fromarray(np.clip(np.rint(a),0,255).astype(np.uint8),'RGBA')
def salva(i,n):
    o=px(ORI+n+'.png'); assert i.size==o.size,(n,i.size,o.size)
    os.makedirs(os.path.dirname(OUT+n),exist_ok=True); i.save(OUT+n+'.png')
def T16(n,c=None):
    a=tex(n); return im(tint(a,c) if c is not None else a)
def esc(i,k): return i.resize((i.width*k,i.height*k),0)
def luz(i,k):
    a=np.asarray(i).astype(float).copy(); a[...,:3]*=k; return im(a)
def grama(): return im(bloco('grama')[1])
def ladr(im_,t,x,y): im_.paste(t,(x,y),t)
def rampa_de(n,k=8):
    a=tex(n).reshape(-1,4); a=a[a[:,3]>200][:,:3]; a=a[np.argsort(a.sum(1))]; return np.array([a[int(t*(len(a)-1))] for t in np.linspace(.02,.98,k)])
OURO=rampa_de('block/gold_block'); LV=tex('block/red_wool')
SLOT=(98,77,68,255)
# ---- presentes ----
def presente(w,h,cx_,laco=1):
    rng=np.random.default_rng(3); a=np.tile(LV,(h//16+1,w//16+1,1))[:h,:w].copy()
    a[...,:3]*=.86; a[0,:,:3]*=1.25; a[1,:,:3]*=1.1; a[-2:,:,:3]*=.68; a[:,0,:3]*=1.12; a[:,-1,:3]*=.75
    i=im(a); d=ImageDraw.Draw(i); o=lambda k:tuple(int(v) for v in OURO[k])
    f=lambda k:o(k)
    y=h*13//32
    for j,k in enumerate((5,6,4,3,1)): d.line((0,y-2+j,w,y-2+j),fill=f(k))
    for j,k in enumerate((5,6,4,3,1)): d.line((cx_-2+j,0,cx_-2+j,h),fill=f(k))
    # laco: duas voltas em espiral macia e pontas
    A=np.asarray(i).astype(float).copy(); yy,xx=np.mgrid[:h,:w]
    s=min(w/32,h/32,1.15)
    for sx in(-1,1):
        X=(xx-cx_)*sx/s; Y=(yy-y)/s
        r=np.hypot((X-6.3)/6.2,(Y+2.6)/5.0+.12*(X-6)/6); m=(r<1)&(X>.3)
        L=np.clip(.62-.55*(Y+2.6)/5-.25*sx*0+.25*np.cos(r*7),0,1)
        A[m,:3]=OURO[(L[m]*7).round().astype(int)]; mi=(abs(Y+1.9-(X-1)*.12)<.75)&(X>2)&(X<7.5); A[mi,:3]=OURO[1]*.8
        u=X-1.2-Y*.62; t=(Y>1)&(Y<13)&(abs(u)<2.2)&~((Y>10.5)&(abs(u)<(Y-10.5)*.8)); A[t,:3]=OURO[np.clip(5-(Y[t]/3).astype(int)+(u[t]<0),1,7).astype(int)]
        sb=(Y>1)&(Y<14)&(u>=2.2)&(u<3.2); A[sb,:3]*=.72
    X=(xx-cx_)/s;Y=(yy-y+1)/s; m=(abs(X)<2.4)&(abs(Y)<2.8); A[m,:3]=OURO[np.clip(6-(Y[m]+2.8)*.8,1,7).round().astype(int)]
    return im(A)
def moldura(w,h,esp=1):
    """plaquinha escura da GM, para as imagens que tem moldura"""
    a=np.zeros((h,w,4)); a[...,3]=255; a[...,:3]=(98,77,68); a[1:-1,1:-1,:3]=(84,64,56); a[0,:,:3]=(150,112,90);a[:,0,:3]=(150,112,90);a[-1,:,:3]=(54,38,32);a[:,-1,:3]=(54,38,32); a[[0,0,-1,-1],[0,-1,0,-1]]=0
    return im(a)
def presentes():
    salva(presente(57,32,17),'gift_featured'); salva(presente(32,32,16),'gift_square')
    for n,w,h,c in(('promo_holiday_gift_long',59,38,18),('promo_holiday_gift_small',38,38,19)):
        m=moldura(w,h); m.paste(presente(w-2,h-2,c-1),(1,1)); salva(m,n)
    g=['..11.11..','.1..2..1.','..11211..','111121112','122212222','111121112','111121112','111121112','222222222']
    i=Image.new('RGBA',(9,9))
    for y,l in enumerate(g):
        for x,v in enumerate(l):
            if v=='1': i.putpixel((x,y),(243,238,228,255))
            if v=='2': i.putpixel((x,y),(186,176,160,255))
    salva(i,'gift_glyph')
    def caixinha(cn,la,fi,dim,p=(0,0,0)):
        a,b,c=dim; t=tex('block/'+la); f=tex('block/'+fi); k=lambda u,v:np.tile(t,(int(v)//16+1,int(u)//16+1,1))[:int(v),:int(u)]
        fk=lambda u,v:np.tile(f,(int(v)//16+1,int(u)//16+1,1))[:max(int(v),1),:max(int(u),1)]
        cn.caixa((-a/2,0,-c/2),(a/2,b,c/2),dict(topo=k(a,c),dir=k(c,b),frente=k(a,b)),None,p)
        cn.caixa((-a/2-.8,b-4,-c/2-.8),(a/2+.8,b+.4,c/2+.8),dict(topo=k(a,c),dir=k(c,4),frente=k(a,4)),None,p)
        for lo,hi in(((-1.8,-.1,-c/2-1.2),(1.8,b+.8,c/2+1.2)),((-a/2-1.2,-.1,-1.8),(a/2+1.2,b+.8,1.8))):
            l=np.array(hi)-lo; cn.caixa(lo,hi,dict(topo=fk(l[0],l[2]),dir=fk(l[2],l[1]),frente=fk(l[0],l[1])),None,p)
        for s in(-1,1):
            M=Ry(45)@Rz(s*32); q=fk(7,5); cn.caixa((0 if s>0 else -7,0,-2),(7 if s>0 else 0,4.5,2),dict(topo=fk(7,4),dir=fk(4,5),frente=q,esq=fk(4,5),base=q),M,np.array(p)+[0,b+.6,0])
        cn.caixa((-1.6,0,-1.6),(1.6,3.4,1.6),dict(topo=fk(3,3),dir=fk(3,3),frente=fk(3,3)),Ry(0),np.array(p)+[0,b+.8,0],dz=3)
    for n,l,f in(('blue','light_blue_wool','pink_wool'),('green','lime_wool','yellow_wool'),('pink','pink_wool','lime_wool'),('yellow','yellow_wool','light_blue_wool')):
        cn=Cena(40,40,20,29,S=3,esc=1.12); caixinha(cn,l,f,(16,13,16)); m=moldura(40,40); m.alpha_composite(cn.sai()); salva(m,'promo_gift_small_'+n)
    cn=Cena(61,40,30,27,S=3,esc=1.12); caixinha(cn,'red_wool','white_wool',(34,12,17)); m=moldura(61,40); m.alpha_composite(cn.sai())
    for x,y,c in((8,8,(240,190,70)),(51,30,(120,180,240)),(46,6,(244,160,190)),(12,32,(170,210,90)),(4,18,(243,238,228)),(56,15,(240,190,70))):
        for dx,dy in((0,0),(1,0),(-1,0),(0,1),(0,-1)): m.putpixel((x+dx,y+dy),(*c,255) if dx or dy else (255,250,235,255))
    salva(m,'promo_gift_big')
# ---- icones 24x24 ----
def fundo24(c1,c2):
    a=np.zeros((24,24,4)); a[...,3]=255; a[...,:3]=(52,36,31); a[1:-1,1:-1,:3]=(122,84,64); a[1,1:-1,:3]=(158,114,88); a[-2,1:-1,:3]=(92,62,48); a[[0,0,-1,-1],[0,-1,0,-1]]=0
    t=np.linspace(0,1,20)[:,None,None]; rng=np.random.default_rng(1); a[2:22,2:22,:3]=(np.array(c1)*(1-t)+np.array(c2)*t)*(1+.025*rng.standard_normal((20,20,1)))
    return im(a)
def icones():
    def ic(n,c1,c2,f):
        i=fundo24(c1,c2); f(i); salva(i,'icons/icon_'+n)
    P=lambda t:(lambda i:i.alpha_composite(t,(4,4)))
    ic('best',(34,96,104),(24,70,82),P(T16('item/diamond')))
    ic('blackfriday',(96,58,120),(62,36,86),P(T16('item/name_tag')))
    def folha(i):
        c=rampa_de('block/orange_wool',5); g=['.......1........','......121.......','.1...12321...1..','.121.12321.121..','.12211232112321.','..123212321221..','...1223332221...','.1112233332111..','12222233322222 1','.1122223222211..','...11223221 1...','..122112112221..','...1..1.1..1....','......1.........','.....1..........','................']
        for y,l in enumerate(g):
            for x,v in enumerate(l):
                if v in'123': i.putpixel((x+4,y+4),tuple(int(q) for q in c[int(v)+(1 if y<6 else 0)])+(255,))
    ic('fall',(232,206,158),(214,178,124),folha)
    ic('mashupbrush',(98,120,128),(72,92,102),P(T16('item/brush')))
    def cabide(i):
        d=ImageDraw.Draw(i); w=[tuple(int(q) for q in r) for r in rampa_de('block/oak_planks',5)]; m=(214,214,214)
        d.line((11,5,13,5),fill=m);d.point([(14,6),(14,7),(13,8),(12,9),(10,6)],fill=m)
        for k in range(8): d.line((11-k,10+k//2,11-k,11+k//2),fill=w[4]);d.line((12+k,10+k//2,12+k,11+k//2),fill=w[3])
        d.line((4,15,19,15),fill=w[3]);d.line((4,16,19,16),fill=w[1])
    ic('mashuphanger',(150,70,70),(112,48,52),cabide)
    def mundo(i):
        A=np.asarray(i).astype(float).copy(); ag=np.array([70,130,200.]); te=G*.95; n=np.random.default_rng(12)
        for y in range(24):
            for x in range(24):
                X,Y=(x-11.5)/8,(y-11.5)/8; r=X*X+Y*Y
                if r<1:
                    z=np.sqrt(1-r); v=np.sin(3.2*X+1.2)+np.sin(4.1*Y-2.4*X)+.6*np.sin(5*z+3*Y); b=te if v>.35 else ag
                    if abs(Y)>.86: b=np.array([238,240,240.])
                    A[y,x,:3]=np.clip(b*(.72+.5*max(0,-.5*X-.6*Y+.62*z))*(1+.03*n.standard_normal()),0,255)
        i.paste(im(A))
    ic('mashupworld',(44,40,74),(28,26,52),mundo)
    ic('new',(150,190,206),(196,216,196),P(T16('block/oak_sapling')))
    def primavera(i):
        l=T16('block/azalea_leaves').resize((20,20),0); b=Image.new('RGBA',(20,20),(66,86,34,255)); b.alpha_composite(luz(l,.85)); i.paste(b,(2,2))
        fl=T16('block/allium').crop((4,1,12,9)); i.alpha_composite(fl,(3,3)); i.alpha_composite(T16('block/poppy').crop((5,1,11,7)),(14,4)); i.alpha_composite(T16('block/cornflower').crop((3,1,13,11)),(10,11)); i.alpha_composite(T16('block/dandelion').crop((6,2,11,7)),(4,15))
    ic('spring',(66,86,34),(66,86,34),primavera)
    def sol(i):
        s=ab(T+'environment/sun.png'); m=np.asarray(i).astype(float).copy(); q=s[6:26,6:26,:3]; m[2:22,2:22,:3]=np.minimum(m[2:22,2:22,:3]*(1-q.max(-1,keepdims=True)/255)+q,255); i.paste(im(m))
    ic('summer',(130,190,226),(176,216,232),sol)
    def trailer(i):
        d=ImageDraw.Draw(i)
        for k in range(9): d.line((8+k,6+k*6//8,8+k,18-k*6//8),fill=CREME)
        for k in range(9): i.putpixel((8+k,18-k*6//8),(186,176,160,255))
        for x in range(3,21,3): i.putpixel((x,3),(190,160,130,255));i.putpixel((x,20),(190,160,130,255))
    ic('trailer',(74,58,54),(52,40,38),trailer)
    ic('trending',(104,44,34),(70,28,26),P(T16('block/campfire_fire')))
    def boneco_neve(i):
        t=ab(T+'entity/snow_golem.png'); n=tex('block/snow'); n=im(n)
        d=ImageDraw.Draw(i); d.rectangle((2,18,21,21),fill=(236,242,246,255)); i.alpha_composite(n.crop((0,0,12,9)),(6,12)); i.alpha_composite(n.crop((2,2,10,10)),(8,5))
        for x in range(6,18): i.putpixel((x,20),(196,210,222,255))
        for p in((10,7),(13,7)): i.putpixel(p,(48,40,40,255))
        for p in((10,10),(11,11),(12,11),(13,10)): i.putpixel(p,(90,78,74,255))
        i.putpixel((11,9),(226,130,48,255));i.putpixel((12,9),(226,130,48,255))
        for x in range(8,16): i.putpixel((x,12),(176,46,44,255))
        i.putpixel((14,13),(150,36,38,255));i.putpixel((14,14),(150,36,38,255))
        d.rectangle((9,3,14,4),fill=(66,44,38,255)); d.line((7,5,16,5),fill=(48,32,28,255))
        for x,y in((4,5),(19,8),(4,13),(19,15),(18,3)): i.putpixel((x,y),(236,242,246,255))
    ic('winter',(92,138,176),(130,170,200),boneco_neve)
    t=ab(E+'wandering_trader.png'); i=Image.new('RGBA',(12,12),(60,96,112,255)); f=im(t[8:18,8:16]); h=im(t[8:18,40:48]); f.alpha_composite(h); i.paste(f,(2,1),f)
    a=np.asarray(t[2:6,26:28]); n=im(a); i.alpha_composite(n,(5,6)); salva(i,'sidebar_icons/featured')
# ---- bichos avulsos ----
def nado():
    m=moldura(59,38); cn=Cena(59,38,28,22,S=3,yaw=0,pitch=14,esc=1); salmao(cn,pos=(18,-9,0),yaw=72,e=2.05); m.alpha_composite(cn.sai()); salva(m,'large_fish_bevel')
    m=moldura(47,38); cn=Cena(47,38,22,20,S=3,yaw=0,pitch=14,esc=1); tropical(cn,(70,140,235),(250,160,50),pos=(8,-7,0),yaw=68,e=4.1); m.alpha_composite(cn.sai()); salva(m,'small_fish_bevel')
    cn=Cena(43,27,21,16,S=3,yaw=45,pitch=32,esc=.78); tartaruga(cn,yaw=-90+12,pos=(0,0,0),nada=8); salva(cn.sai(),'purtle')
# ---- animacoes ----
def loja():
    # sob a arvore e na agua
    for nome,n in(('tree',18),('water',8)):
        o=px(ORI+f'marketplace_error_graphic_anim_{nome}.png'); fo=Image.new('RGBA',o.size)
        for q in range(n):
            t=q/n*2*np.pi; cn=Cena(194,80,97,62 if nome=='tree' else 60,S=2,yaw=0,pitch=8,esc=1)
            if nome=='tree':
                for i in range(8):
                    for z in(0,1): cn.cubo((-64+16*i,-16,-16*z-0),'grama')
                cn.cubo((24,0,-12),'grama')
                tr=tex('block/oak_log')
                cn.caixa((-52,0,-12),(-40,34,0),dict(frente=np.tile(tr,(2,1,1))[:34,:12],dir=np.tile(tr,(2,1,1))[:34,:12]))
                fo_=tint(tex('block/oak_leaves'),GF); b=fo_.copy(); v=b[...,3]<128; b[v]=[*(GF*.42),255]
                for lo,hi in(((-66,28,-22),(-26,44,10)),((-60,44,-16),(-32,56,4))):
                    w,h=int(hi[0]-lo[0]),int(hi[1]-lo[1]); k=np.tile(b,(3,3,1)); cn.caixa(lo,hi,dict(frente=k[:h,:w],topo=k[:32,:w],dir=k[:h,:32]))
                vira=0 if q<n*.6 else 1
                lhama(cn,pos=(-4,0,2),yaw=-62,e=.92,cab=4*np.sin(t*2)); vendedor(cn,pos=(32,16,-4),yaw=-22 if not vira else 22,e=.95,cab=10*np.sin(t))
                k=cn.sai()
            else:
                b=1.2*np.sin(t); lhama(cn,pos=(-22,-2+b,2),yaw=-62,e=.92,passo=18*np.sin(t)); vendedor(cn,pos=(20,3-b,0),yaw=-18,e=.95,passo=14*np.sin(t)); k=cn.sai()
                ag=np.zeros((80,194,4)); y0=32; tw=tex('block/water_still')
                k_=np.tile(np.roll(tw,0,1),(4,13,1))[:80-y0,:194]; cor=np.array([54,104,176.]); g=np.linspace(1.12,.72,80-y0)[:,None,None]
                ag[y0:,:,:3]=k_[...,:3]/185*cor*g; ag[y0:,:,3]=255; ag[y0,:,:3]=(150,196,232)
                base=im(ag); al=np.asarray(k).astype(float).copy(); al[y0+1:,:,3]*=.55
                kp=T16('block/kelp'); kt=T16('block/kelp_plant')
                def alga(x,h):
                    for j in range(h): l=kt if j<h-1 else kp; l=l.copy(); z=np.asarray(l).astype(float).copy(); z[...,3]*=.6; base.alpha_composite(im(z),(x+int(round(np.sin(t+j))),80-16*(j+1)+4))
                alga(4,2);alga(148,2);alga(168,3)
                for x,y,s,c in((30,52,1,0),(152,44,-1,1),(60,66,1,1),(118,62,-1,0)):
                    f=T16('item/'+('tropical_fish','cod')[c]); f=f if s<0 else f.transpose(0); z=np.asarray(f).astype(float).copy(); z[...,3]*=.75; f=im(z).resize((12,12),0); base.alpha_composite(f,(int(x+3*np.sin(t+x)*s),y-4))
                f=base; f.alpha_composite(im(al)); k=f
            fo.paste(k,(q*194,0))
        salva(fo,f'marketplace_error_graphic_anim_{nome}')
def martelo():
    fo=Image.new('RGBA',(980,109)); ir=tint(tex('block/iron_block'),(176,180,186)); lo_=tex('block/oak_log')
    for q in range(7):
        cn=Cena(140,109,70,54,S=2,esc=1.1)
        for x in range(3):
            for z in range(3):
                for y,b in enumerate(('stone','dirt','grama')):
                    if x==0 or z==2 or y==2: cn.cubo((16*x-24,16*y-40,16*z-24),b)
        ang=(68,20,4,0,3,22,50)[q]; M=Ry(0)@Rz(-ang); piv=np.array([24,9.5,0.])
        cn.caixa((-26,-1.8,-1.8),(6,1.8,1.8),dict(topo=lo_[:3,:],dir=lo_[:3,:3],frente=lo_[:3,:],esq=lo_[:3,:3],base=lo_[:3,:],tras=lo_[:3]),M,piv)
        cn.caixa((-34,-9,-5.5),(-22,9,5.5),dict(topo=ir[:11,:12],dir=ir[:14,:9],frente=ir[:14,:9],esq=ir[:14,:9],base=ir[:11,:12],tras=ir[:14,:9]),M,piv)
        i=cn.sai()
        if 2<=q<=5:
            r=(q-1)*4+4; d=ImageDraw.Draw(i)
            for k in range(9):
                a=np.pi+k*np.pi/8; x,y=58+r*1.5*np.cos(a),36+r*np.sin(a)
                c=[(255,236,150),(246,190,70),(243,238,228)][k%3]; s=1 if q<4 else 0; d.rectangle((x,y,x+s,y+s),fill=(*c,255))
        fo.paste(i,(q*140,0))
    salva(fo,'hammersmashedits')
def ferramentas():
    o=np.asarray(px(ORI+'mine_chop_dig_animation.png')).astype(float).copy(); n=91; ouro=rampa_de('block/oak_planks',4); fe=rampa_de('block/iron_block',4)
    out=np.zeros_like(o)
    for q in range(n):
        f=o[:,q*10:q*10+10]; ys,xs=np.nonzero(f[...,3]>0)
        if not len(ys): continue
        y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
        for y,x in zip(ys,xs):
            u=(x-x0+1)/(x1-x0+1.);v=(y1-y+1)/(y1-y0+1.); cabo=(u+v)<1.12 and abs(u-v)<.45
            l=f[y,x,:3].mean()/255; c=(np.array([176,122,82.]) if l>.55 else np.array([122,80,54.])) if cabo else np.array([240,240,238.])*(.62+.38*l)
            out[y,q*10+x]=[*c,f[y,x,3]]
    salva(im(out),'mine_chop_dig_animation')
def faixa():
    for n,hov in(('default',0),('hover',1)):
        o=np.asarray(px(ORI+f'csb_animated_banner_{n}.png')).astype(float); H,W=o.shape[:2]
        Q=30; h=H//Q; rng=np.random.default_rng(4); gr=np.repeat(rng.standard_normal((1,W)),h,0)*.05+rng.standard_normal((h,W))*.02
        t=np.linspace(0,1,h)[:,None]; g=np.clip((t-(.15 if hov else .45))/(1-(.15 if hov else .45)),0,1)**1.6
        base=np.array([46,31,27.])*(1-g[...,None])+np.array([176,112,44.])*g[...,None]; base=base*(1+gr[...,None])
        E_=[(rng.integers(8,W-8),rng.integers(0,Q),rng.integers(0,2)) for _ in range(26)]
        out=np.zeros((H,W,4)); out[...,3]=255
        for q in range(Q):
            f=base.copy()
            for x,f0,g_ in E_:
                k=(q-f0)%Q
                if k<14:
                    y=int(h-3-k*1.9); b=np.sin((k+1)/15*np.pi)
                    for dx,dy,p in((0,0,1),(1,0,.6),(-1,0,.6),(0,1,.6),(0,-1,.6),(2,0,.25),(-2,0,.25),(0,2,.25),(0,-2,.25)):
                        if 0<=y+dy<h and (g_ or p>.3): f[y+dy,x+dx]=f[y+dy,x+dx]*(1-p*b)+np.array([255,226,140.])*p*b
            bo=(243,232,210) if hov else (112,74,54)
            f[0]=f[-1]=bo; f[:,0]=f[:,-1]=bo
            out[q*h:q*h+h,:,:3]=f
        salva(im(out),f'csb_animated_banner_{n}')
def desejos():
    o=Image.new('RGBA',(582,120)); co=px(UI+'icon_minecoin_9x9.png'); he=px(UI+'heart.png'); sh=px(UI+'share_microsoft.png'); cu=px(UI+'cursor.png'); fu=px(R+'bedrock/pacote/textures/ui/sunset_keyart.png')
    tb=np.tile(tex('block/dark_oak_planks'),(8,13,1))[:96,:161]
    for q in range(3):
        a=tb.copy(); a[...,:3]=a[...,:3]*.35+np.array([58,42,37])*.65; a[...,3]=255; i=im(a); d=ImageDraw.Draw(i)
        d.rectangle((0,0,160,8),fill=(204,171,145,255)); d.line((0,8,160,8),fill=(130,88,66,255))
        i.paste(fu.resize((44,28),Image.BOX).convert('RGBA'),(3,13)); d.rectangle((2,12,47,41),outline=(150,112,90,255))
        L=(176,146,126,255); B=(122,94,82,255)
        d.rectangle((50,13,88,20),fill=L);d.rectangle((50,25,73,28),fill=B);d.rectangle((50,32,73,35),fill=B);d.line((92,12,92,61),fill=(98,72,60,255))
        d.rectangle((96,13,153,27),fill=(204,171,145,255));d.line((96,27,153,27),fill=(130,88,66,255)); i.alpha_composite(co,(120,15)); d.rectangle((96,31,153,34),fill=B);d.rectangle((96,38,153,41),fill=B)
        d.rectangle((157,13,158,40),fill=(243,238,228,255))
        for x,s in((95,0),(114,q==1)):
            d.rectangle((x,45,x+16,61),fill=(150,180,70,255) if s else (204,171,145,255),outline=(243,238,228,255) if s else (130,88,66,255))
        i.alpha_composite(sh,(96,46)); h=he
        if q==0: z=np.asarray(he).astype(float).copy(); z[...,:3]=(74,52,46); h=im(z)
        b=h.getbbox(); h=h.crop(b); i.alpha_composite(h,(114+(17-h.width)//2,45+(17-h.height)//2))
        d.line((3,66,153,66),fill=(98,72,60,255)); d.rectangle((3,71,153,92),outline=(204,171,145,255)); d.rectangle((8,76,148,79),fill=B);d.rectangle((8,84,148,87),fill=B)
        o.paste(i,(q*194+15,10)); cb=cu.getbbox(); c=cu.crop(cb); c=c if c.width<14 else c.resize((c.width//2,c.height//2),0); o.alpha_composite(c,(q*194+15+124,10+56))
    salva(o,'Wishlist_PDP_UI')
# ---- cenas grandes ----
def andaime(cn,p,num=None,alfa=1):
    to,la=tex('block/scaffolding_top'),tex('block/scaffolding_side'); p=np.array(p,float)
    cn.caixa((0,14,0),(16,16,16),dict(topo=to,dir=la[:2],frente=la[:2],esq=la[:2],tras=la[:2],base=to),None,p)
    for x in(0,14):
        for z in(0,14): k=la[2:,:2]; cn.caixa((x,0,z),(x+2,14,z+2),dict(dir=k,frente=k,esq=k,tras=k),None,p)
    if num:
        g={1:'010 110 010 010 111',2:'110 001 010 100 111',3:'110 001 010 001 110',4:'101 101 111 001 001',5:'111 100 110 001 110',6:'011 100 110 101 010',7:'111 001 010 010 010'}[num].split()
        a=np.zeros((14,16,4))
        for y,l in enumerate(g):
            for x,v in enumerate(l):
                if v=='1': a[2+y*2:4+y*2,5+x*2:7+x*2]=CREME
        s=np.zeros_like(a); s[1:,1:]=a[:-1,:-1]; s[...,:3]=(48,54,20); m=a[...,3]>0; s[m]=a[m]
        cn.quad(p+[0,14,16.05],(16,0,0),(0,-14,0),s,luz=1)
def andaimes():
    cn=Cena(250,250,60,140,S=2,esc=1.05)
    # chao em L, com agua ao lado
    for x in range(-1,8):
        for z in range(-1,2):
            if z==-1 and x>3: continue
            if x in(2,3) and z==-1: 
                w=np.concatenate([tex('block/water_still')[...,:3]/185*np.array([54,104,176.]),np.full((16,16,1),255.)],-1); cn.caixa((0,0,0),(16,15,16),dict(topo=w,dir=w,frente=w,esq=w),None,(16*x,-16,16*z)); continue
            cn.cubo((16*x,-16,16*z),'grama')
            if z==1 or x==7 or x==-1:
                cn.cubo((16*x,-32,16*z),'dirt')
                if x in(1,2,4,5): cn.cubo((16*x,-48,16*z),'stone')
    for y in range(4): andaime(cn,(0,16*y,0))
    for k in range(1,7): andaime(cn,(16*k,48,0),k)
    andaime(cn,(112,28,0),7); andaime(cn,(112,0,0))
    boneco(cn,SK,pos=(8,64,8),e=.95,yaw=-5,head=(6,-15),ra=(28,0),la=(-20,0)); boneco(cn,ST,pos=(100,64,8),e=.95,yaw=-10,slim=False,ra=(50,0),la=(50,0),head=(12,0),segura=None)
    i=cn.sai(); b=i.getbbox(); print('andaime',b); o=Image.new('RGBA',(250,250)); c=i.crop(b); o.paste(c,((250-c.width)//2,(250-c.height)//2)); salva(esc(o,4),'Scaffolding')
def tnt():
    fo=Image.new('RGBA',(427*2,320)); t,l,r=bloco('tnt')
    for q in(0,1):
        cn=Cena(427,320,213,232,S=1,esc=10.4,pitch=30); tt=[x.copy() for x in(t,l,l)]
        if q:
            for x in tt: x[...,:3]=x[...,:3]*.5+np.array([255,244,226])*.5
        cn.caixa((-8,0,-8),(8,16,8),dict(topo=tt[0],dir=tt[1],frente=tt[2]))
        i=cn.sai(); yy,xx=np.mgrid[:320,:427]; r=np.hypot((xx-213)/260,(yy-165)/200)[...,None]; b=np.clip(1-r,0,1)
        a=np.zeros((320,427,4)); a[...,3]=255; a[...,:3]=np.array([44,26,24])+b*np.array([60,22,16])*(1.7 if q else 1); a=np.repeat(np.repeat(a[::8,::8],8,0),8,1)[:320,:427]
        g=im(a); g.alpha_composite(i); fo.paste(g,(427*q,0))
    salva(fo,'tnt_animated')
def tile(cv,n,x,y,k=1.,c=None,t=16): 
    i=T16('block/'+n,c) if isinstance(n,str) else n
    if t!=16: i=i.resize((t,t),Image.BOX)
    if k!=1: i=luz(i,k)
    cv.alpha_composite(i,(x,y)) if 0<=x<cv.width and 0<=y<cv.height else None
def ceu(w,h,c1,c2,seed=0):
    t=np.linspace(0,1,h)[:,None,None]; a=np.zeros((h,w,4)); a[...,:3]=np.array(c1)*(1-t)+np.array(c2)*t; a[...,3]=255; a[...,:3]=np.round(a[...,:3]/3)*3
    nv=np.tile(ab(T+'environment/clouds.png'),(2,2,1)); k=nv[40+seed:40+seed+h,20:20+w]; al=k[...,3:]/255*np.clip(1.1-t*1.6,0,1)*.75; a[...,:3]=a[...,:3]*(1-al)+k[...,:3]*al
    return im(a)
def monte(cv,base,amp,cor,f,fase):
    a=np.asarray(cv).copy(); h=np.round(amp*(.5+.3*np.sin(np.arange(cv.width)/f+fase)+.2*np.sin(np.arange(cv.width)/f*2.7+fase*2))).astype(int)
    for x in range(cv.width): a[max(0,base-h[x]):base,x,:3]=cor
    return Image.fromarray(a)
def brilho(cv,x,y,r,f=.55):
    a=np.asarray(cv).astype(float).copy(); yy,xx=np.mgrid[:cv.height,:cv.width]; d=np.clip(1-np.hypot(xx-x,yy-y)/r,0,1); d=np.floor(d*6)/6; a[...,:3]=np.clip(a[...,:3]*(1+f*d[...,None]*np.array([1.5,1.1,.6]))+d[...,None]*np.array([34,20,6]),0,255); return im(a)
def corte():
    W=294; cv=ceu(W,W,(120,180,222),(206,228,232)); cv=monte(cv,132,46,(150,186,190),19,1.); cv=monte(cv,132,28,(128,160,124),13,3.2); N=19; g=8*16
    # castelo
    for r in range(3,8):
        for c in range(0,6):
            if r==3 and c%2: continue
            if r>=6 and c in(2,3): tile(cv,'stone_bricks',c*16,r*16,.32); continue
            tile(cv,'stone_bricks',c*16,r*16); (r*3+c)%7==0 and tile(cv,'mossy_stone_bricks',c*16,r*16)
    for c,r in((2,6),(3,6)): pass
    # casa
    for r in range(5,8):
        for c in range(11,17): tile(cv,'oak_planks' if c not in(11,16) else 'oak_log',c*16,r*16)
    for c in range(10,18): tile(cv,'spruce_planks',c*16,4*16+4)
    for c in range(11,17): tile(cv,'spruce_planks',c*16,3*16+4)
    for c in range(12,16): tile(cv,'spruce_planks',c*16,2*16+4)
    d=ImageDraw.Draw(cv); d.rectangle((13*16-7,6*16,14*16-8,8*16-1),fill=(52,36,30,255)); cv.alpha_composite(T16('block/oak_door_top'),(12*16+8,6*16)); cv.alpha_composite(T16('block/oak_door_bottom'),(12*16+8,7*16))
    d.rectangle((14*16+8,6*16+1,15*16+7,7*16),fill=(250,214,130,255)); cv.alpha_composite(T16('block/glass'),(14*16+8,6*16+1))
    for c in(17,18): cv.alpha_composite(T16('block/wheat_stage7'),(c*16-(0 if c==17 else 0),7*16)) if c*16+16<=W+16 else None
    cv.alpha_composite(T16('block/short_grass',G),(9*16+4,7*16)); cv.alpha_composite(T16('block/poppy'),(10*16-2,7*16))
    # gente e bicho
    cn=Cena(W,W,0,g,S=2,yaw=0,pitch=6,esc=1); boneco(cn,ST,pos=(132,0,0),e=.95,yaw=-25,slim=False,la=(150,10)); cv.alpha_composite(cn.sai())
    pl=tex('block/oak_planks')
    for c in range(1,6):
        for y,h in((5,3),(10,3)): cv.alpha_composite(im(pl[:h]),(c*16-8,7*16+y))
        cv.alpha_composite(im(pl[:14,:4]*np.array([.85,.85,.85,1])),(c*16-2,7*16+2))
    cn=Cena(W,W,0,g,S=2,yaw=0,pitch=6,esc=1); porco(cn,pos=(98,0,0),yaw=58); cv.alpha_composite(cn.sai())
    # subsolo
    cav={(12,c) for c in range(9,15)}|{(13,c) for c in range(8,16)}|{(14,c) for c in range(1,17)}|{(15,c) for c in range(1,18)}|{(16,c) for c in range(3,18)}|{(11,c) for c in(11,12,13)}|{(17,11)}|{(r,11) for r in range(9,19)}
    mi={(10,3):'coal_ore',(10,4):'coal_ore',(11,6):'iron_ore',(12,5):'iron_ore',(17,15):'diamond_ore',(17,16):'diamond_ore',(17,2):'redstone_ore',(12,16):'gold_ore',(10,15):'copper_ore',(11,16):'copper_ore',(17,8):'lapis_ore'}
    for r in range(8,N):
        for c in range(N):
            x,y=c*16,r*16
            if r==8: n=grama()
            elif r==9 or(r==10 and c%5 in(0,1,3)): n='dirt'
            else: n=mi.get((r,c),'stone' if (r+c*3)%11 else 'andesite')
            if (r,c) in cav and r>9: tile(cv,'stone',x,y,.27)
            else: tile(cv,n,x,y)
    for r in range(8,18): cv.alpha_composite(T16('block/ladder'),(11*16,r*16)) if r>=9 else None
    piso=17*16
    cv.alpha_composite(T16('block/torch'),(9*16,piso-16)); cv.alpha_composite(T16('block/torch'),(4*16,piso-16)); cv.alpha_composite(T16('block/crafting_table_front'),(13*16,piso-16))
    ch=ab(E+'chest/normal.png'); b=np.zeros((14,14,4)); b[0:5]=ch[14:19,42:56][::-1]; b[4:14]=ch[33:43,42:56][::-1]; cv.alpha_composite(im(b),(14*16+4,piso-14)); cv.alpha_composite(T16('item/iron_pickaxe'),(6*16,piso-15)); cv.alpha_composite(T16('block/furnace_front_on') ,(12*16,piso-16))
    for x,y in((9*16+8,piso-11),(4*16+8,piso-11),(12*16+8,piso-6)): cv=brilho(cv,x,y,46,.3)
    o=esc(cv,4).crop((0,0,1173,1172)); salva(o,'update_world_chunks')
def plano():
    W,H=221,120; hz=96; t=np.linspace(0,1,hz)[:,None,None]; a=np.zeros((H,W,4)); a[...,3]=255
    P=np.array([[92,74,150],[150,88,150],[222,120,120],[246,176,100],[252,214,140]],float); k=t[:,0,0]*4; i=np.minimum(k.astype(int),3); a[:hz,:,:3]=(P[i]*(1-(k-i))[:,None]+P[i+1]*(k-i)[:,None])[:,None]; a[:hz,:,:3]=np.round(a[:hz,:,:3]/6)*6
    nv=ab(T+'environment/clouds.png')
    for y in range(0,64):
        z=60/(70-y); 
        for x in range(W):
            u=int((x-W/2)*z*.9+128)%256; v=int(150*z)%256; n=nv[v,u]; al=n[3]/255*.65*(1-y/70)
            if n[3]>30: a[y,x,:3]=a[y,x,:3]*(1-al)+np.array([255,214,190])*al
    s=np.asarray(Image.fromarray(ab(T+'environment/sun.png').astype(np.uint8)).resize((64,64),0)).astype(float); y0=hz-44; q=s[...,:3]; h=44
    r=a[y0:y0+h,W//2-32:W//2+32,:3]; m=q[:h].max(-1,keepdims=True)/255; r[:]=np.minimum(r*(1-m*.95)+q[:h],255)
    gt=tint(tex('block/grass_block_top'),G)
    for y in range(hz,H):
        z=26/(y-hz+1.6); 
        for x in range(W):
            c=gt[int(z*30)%16,int((x-W/2)*z*.55+800)%16,:3]; f=.56+.2*(y-hz)/(H-hz); b=max(0,1-abs(x-W/2)/70)*max(0,1-(y-hz)/20)*.45; a[y,x,:3]=np.clip(c*f*(1-b)+np.array([250,190,90])*b,0,255)
    salva(esc(im(a),4),'world-preview-flat-fixed-pixels')
def mundo_cresce():
    t=8; W,H=130,127; C=17
    def mini(n,c=None): return (T16('block/'+n,c) if isinstance(n,str) else n).resize((t,t),Image.BOX)
    def base(ceu_=True):
        cv=ceu(W,H,(120,180,222),(196,222,230)); return cv
    cima=base(); cima=monte(cima,16,12,(150,186,190),9,1.); cima=monte(cima,16,7,(128,160,124),6,3.)
    def arv(x):
        cima.alpha_composite(mini('oak_log'),(x,8)); f=T16('block/oak_leaves',GF).resize((12,8),0); b=Image.new('RGBA',(12,8),(96,100,34,255)); b.alpha_composite(f); cima.alpha_composite(b,(x-2,1))
    def bl(cv,n,c,y,k=1.):
        i=mini(n); i=luz(i,k) if k!=1 else i; z=Image.new('RGBA',cv.size); z.paste(i,(c*t,y)); cv.alpha_composite(z)
    cav={(3,c) for c in(3,4,5,6)}|{(4,c) for c in range(3,8)}|{(4,c) for c in(11,12,13)}|{(6,c) for c in range(4,13)}|{(7,c) for c in range(6,12)}|{(5,7)}
    mi={(3,10):'coal_ore',(3,11):'coal_ore',(5,2):'iron_ore',(5,14):'copper_ore',(6,14):'redstone_ore',(7,14):'redstone_ore',(6,1):'gold_ore'}
    for r in range(0,8):
        for c in range(C):
            y=15+r*t
            if y>=79: continue
            n=grama() if r==0 else 'dirt' if r==1 or(r==2 and c%4<2) else mi.get((r,c),'stone')
            if (r,c) in cav: bl(cima,'stone',c,y,.27)
            else: bl(cima,n,c,y)
    for c in(0,1,2): bl(cima,'lava_still',c,15+7*t)
    def desc(cv,n,x,y,tam=8):
        cv.alpha_composite(T16('block/'+n).resize((tam,tam),0),(x,y))
    for r in(1,2,3,4): bl(cima,'ladder',3,15+r*t)
    for r in(4,5,6): bl(cima,'ladder',7,15+r*t)
    arv(26);arv(98)
    cn=Cena(W,H,0,15,S=4,yaw=0,pitch=6,esc=.42); boneco(cn,ST,pos=(145,0,0),e=1,yaw=-25,slim=False); cima.alpha_composite(cn.sai())
    for x,y in((46,48),(80,72)): cima.alpha_composite(T16('block/torch').crop((6,4,10,16)).resize((3,6),0),(x,y))
    fundo=Image.new('RGBA',(W,H))
    cav2={(0,c) for c in range(3,9)}|{(1,c) for c in range(2,10)}|{(2,c) for c in range(2,12)}|{(3,c) for c in range(4,15)}|{(2,c) for c in(13,14)}|{(1,13),(1,14)}
    mus={(0,1),(0,2),(1,1),(2,1),(3,1),(3,2),(3,3),(4,3),(4,4),(4,5),(4,6),(4,7),(0,9)}
    for r in range(0,6):
        for c in range(C):
            y=79+r*t
            if (r,c) in cav2: bl(fundo,'deepslate',c,y,.42)
            elif (r,c) in mus: bl(fundo,'moss_block',c,y)
            elif r==4 and 8<=c<=13: bl(fundo,'deepslate',c,y,.5)
            elif r==5 and c%3==0: bl(fundo,'bedrock',c,y)
            else: bl(fundo,{(1,11):'deepslate_diamond_ore',(0,11):'amethyst_block',(0,12):'amethyst_block',(1,15):'deepslate_gold_ore',(3,15):'deepslate_redstone_ore'}.get((r,c),'deepslate'),c,y)
    a=np.asarray(fundo).astype(float).copy(); w=tex('block/water_still'); yy,xx=np.mgrid[111:119,64:112]; a[111:119,64:112,:3]=w[yy%16,xx%16,:3]/185*np.array([54,104,176.]); a[111,64:112,:3]=(150,196,232); a[79:111,108:112,:3]=np.array([92,148,212])*(1+.06*np.sin(np.arange(32))[:,None,None]); fundo=im(a)
    for x in(26,42,58): desc(fundo,'cave_vines_plant_lit',x,79)
    desc(fundo,'spore_blossom',34,78,8); desc(fundo,'amethyst_cluster',89,95,8); desc(fundo,'azalea_side',34,103,8)
    fundo=brilho(fundo,44,86,26,.4); cima=brilho(brilho(cima,47,50,20,.25),81,74,20,.25)
    f2=np.asarray(fundo).copy(); f2[:79]=0; fundo=Image.fromarray(f2)
    fo=Image.new('RGBA',(4160,127)); vz=ceu(W,H,(206,228,232),(150,200,226)).crop((0,79,W,H)); v=Image.new('RGBA',(W,H)); v.paste(vz,(0,79))
    for q in range(32):
        z=v.copy(); p=np.clip((q-8)/9,0,1); n=int(round(p*6)) # o fundo entra de cima para baixo, uma fileira por vez
        g=cima.copy(); z2=np.asarray(z).copy(); b=np.asarray(fundo); lim=79+n*8; z2[79:lim]=b[79:lim]
        o=np.asarray(g).copy(); o[79:]=z2[79:]
        if 0<n<6 or(n==6 and q<18): o[max(79,lim-1):lim+0,:,:3]=np.minimum(o[max(79,lim-1):lim+0,:,:3].astype(int)+70,255)
        fo.paste(Image.fromarray(o),(q*130,0))
    salva(fo,'world_upgrade')
def tesouro():
    W,H=160,172; yy,xx=np.mgrid[:H,:W]; r=np.hypot((xx-80)/95,(yy-120)/120)[...,None]; a=np.zeros((H,W,4)); a[...,3]=255; a[...,:3]=np.array([40,27,24])+np.floor(np.clip(1.15-r,0,1)*9)/9*np.array([122,74,30]); cv=im(a)
    ch=ab(E+'chest/normal.png'); w=tex('block/spruce_planks'); w=im(np.tile(w,(6,10,1))[:78,:112]); d=ImageDraw.Draw(cv)
    cv.paste(luz(w,.62),(24,66)); d.rectangle((24,66,135,143),outline=(104,70,48,255)); d.rectangle((25,67,134,142),outline=(74,48,36,255)); b=im(np.tile(tex('block/dark_oak_planks'),(5,7,1))[:62,:98]); cv.paste(luz(b,.5),(31,74)); cv=brilho(cv,80,132,64,1.1)
    mo=px(UI+'MCoin.png'); rng=np.random.default_rng(8)
    def moeda(x,y,k=1,l=1.):
        m=mo.resize((max(3,int(11*k)),11),0); cv.alpha_composite(luz(m,l),(int(x),int(y)))
    for n in range(230):
        x=rng.uniform(30,122); z=rng.uniform(0,1); topo=112+ (abs(x-76)/46)**2*14; y=topo+n/230*(150-topo); moeda(x,y,(.55,1,.8,1)[n%4],.72+.32*rng.random()*1+.1*(n/230))
    cn=Cena(W,H,0,0,S=3,esc=1.4)
    def solta(n,x,y,lado,M,**k):
        c=Cena(W,H,x,y,S=3,esc=1.4); 
        if n=='bolo':
            t=tex('block/cake_top');s=tex('block/cake_side');q=tex('block/cake_inner'); c.caixa((-7,-4,-7),(7,4,7),dict(topo=t[1:15,1:15],dir=q[8:,1:15],frente=s[8:,1:15],esq=s[8:,1:15],tras=s[8:,1:15],base=t[1:15,1:15]),M)
        elif n=='ab': t=tex('block/pumpkin_top');s=tex('block/pumpkin_side');f=tex('block/jack_o_lantern'); c.caixa((-8,-8,-8),(8,8,8),dict(topo=t,dir=f,frente=s,esq=s),M)
        cv.alpha_composite(c.sai())
    solta('ab',104,122,16,Ry(25)); solta('bolo',34,48,14,Rz(16)@Ry(10))
    g=px(OUT+'promo_gift_big.png'); 
    c=Cena(W,H,62,98,S=3,esc=1.35); M=Rz(-14)@Ry(8); t=tex('block/red_wool'); f=tex('block/lime_wool')
    c.caixa((-12,-9,-12),(12,9,12),dict(topo=np.tile(t,(2,2,1))[:24,:24],dir=np.tile(t,(2,2,1))[:18,:24],frente=np.tile(t,(2,2,1))[:18,:24]),M)
    for lo,hi in(((-2.5,-9.2,-12.6),(2.5,9.8,12.6)),((-12.6,-9.2,-2.5),(12.6,9.8,2.5))):
        l=(np.array(hi)-lo).astype(int); k=lambda u,v:np.tile(f,(2,2,1))[:v,:u]; c.caixa(lo,hi,dict(topo=k(l[0],l[2]),dir=k(l[2],l[1]),frente=k(l[0],l[1])),M)
    for s in(-1,1): c.caixa((0 if s>0 else -11,0,-2.5),(11 if s>0 else 0,6,2.5),dict(topo=f[:5,:11],dir=f[:6,:5],frente=f[:6,:11],esq=f[:6,:5]),M@Ry(45)@Rz(s*32),M@np.array([0,9.5,0.]))
    cv.alpha_composite(c.sai())
    for n,(x,y,k) in enumerate([(44,10,.7),(140,88,1),(88,66,.55),(110,60,1),(8,120,1),(142,122,.7),(18,136,.8),(72,30,1),(126,30,.55),(4,84,.7)]): moeda(x,y,k,1.02)
    for x,y,s in((108,52,4),(138,74,4),(126,94,3),(70,14,3),(20,96,3),(92,22,2)):
        for j in range(-s,s+1):
            c_=(255,246,206,255) if abs(j)<s-1 else (240,196,96,255)
            for X,Y in((x+j,y),(x,y+j)): cv.putpixel((X,Y),c_)
    fr=im(np.tile(tex('block/oak_planks'),(2,10,1))[:20,:W]); cv.paste(luz(fr,.72),(0,152)); d=ImageDraw.Draw(cv); d.rectangle((8,152,151,153),fill=(196,140,92,255)); fe=im(tint(tex('block/iron_block'),(150,152,158))); cv.paste(fe.crop((0,0,12,14)),(74,150))
    o=esc(cv,3).crop((1,1,479,515)); salva(o,'inventory_warning_xbox')
if __name__=='__main__':
    for f in([globals()[x] for x in sys.argv[1:]] or (presentes,icones,nado,loja,martelo,ferramentas,faixa,desejos,andaimes,tnt,corte,plano,mundo_cresce,tesouro)): f(); print(f.__name__)
