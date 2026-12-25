"""As pequenas, em pixel: miniaturas feitas com os pixels das skins e blocos da GM, no tamanho nativo."""
import sys
from gente import *
OUT=(0x2C,0x20,0x20,255)
rec=lambda t,x,y,w,h:tex(t)[y:y+h,x:x+w].astype(np.uint8).copy()
novo=lambda w,h:np.zeros((h,w,4),np.uint8)
def cola(d,s,x,y):
    h,w=s.shape[:2];x0,y0=max(x,0),max(y,0);x1,y1=min(x+w,d.shape[1]),min(y+h,d.shape[0])
    if x1<=x0 or y1<=y0:return d
    s=s[y0-y:y1-y,x0-x:x1-x].astype(float);v=d[y0:y1,x0:x1].astype(float);a=s[...,3:]/255;b=v[...,3:]/255;o=a+b*(1-a)
    d[y0:y1,x0:x1,:3]=np.rint((s[...,:3]*a+v[...,:3]*b*(1-a))/np.maximum(o,1e-6));d[y0:y1,x0:x1,3]=np.rint(o[...,0]*255);return d
def esc(s,f):s=s.copy();s[...,:3]=np.clip(s[...,:3]*f,0,255);return s
amp=lambda s,k:np.kron(s,np.ones((k,k,1),np.uint8))
def contorno(s,cor=OUT):
    h,w=s.shape[:2];o=novo(w+2,h+2);m=np.zeros((h+2,w+2),bool);a=s[...,3]>127
    for dx in(0,1,2):
        for dy in(0,1,2):m[dy:dy+h,dx:dx+w]|=a
    o[m]=cor;return cola(o,s,1,1)
def corta(s):
    y,x=np.where(s[...,3]>0);return s[y.min():y.max()+1,x.min():x.max()+1]
def duas(t,u,v,U,V,w,h):return cola(rec(t,u,v,w,h),rec(t,U,V,w,h),0,0)
def rosto(t,alt=8,costas=0):x=24 if costas else 8;return duas(t,x,8,32+x,8,8,alt)
def nariz(t):return rec(t,26,2,2,4)
def mini(t,lado=0,fino=0,costas=0,alt=8,aldeao=0,perna=3,b=(1,1)):
    """cabeca inteira, corpo resumido em 5 linhas e pernas em 3. lado=3: mostra a lateral da cabeca, mais escura"""
    s=novo(12+lado,alt+5+perna);X=lado
    if aldeao:c=duas(t,22,26,6,44,8,12)[[0,2,4,6,9]];br=[rec(t,48,26,4,8)[[0,2,4,6,7]]]*2;pr=rec(t,4,26,4,12);ps=[pr,pr[:,::-1]]
    else:
        bx=32 if costas else 20;c=duas(t,bx,20,bx,36,8,12)[[0,2,5,8,11]];w=3 if fino else 4;ox=12+(w-4 if 0 else 0)
        rb=duas(t,40+(4+w+4 if costas else 4),20,40+(4+w+4 if costas else 4),36,w,12);lb=duas(t,32+(4+w+4 if costas else 4),52,48+(4+w+4 if costas else 4),52,w,12);br=[rb[[0,3,6,9,11]][:,-2:],lb[[0,3,6,9,11]][:,:2]]
        px=12 if costas else 4;ps=[duas(t,px,20,px,36,4,12),duas(t,16+px,52,px,52,4,12)]
        if costas:br=br[::-1];ps=ps[::-1]
    li=[1,5,8,11][-perna:] if perna<4 else [1,5,8,11]
    cola(s,c,X+2,alt)
    if b[0]:cola(s,br[0][:,-2:],X,alt)
    if b[1]:cola(s,br[1][:,:2],X+10,alt)
    cola(s,ps[0][li],X+2,alt+5);cola(s,esc(ps[1][li],.93),X+6,alt+5)
    r=rosto(t,alt,costas)
    if lado:cola(s,esc(cola(rec(t,5,8,3,alt),rec(t,37,8,3,alt),0,0),.72),X-1,0)
    cola(s,r,X+2,0)
    if aldeao:cola(s,nariz(t),X+5,alt-3)
    return s
def chao(w,h=16,pont=10):
    g=tex('block/grass_block_side')[[3,6,8,9,10,11,12,13,14,15,13,14,12,15,13,14]][:h];s=np.tile(g,(1,w//16+1,1))[:,:w].copy()
    for x in range(w):
        m=min(x,w-1-x)
        if m<pont:
            for y in range(h):
                if (x+y)%2 or (m<pont//2 and (x//1+y*1)%4==0):s[y,x]=0
    return s
def capim(n=0):
    t=corta(tex('block/short_grass').copy());return t[::2,::2] if n else t
def grava(n,s):
    o=Image.open(ORI+n+'.png').size;assert (s.shape[1],s.shape[0])==o,(n,s.shape,o);p=SAI+n+'.png';os.makedirs(os.path.dirname(p),exist_ok=True);Image.fromarray(s,'RGBA').save(p)
def quadro(n,s,emb=0):
    w,h=Image.open(ORI+n+'.png').size;o=novo(w,h);cola(o,s,(w-s.shape[1])//2,h-s.shape[0] if emb else (h-s.shape[0])//2);grava(n,o)
def crop3d(F,cab,**k):
    a=np.array(render(F,caber=cab,ss=1,dist=400,**k));a[a[...,3]<128]=0;return corta(a)
def tinge(s,c):s=s.copy();s[...,:3]=s[...,:3]*np.array(c)/255.;return s
la=lambda c:tex(f'block/{c}_wool')[...,:3].reshape(-1,3).mean(0)
ST,AL=SK('steve'),SK('alex',1);TR='entity/wandering_trader';VI='entity/villager/villager'
def papag(c,g):return crop3d(montar(PAPAGAIO,[(f'entity/parrot/parrot_{c}',None)]),(17,22),yaw=g,pitch=0,amb=.92,dif=.1)
def lhama():
    t='entity/llama/white';s=novo(12,22);p=rec(t,33,33,4,14);cola(s,esc(p[:7],.85),0,15);cola(s,esc(p[:7],.85),8,15)
    cola(s,rec(t,6,20,8,16),2,3);cola(s,rec(t,19,2,3,3),2,0);cola(s,rec(t,19,2,3,3),7,0);cola(s,rec(t,9,9,4,4),4,5);return s
if __name__=='__main__':
    # cenas
    s=novo(260,128);G=108;ob=tex('block/obsidian')
    for y in range(5):
        for x in range(4):
            if x in(0,3) or y in(0,4):cola(s,ob,106+16*x,28+16*y)
        cola(s,esc(ob[:,:12],.55),170,28+16*y)
    pt=tex('block/nether_portal').copy();pt[...,3]=255
    for y in range(3):
        for x in range(2):cola(s,pt,122+16*x,44+16*y)
    cola(s,chao(192),36,G)
    for x,n in((50,0),(200,0)):cola(s,capim(),x,G-capim().shape[0]+1)
    st=mini(ST,3);cola(s,lhama(),138,92-22);cola(s,st,121,92-st.shape[0])
    al=mini(AL,3,1);cola(s,al,72,G-al.shape[0]);pa=papag('grey',-50);cola(s,pa,72+9-pa.shape[1]//2,G-al.shape[0]-pa.shape[0])
    for c,g,x in(('blue',50,112),('red_blue',50,126),('green',-50,152)):p=papag(c,g);cola(s,p,x,28-p.shape[0])
    rx=la('purple')
    for n,x,y in((1,98,60),(3,186,40),(2,190,76),(1,172,66),(4,94,84),(2,110,50)):cola(s,tinge(tex(f'particle/gm_portal_{n}'),np.minimum(rx*1.7,255)),x,y)
    grava('csb_purchase_warning',s)
    for n in('csb_purchase_amazondevicewarning','csb_purchase_error'):
        s=novo(80,80);cola(s,chao(78,16,9),1,64);t=mini(TR,3,alt=10,aldeao=1,perna=3)
        if n.endswith('ning'):
            cola(s,t,8,64-t.shape[0]);bs,bo=tex('block/barrel_side'),tex('block/barrel_top_open')
            cola(s,bs,42,48);cola(s,bo,46,32);cola(s,esc(bs[:,:4],.6),58,48);cola(s,esc(bs[:,:4],.6),62,32)
            I=['.###.','#...#','....#','..##.','..#..','.....','..#..']
            for j,l in enumerate(I):
                for i,c in enumerate(l):
                    if c=='#':s[36+j,14+i]=(0xF4,0xEF,0xE6,255)
        else:
            e=t.copy();v=e[...,:3].astype(float).mean(-1,keepdims=True);e[...,:3]=v*.30+e[...,:3]*.10
            f=rosto(TR,10);cola(s,e,6,64-t.shape[0]);y=64-t.shape[0]
            z=tex(TR)[8:18,8:16,:3].astype(int);s[y+6,6+5+1]=s[y+6,6+5+6]=(0xF4,0xEF,0xE6,255);s[y+6,6+5+2]=s[y+6,6+5+5]=(*la('lime').astype(int),255)
            for k,x,yy,f in((3,26,46,1),(2,38,44,.8),(4,44,30,.9),(1,34,36,.65),(5,30,18,.85),(6,46,14,.7),(3,48,46,.7),(0,28,34,.8)):cola(s,esc(tex(f'particle/gm_puf_{k}'),f),x,yy)
        grava(n,s)
    s=novo(80,80);g=tex('block/grass_block_side')
    for x in range(5):cola(s,g,16*x,64)
    cb=tex('block/command_block_front');cola(s,cb,6,48);cola(s,esc(cb[:,:4],.65),2,48);st=mini(ST,3);cola(s,st,3,48-st.shape[0]);pk=tex('item/iron_pickaxe');cola(s,corta(pk.copy()),14,33)
    I='entity/iron_golem/iron_golem';x,y=44,23
    for k in(0,11):cola(s,rec(I,66 if 1 else 0,27,4,30),x+(0 if k==0 else 22),y+8)
    cola(s,rec(I,42,5,6,16),x+7,y+25);cola(s,rec(I,65,5,6,16) if rec(I,65,5,6,16)[...,3].all() else rec(I,42,5,6,16)[:,::-1],x+13,y+25);cola(s,rec(I,11,51,18,12),x+4,y+8);cola(s,rec(I,6,76,9,5),x+8,y+20)
    PG='entity/pig/pig';h=rec(PG,8,8,8,8);cola(h,rec(PG,17,17,4,3),2,4);cola(s,h,x+9,y);cola(s,esc(rec(PG,16,8,3,8),.8),x+17,y)
    grava('enable_editor',s)
    s=novo(110,55);cola(s,chao(110,13,10)[:13],0,42);st=mini(ST,3);st=st[:14];ag=(*np.minimum(la('light_blue')*1.15,255).astype(int),255);cola(s,st,28,42-14)
    # chorando: olhos fechados e lagrimas
    f=rosto(ST);y0=42-14;ol=f[5,3];
    for i in range(8):
        if f[5,i,:3].sum()<200 or f[4,i,:3].sum()<150:
            pass
    for a,b in((33,34),(31,38),(41,34),(43,38),(30,42-3),(44,33)):s[b,a]=ag;s[b+1,a]=ag
    pl=corta(tex('item/oak_sign').copy());q=tex('block/oak_planks');pl[1:8,1:11]=pl[0:1,1:11]
    vm=(*la('red').astype(int),255)
    for i,l in enumerate(['..###..','.#...#.','#.#...#','#..#..#','#...#.#','.#...#.','..###..']):
        for j,c in enumerate(l):
            if c=='#':pl[i+1,j+2]=vm
    cola(s,pl,60,42-pl.shape[0]);c=capim();cola(s,c,14,43-c.shape[0]);cola(s,c,82,43-c.shape[0]);grava('warning_sad_steve',s)
    # rostos e provador
    def meio():
        a,b=rosto(ST),rosto(AL);r=a.copy();r[:,4:]=b[:,4:];return r
    lado=lambda t:esc(cola(rec(t,5,8,3,8),rec(t,37,8,3,8),0,0),.72)
    quadro('dressing_room_customization',contorno(amp(meio(),2)))
    m=novo(11,8);cola(m,lado(ST),0,0);cola(m,meio(),3,0);quadro('sidebar_icons/dressing_room_customization',contorno(m))
    a,b,c=mini(AL,0,1),mini(SK('ari')),mini(SK('efe'));t=novo(18,16);cola(t,esc(c,.85),6,0);cola(t,esc(b,.95),3,0);cola(t,a,0,0)
    for n in('dressing_room_skins','sidebar_icons/dressing_room_skins'):
        z=novo(18,16);cola(z,contorno(c)[1:-1,1:-1],6,0);z=novo(20,18);cola(z,contorno(c),6,0);cola(z,contorno(b),3,0);cola(z,contorno(a),0,0);quadro(n,z)
    # aceno: um braco para cima e outro para o lado
    z=novo(12,19);k=mini(AL,0,1,b=(0,0))[:,2:10];mao=rec(AL,44,20,3,12);cola(z,mao[[0,4,8,9,10,11]][::-1],0,0);cola(z,k,0,3);bh=np.rot90(rec(AL,36,52,3,12)[[1,5,10,11]]);cola(z,bh,8,11)
    for n in('dressing_room_animation','sidebar_icons/dressing_room_animation'):quadro(n,contorno(z))
    k=mini(ST,0,costas=1)[:,1:11];w=tex('block/red_wool')[:7,:6].copy();k[8:15,2:8]=w
    ou=(*la('yellow').astype(int),255)
    for y,x in((10,4),(10,5),(11,3),(11,4),(11,5),(11,6),(12,4),(12,5)):k[y,x]=ou
    for n in('dressing_room_capes','sidebar_icons/dressing_room_capes'):quadro(n,contorno(k))
    s=novo(29,10);cola(s,contorno(rosto(SK('kai'))),0,0);cola(s,contorno(rosto(SK('zuri'))),19,0)
    for y,l in((0,['..#..','...#.','#####','...#.','..#..']),(5,['..#..','.#...','#####','.#...','..#..'])):
        for j,r in enumerate(l):
            for i,c in enumerate(r):
                if c=='#':s[y+j,(13 if y==0 else 11)+i]=(0x79,0x55,0x3E,255)
    grava('switch_accounts',s)
    b=novo(12,11);cola(b,mini(ST,0)[8:11],0,8);cola(b,rosto(ST),2,0);quadro('sidebar_icons/profile_screen_icon',contorno(b))
    # criadores: tres rostos atras da estrela
    s=novo(18,15)
    for t,x,y in((SK('kai'),0,2),(SK('zuri'),10,2),(AL,5,0)):cola(s,rosto(t),x,y)
    E_=['.....##.....','.....##.....','....####....','############','.##########.','..########..','..########..','.####..####.','.##......##.'];go=tex('block/gold_block')[...,:3].reshape(-1,3);go=go[go.sum(1).argsort()];st=novo(12,9)
    for j,l in enumerate(E_):
        for i,c in enumerate(l):
            if c=='#':st[j,i]=(*go[int(len(go)*(.95 if i<6 and j<5 else .7 if j<5 else .35))],255)
    s2=novo(20,17);cola(s2,contorno(s[:10]),0,0);cola(s2,contorno(st),3,17-11);grava('creator_icon',s2)
    # bichos e aldeoes de frente
    A=lhama();t='entity/llama/creamy';z=novo(8,11);cola(z,rec(t,6,20,8,8),0,3);cola(z,rec(t,19,2,3,3),0,0);cola(z,rec(t,19,2,3,3),5,0);cola(z,rec(t,9,9,4,4),2,4);quadro('icon_llama',amp(z,3))
    t='entity/panda/panda';z=novo(16,13);cola(z,rec(t,53,26,5,4),0,0);cola(z,rec(t,53,26,5,4)[:,::-1],11,0);cola(z,rec(t,9,15,13,10),2,3)
    fc=rec(t,47,18,7,5);cola(z,fc,5,8);quadro('icon_panda',amp(z,2))
    ag_=np.array(Image.open(REPO+'bedrock/pacote/textures/entity/agent.png').convert('RGBA'))
    quadro('icon_agent',amp(ag_[5:12,5:11],3))
    def bust(t=VI):
        z=novo(16,17);cola(z,rec(t,22,26,8,7),4,10);cola(z,rec(t,48,26,4,7),0,10);cola(z,esc(rec(t,48,26,4,7),.92),12,10);cola(z,rosto(t,10),4,0);cola(z,nariz(t),7,7);return z
    quadro('icon_deals',contorno(bust()),1)
    h=novo(8,11);cola(h,rosto(VI,10),0,0);cola(h,nariz(VI),3,7);z=novo(24,24);cola(z,contorno(h),7,11);co=tex('gui/sprites/hud/heart/full');cc=corta(co.copy())
    cola(z,cc,0,3);cola(z,cc,14,0);cola(z,np.where(np.array([[c=='#' for c in l] for l in('##.##','#####','.###.','..#..')])[...,None],cc[2,3],0).astype(np.uint8),18,12);grava('icon_staffpicks',z)
    def moldura(cor):
        z=novo(12,12);z[:]=OUT;z[1:-1,1:-1]=(*[int(v) for v in cor],255);return z
    vh=la('red')*.55;z=moldura(vh);cola(z,rosto(VI,9)[:9],1,2);cola(z,nariz(VI)[:3],4,8);em=corta(tex('item/emerald').copy());em=em[1::2,1::2];z=z[:12];cola(z,contorno(em)[:, :],11-em.shape[1]-1,11-em.shape[0]-1);z[[0,-1]]=OUT;z[:,[0,-1]]=OUT;grava('icons/icon_deals',amp(z,2))
    z=moldura(vh);cola(z,rosto(VI,9)[:,:8],1,2);cola(z,nariz(VI)[:3],4,8);cola(z,contorno(cc[:6]*1) if 0 else cc,5,1);z[[0,-1]]=OUT;z[:,[0,-1]]=OUT;grava('icons/icon_staffpicks',amp(z,2))
    # barra lateral 12x12
    z=moldura(la('light_blue')*.45);m=mini(ST,0);m=np.concatenate([m[:8],m[[8,12]]]);cola(z,m[:,1:11],1,1);grava('sidebar_icons/character_creator',z)
    z=moldura(la('green')*.7);p=np.array(tex('block/stripped_oak_log')[:8,:8]);cola(z,p,3,1)
    for y,x in((2,6),(2,7),(3,8),(4,7),(5,6),(5,7),(6,5),(6,8),(7,4),(7,5),(7,6),(7,7),(7,8),(7,9)):z[y,x]=OUT
    grava('sidebar_icons/classic_skins',z)
    z=moldura(la('orange')*.42);cola(z,mini(AL,0,1,b=(0,0))[[0,1,2,3,4,5,6,7,9,11]][:,2:10],2,1);cola(z,mao[[8,9]][:,:2],9,2);cola(z,mao[[2,4]][:,:1],10,4);z[:,[0,-1]]=OUT;grava('sidebar_icons/emotes',z)
    z=moldura((0,0,0));CR='entity/creeper/creeper';cola(z,rosto(AL)[:,:5],1,1);cola(z,rec(AL,20,20,5,2),1,9);cola(z,rec(CR,11,8,5,8),6,1);cola(z,rec(CR,23,20,5,2),6,9);grava('sidebar_icons/my_characters',z)
    # manequim com [+]
    M=boneco_madeira();cr=(0xF4,0xEF,0xE6,255)
    for n,sz in(('profile_new_look',(50,120)),('profile_new_look_small',(37,90))):
        i=np.array(render(gente(M,{}),yaw=0,pitch=0,dist=400,caber=(sz[0],sz[1]-2)));z=novo(*sz);X=(sz[0]-i.shape[1])//2;Y=sz[1]-i.shape[0];cola(z,i,X,Y);u=i.shape[1]/16;cx,cy=sz[0]//2,int(Y+13.5*u)
        r=3;z[cy,cx-r+1:cx+r]=cr;z[cy-r+1:cy+r,cx]=cr
        for sx in(-1,1):z[cy-4:cy+5,cx+sx*6]=cr;z[cy-4,cx+sx*5]=cr;z[cy+4,cx+sx*5]=cr
        grava(n,z)
