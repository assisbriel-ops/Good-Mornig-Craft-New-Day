"""Simulação do HUD (não é foto do jogo). uso: python3 simular.py <repo da GM>"""
import os,sys
from PIL import Image,ImageOps
D=os.path.dirname(os.path.abspath(__file__));O=D+'/para-a-base/textures/';T=sys.argv[1]+'/assets/minecraft/textures/'
u=lambda n:Image.open(O+f'ui/{n}.png').convert('RGBA')
W,Hh=250,168;S=3
def fundo(n,cx=.5):
    p=Image.open(T+f'gui/title/background/panorama_{n}.png').convert('RGBA')
    return ImageOps.fit(p,(W*S,Hh*S),0 if p.width<700 else 1,centering=(cx,.5))
fa=Image.open(T+'font/ascii.png').convert('RGBA') if os.path.exists(T+'font/ascii.png') else Image.open(sys.argv[1]+'/vanilla/1.21.1/textures/font/ascii.png').convert('RGBA')
c=fa.width//16
def texto(l,s,x,y,cor=(255,255,255)):
    gs=[]
    for ch in s:
        g=fa.crop((ord(ch)%16*c,ord(ch)//16*c,ord(ch)%16*c+c,ord(ch)//16*c+c));b=g.getchannel('A').getbbox();gs.append((g,(b[2]+1) if b else 4))
    x-=sum(w for _,w in gs)//2
    for g,w in gs:
        a=g.getchannel('A')
        for d,k in((1,.25),(0,1)):
            i=Image.new('RGBA',g.size,tuple(int(v*k) for v in cor)+(255,));i.putalpha(a);l.alpha_composite(i,(x+d,y+d))
        x+=w
def fila(l,x,y,dx,cheio,meio,vazio,n,total=10):
    for i in range(total):
        X=x+dx*i
        if vazio:l.alpha_composite(u(vazio),(X,y))
        if n>=2*i+2:l.alpha_composite(u(cheio),(X,y))
        elif n==2*i+1:l.alpha_composite(u(meio),(X,y))
def hud(tipo='heart',montaria=False,bolhas=0,vida=15,sel=0,nivel='24',xp=.7,chefe=None,fome='hunger',arm=13,barra=None):
    l=Image.new('RGBA',(W,Hh));x=(W-182)//2;y=Hh-22
    l.alpha_composite(u('hotbar_start_cap'),(x,y));l.alpha_composite(u('hotbar_end_cap'),(x+181,y))
    for i in range(9):l.alpha_composite(u(f'hotbar_{i}'),(x+1+20*i,y))
    for i,n in enumerate(('diamond_sword','iron_pickaxe','iron_axe','bow','bread','apple','spyglass','water_bucket','clock_00')):
        p=T+f'item/{n}.png'
        if os.path.exists(p):
            im=Image.open(p).convert('RGBA')
            if im.size==(16,16):l.alpha_composite(im,(x+3+20*i,y+3))
    l.alpha_composite(u('selected_hotbar_slot'),(x-1+20*sel,y-1)) if x-1+20*sel>=0 and y+23<=Hh else l.paste(l,(0,0))
    if y+23>Hh:
        s=u('selected_hotbar_slot').crop((0,0,24,23));l.alpha_composite(s,(x-1+20*sel,y-1))
    if barra=='loc':
        l.alpha_composite(u('locator_bg'),(x,y-7))
        for i,(p,cor) in enumerate(((30,(240,120,90)),(88,(120,200,240)),(140,(250,210,90)))):
            d=u(f'locator_bar_dot_{i}');d=Image.merge('RGBA',[ch.point(lambda v,k=k:v*k//255) for ch,k in zip(d.split()[:3],cor)]+[d.getchannel('A')]);l.alpha_composite(d,(x+p,y-7+(5-d.height)//2))
        l.alpha_composite(u('locator_arrow_up'),(x+88,y-13))
    else:
        a,b=('horse_jump_empty','horse_jump_full') if montaria else ('experiencebarempty','experiencebarfull')
        l.alpha_composite(u(a),(x,y-7));w=int(182*xp);l.alpha_composite(u(b).crop((0,0,w,5)),(x,y-7))
        if not montaria:texto(l,nivel,W//2,y-13,(128,255,32))
    fila(l,x,y-17,8,tipo,tipo+'_half','heart_background',vida)
    if arm:fila(l,x,y-27,8,'armor_full','armor_half','armor_empty',arm)
    if montaria:fila(l,x+173,y-17,-8,'horse_heart','horse_heart_half','heart_background',17)
    else:fila(l,x+173,y-17,-8,fome+'_full',fome+'_half',fome+'_background',15)
    if bolhas:
        for i in range(10):l.alpha_composite(u('bubble' if i<bolhas else 'bubble_pop' if i==bolhas else 'bubble_empty'),(x+173-8*i,y-27))
    if chefe:
        n,cor,v=chefe;texto(l,n,W//2,4);l.alpha_composite(u('empty_progress_bar'),(x,14));f=u('filled_progress_bar')
        f=Image.merge('RGBA',[ch.point(lambda q,k=k:q*k//255) for ch,k in zip(f.split()[:3],cor)]+[f.getchannel('A')]);l.alpha_composite(f.crop((0,0,int(182*v),5)),(x,14))
    m=Image.open(O+'gui/icons.png').convert('RGBA').crop((0,0,16,16));l.alpha_composite(m,(W//2-8,Hh//2-8))
    return l.resize((W*S,Hh*S),0)
def cena(n,camada=None,cx=.5,escuro=None,**k):
    b=fundo(n,cx)
    if escuro:b=Image.alpha_composite(b,Image.new('RGBA',b.size,escuro))
    if camada=='luneta':
        g=u('spyglass_scope').resize((Hh*S,Hh*S),1);l=Image.new('RGBA',b.size,(0,0,0,255));l.paste(g,((W-Hh)*S//2,0));b=Image.alpha_composite(b,l)
    if camada=='abobora':b=Image.alpha_composite(b,Image.open(O+'misc/pumpkinblur.png').convert('RGBA').resize(b.size,1))
    return Image.alpha_composite(b,hud(**k)) if camada!='luneta' else b
cs=[cena(0,chefe=('Ender Dragon',(190,120,235),.62)),cena(1,montaria=True,sel=3,xp=.8,vida=20,arm=20),
    cena(2,sel=7,bolhas=6,vida=9,arm=0,xp=.35,nivel='7',escuro=(30,80,170,110)),cena(3,tipo='poison_heart',fome='hunger_effect',sel=5,barra='loc'),
    cena(0,'luneta'),cena(1,'abobora',arm=5)]
g=12;o=Image.new('RGBA',(2*W*S+3*g,3*Hh*S+4*g),(245,240,228,255))
for i,q in enumerate(cs):o.paste(q,(g+i%2*(W*S+g),g+i//2*(Hh*S+g)))
o.convert('RGB').save(D+'/hud-previa.png');print(o.size)
