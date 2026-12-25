"""Alex, Steve e a turma posando: as imagens grandes."""
import sys,os
from bichos import *
from PIL import ImageDraw,ImageFilter,ImageChops
sys.path.insert(0,REPO+'tools')
from gm_tools import colormap
VERDE=colormap('grass','planicie')
P='entity/player/';SK=lambda n,f=0:P+('slim/' if f else 'wide/')+n
def osso(modelo,n,pose,pos=(0,0,0),giro=(0,0,0),k=1):
    ch=[]
    while n:ch.append(n);n=modelo[n][0]
    A,a=R(*giro)*k,np.array(pos,float)
    for m in ch[::-1]:
        p=pose.get(m,{});a=A@(np.array(p.get('o',modelo[m][1]),float)+np.array(p.get('d',(0,0,0))))+a;A=A@R(*(np.array(p.get('r',modelo[m][2]),float)))
    return A,a
def item(n,A,a,punho,mira=(0,-.35,-1),k=.95,lado=(1,0,0)):
    "item com espessura preso na mao; punho = pixel (x,y) que a mao segura"
    t=tex(n);d=np.array(mira,float);d/=np.linalg.norm(d);x=np.array(lado,float);x-=d*(x@d);x/=np.linalg.norm(x);p=np.cross(x,d);u=(d+p)/2**.5*k;v=(d-p)/2**.5*k;x=x*k;o=[]
    al=t[...,3]>127;H,W=al.shape;cor=lambda j,i:t[j:j+1,i:i+1]
    q=lambda i,j,z:A@(u*(i-punho[0])-v*(j-punho[1])+x*z)+a
    for j,i in zip(*np.where(al)):
        U,V,X=A@u,-(A@v),A@x;c=cor(j,i)
        o+=[(q(i,j,-.5),U,V,c,0,0,1,1,False,0),(q(i,j,.5),U,V,c,0,0,1,1,False,0)]
        for dj,di,b,s in((-1,0,(i,j),U),(1,0,(i,j+1),U),(0,-1,(i,j),V),(0,1,(i+1,j),V)):
            if not(0<=j+dj<H and 0<=i+di<W and al[j+dj,i+di]):o.append((q(*b,-.5),s,X,c,0,0,1,1,False,0))
    return o
def gente(sk,pose,fino=0,**k):return montar(jogador(fino),[(sk if not isinstance(sk,str) else SK(sk,fino),None)],pose,**k)
def boneco_madeira():
    "manequim de desenho: tabua de carvalho, com as juntas escuras"
    t=np.tile(tex('block/stripped_oak_log')[:16,:16],(4,4,1)).copy();e=tex('block/oak_planks')[...,:3].reshape(-1,3);e=e[e.sum(1).argsort()][:12].mean(0)*.8
    t[32:48]=0;t[0:16,32:]=0;t[48:,:16]=0;t[48:,48:]=0
    for x0,y0,ys in((40,16,(9,10)),(32,48,(9,10)),(0,16,(9,10)),(16,48,(9,10))):
        for y in ys[:1]:t[y0+y:y0+y+1,x0:x0+16,:3]=e
        t[y0+4,x0:x0+16,:3]=e
    t[29,16:40,:3]=e;t[15,0:32,:3]=e
    return t
if __name__=='__main__':
    q=sys.argv[1:];quer=lambda n:not q or n in q
    # emotes
    M=boneco_madeira();PT=SAI+'../persona_thumbnails/';os.makedirs(PT,exist_ok=True)
    E=dict(basic_clap=(dict(bd=dict(r=(-82,-38,0)),be=dict(r=(-82,38,0)),cabeca=dict(r=(4,0,0))),14),
     communication_follow_me=(dict(corpo=dict(r=(0,0,-7)),cabeca=dict(r=(0,0,-6)),bd=dict(r=(8,0,8)),be=dict(r=(-95,58,0)),pd=dict(r=(24,0,6)),pe=dict(r=(-6,0,0))),16),
     communication_point=(dict(bd=dict(r=(-84,14,0)),be=dict(r=(6,0,-6)),cabeca=dict(r=(4,8,0)),pd=dict(r=(-6,0,2)),pe=dict(r=(8,0,-2))),32),
     overhead_wave=(dict(corpo=dict(r=(0,0,5)),cabeca=dict(r=(0,0,14)),bd=dict(r=(0,0,152)),be=dict(r=(0,0,-8)),pd=dict(r=(0,0,3)),pe=dict(r=(0,0,-3))),14))
    if quer('emotes'):
        for n,(p,y) in E.items():
            i=render(gente(M,p),yaw=y,pitch=8,dist=90,caber=(150,202));s=Image.new('RGBA',(256,256));s.alpha_composite(i,((256-i.width)//2,238-i.height));s.save(PT+n+'_thumbnail_0.png')
    if quer('warning_alex'):
        p=dict(bd=dict(r=(-163,0,13),d=(-1.2,-1,0)),be=dict(r=(-163,0,-13),d=(1.2,-1,0)),cabeca=dict(r=(8,6,5)))
        i=render(gente('alex',p,1,fora=('pd','pe')),yaw=14,pitch=4,dist=48,caber=(300,431))
        s=Image.new('RGBA',(300,431));s.alpha_composite(i,((300-i.width)//2,431-i.height));s.save(SAI+'warning_alex.png')
    claro=np.array([0xEA,0xDB,0xC6],float)      # papel da interface GM
    def fundo(w,h):
        g=np.linspace(1.03,.90,h)[:,None,None]*np.ones((h,w,1))*claro;return Image.fromarray(np.clip(g,0,255).astype(np.uint8)).convert('RGBA')
    def sombra(s,cx,cy,w,h,f=.30):
        m=Image.new('L',s.size);ImageDraw.Draw(m).ellipse((cx-w/2,cy-h/2,cx+w/2,cy+h/2),fill=int(255*f));m=m.filter(ImageFilter.GaussianBlur(3));s.paste((60,42,28,255),(0,0),m)
    if quer('classic_skin_comp'):
        s=fundo(1075,630)
        X=[('noor',555,185,0,22,(dict(r=(10,0,7)),dict(r=(-10,0,-7)),5)),('zuri',480,385,0,10,(dict(r=(-6,0,14)),dict(r=(8,0,-5)),-4)),('makena',450,540,0,2,(dict(r=(0,0,158)),dict(r=(0,0,-10)),6)),('sunny',480,695,0,-10,(dict(r=(8,0,5)),dict(r=(-6,0,-14)),4)),('ari',555,890,0,-22,(dict(r=(-12,0,8)),dict(r=(12,0,-8)),-5))]
        for n,y,x,f,g,(bd,be,c) in sorted(X,key=lambda m:m[1]):
            h=int(330+(y-450)*1.25)
            i=render(gente(n,dict(bd=bd,be=be,cabeca=dict(r=(3,-g*.5,c)),pd=dict(r=(-7,0,2)),pe=dict(r=(7,0,-2)))),yaw=g,pitch=9,dist=75,caber=(400,h if n!='makena' else h+45))
            sombra(s,x,y-10,h*.42,h*.11);s.alpha_composite(i,(x-i.width//2,y-i.height))
        s.convert('RGB').convert('RGBA').save(SAI+'classic_skin_comp.png')
    if quer('persona_key_comp'):
        s=fundo(1075,630);d=ImageDraw.Draw(s);CR=(0x5C,0x40,0x2E,255);
        def limpa(n,manter,pele=None):
            t=tex(SK(n)).copy();m=np.zeros(t.shape[:2],bool)
            for x,y,w,h in manter:m[y:y+h,x:x+w]=1
            if pele is not None:
                k=tex(SK(n))[pele[1]:pele[3],pele[0]:pele[2],:3].reshape(-1,3).astype(float);m&=np.abs(t[...,None,:3].astype(float)-k).max(-1).min(-1)>10
            for x,y in((8,16),(24,48),(48,16),(40,48),(8,32),(8,48),(48,32),(56,48)):
                if n!='efe':m[y:y+4,x:x+4]=0
            t[~m]=0;return t
        def recorte(i,b=5):
            g=Image.new('RGBA',(i.width+2*b+2,i.height+2*b+2));g.alpha_composite(i,(b+1,b+1));a=g.getchannel('A').point(lambda v:255*(v>90)).filter(ImageFilter.MaxFilter(2*b+1)).filter(ImageFilter.GaussianBlur(.8))
            o=Image.new('RGBA',g.size,(0xF9,0xF5,0xEE,255));o.putalpha(a);o.alpha_composite(g);return o
        J=jogador()
        bl=dict(bd=dict(r=(0,0,12)),be=dict(r=(0,0,-12)))
        pe=[('camisa',limpa('ari',[(16,16,24,16),(16,32,24,16),(40,16,16,13),(32,48,16,13),(40,32,16,13),(48,48,16,13)],(28,16,32,20)),bl,('corpo','bd','be'),20,(235,215),(190,240)),
            ('casaco',limpa('noor',[(16,16,24,16),(16,32,24,16),(40,16,16,14),(32,48,16,14),(40,32,16,14),(48,48,16,14)],(48,16,52,20)),bl,('corpo','bd','be'),-18,(270,235),(880,300)),
            ('calca',limpa('sunny',[(0,16,16,12),(16,48,16,12),(0,32,16,12),(0,48,16,12)]),dict(pd=dict(r=(6,0,6)),pe=dict(r=(-6,0,-6))),('pd','pe'),16,(150,190),(240,480)),
            ('bota',limpa('efe',[(0,29,16,3),(16,61,16,3),(8,16,4,4),(24,48,4,4)]),dict(pd=dict(r=(6,0,6)),pe=dict(r=(-6,0,-6))),('pd','pe'),-14,(150,120),(845,530)),
            ('lenco',limpa('makena',[(8,0,8,8),(0,8,32,4),(40,0,8,8),(32,8,32,3)]),{},('cabeca',),24,(170,130),(810,85))]
        p=dict(bd=dict(r=(-10,0,9)),be=dict(r=(12,0,-9)),cabeca=dict(r=(2,-6,-3)),pd=dict(r=(8,0,1)),pe=dict(r=(-10,0,-1)))
        i=render(gente('makena',p),yaw=14,pitch=8,dist=80,caber=(330,505));sombra(s,537,594,210,46);cx=537
        ln=lambda *q:d.line(q,fill=CR,width=5,joint='curve')
        ln((270,300),(360,300),(360,330),(537,330));ln((300,500),(410,500),(410,450),(537,450));ln((800,300),(660,300),(660,315),(560,315));ln((790,530),(640,530),(640,565),(560,565));ln((740,85),(537,85),(537,150))
        for n,t,ps,so,g,c,(x,y) in pe:
            j=recorte(render(gente(t,ps,so=so),yaw=g,pitch=10 if n!='lenco' else 16,dist=70,caber=c));s.alpha_composite(j,(x-j.width//2,y-j.height//2))
        s.alpha_composite(i,(cx-i.width//2,600-i.height));s.save(SAI+'persona_key_comp.png')
    if quer('rating_screen'):
        g=tex('block/grass_block_top').astype(float);g[...,:3]*=VERDE/255.;g=g.astype(np.uint8);G=(g,'block/grass_block_side');T=('block/dirt','block/dirt');F=[]
        alt=lambda x,z:(2 if x in(-1,0) and z>=3 else 1 if x>=1 and z>=2 else 1 if x<=-3 and z>=3 else 0)
        for x in range(-7,8):
            for z in range(-1,8):
                h=alt(x,z)
                for k in range(h+1):F+=bloco(G if k==h else T,x*16,24-16*k,z*16)
                if h==0:F+=bloco(T,x*16,40,z*16)
        em=lambda x,z,h:(x*16+8,-16*h,z*16+8)
        def heroi(sk,f,pose,pos,gi,it,pu,mira):
            m=jogador(f);A,a=osso(m,'bd',pose,pos,gi);return gente(sk,pose,f,pos=pos,giro=gi)+item(it,np.eye(3),A@np.array([-1 if not f else -.5,9.5,-1.])+a,pu,mira,1.05,(.45,0,1.))
        F+=heroi('alex',1,dict(corpo=dict(r=(4,0,0)),bd=dict(r=(-48,0,12)),be=dict(r=(30,0,-10)),pd=dict(r=(28,0,0)),pe=dict(r=(-28,0,0)),cabeca=dict(r=(2,-8,6))),em(-1.75,-.3,0),(0,-14,0),'item/iron_sword',(3,13),(-.12,-1,-.25))
        F+=heroi('steve',0,dict(corpo=dict(r=(5,0,0)),bd=dict(r=(-62,0,10)),be=dict(r=(34,0,-14)),pd=dict(r=(30,0,0)),pe=dict(r=(-30,0,0)),cabeca=dict(r=(0,10,-4))),em(1.0,-.3,0),(0,20,0),'item/iron_pickaxe',(4,12),(-.4,-1,-.2))
        F+=montar(LOBO,[('entity/wolf/wolf_tame',None)],dict(rabo=dict(r=(110,0,0)),cabeca=dict(r=(6,6,0))),pos=em(-.6,2.95,2),giro=(0,12,0))
        F+=montar(PORCO,[('entity/pig/pig',None)],dict(cabeca=dict(r=(0,8,0)),fd=dict(r=(-20,0,0)),te=dict(r=(-20,0,0)),fe=dict(r=(20,0,0)),td=dict(r=(20,0,0))),pos=em(-.45,1.0,0),giro=(0,24,0))
        i=render(F,yaw=0,pitch=9,dist=98,tam=(645,453),centro=(0,-2,10),foco=8.3)
        b=Image.open(TX+'gui/title/background/panorama_0.png').convert('RGBA');b=b.resize((800,800),Image.BICUBIC).crop((60,175,705,628));b.alpha_composite(i);b.save(SAI+'rating_screen.png')
