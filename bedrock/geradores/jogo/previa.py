"""Simulacao (nao e foto do jogo) das telas do jogo. uso: python3 previa.py saida.png"""
import os,sys,glob
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
H=os.path.dirname(os.path.abspath(__file__));B=os.path.dirname(H);R='/home/user/good-mornig-craft-new-day/';A=R+'assets/minecraft/textures/'
def tx(n):
    for r in(H+'/para-a-base/',B+'/icones/para-a-base/',B+'/pacote/','/tmp/bedrock-samples/resource_pack/'):
        if os.path.exists(r+'textures/'+n+'.png'):return Image.open(r+'textures/'+n+'.png').convert('RGBA'),r+'textures/'+n+'.json'
import json
def img(n,w=None,h=None):
    i,j=tx(n);w=w or i.width;h=h or i.height
    if not os.path.exists(j):return i.resize((w,h),0)
    s=json.load(open(j)).get('nineslice_size',0);s=s if isinstance(s,list) else [s]*4;o=Image.new('RGBA',(w,h))
    for x0,x1,X0,X1 in((0,s[0],0,s[0]),(s[0],i.width-s[2],s[0],w-s[2]),(i.width-s[2],i.width,w-s[2],w)):
        for y0,y1,Y0,Y1 in((0,s[1],0,s[1]),(s[1],i.height-s[3],s[1],h-s[3]),(i.height-s[3],i.height,h-s[3],h)):
            if x1>x0 and y1>y0 and X1>X0 and Y1>Y0:o.paste(i.crop((x0,y0,x1,y1)).resize((X1-X0,Y1-Y0),0),(X0,Y0))
    return o
F=[p for p in(A+'font/ascii.png',*glob.glob(R+'vanilla/**/font/ascii.png',recursive=True)) if os.path.exists(p)][0];F=Image.open(F).convert('RGBA');k=F.width//128
def larg(t):return sum(4 if h==' ' else gl(h)[1]+1 for h in t)
def gl(h):
    n=ord(h);q=F.crop((n%16*8*k,n//16*8*k,(n%16+1)*8*k,(n//16+1)*8*k)).resize((8,8),0);b=q.getchannel('A').getbbox();return q.getchannel('A'),(b[2] if b else 3)
def esc(c,t,x,y,cor=(255,255,255),s=False,meio=False,z=1):
    if meio:x-=larg(t)*z//2
    if s:esc(c,t,x+z,y+z,tuple(q//4 for q in cor),z=z)
    for h in t:
        if h!=' ':a,w=gl(h);a=a.resize((8*z,8*z),0);c.paste(Image.new('RGBA',a.size,cor+(255,)),(int(x),int(y)),a);x+=(w+1)*z
        else:x+=4*z
W,Hh=400,240
def cena(n,esc_=.75):
    p=Image.open(A+f'gui/title/background/panorama_{n}.png').convert('RGB');s=max(W/p.width,Hh/p.height);p=p.resize((round(p.width*s)+1,round(p.height*s)+1));t=(p.height-Hh)//2
    return ImageEnhance.Brightness(p.crop((0,t,W,t+Hh))).enhance(esc_).convert('RGBA')
item=lambda n:Image.open(A+'item/'+n+'.png').convert('RGBA').crop((0,0,16,16))
C=[]
c=cena(0,.6);x,y=40,8;c.alpha_composite(img('ui/gm/livro_aberto/paginas',320,207),(x,y))
for i,t in enumerate(['Querido diario,','hoje o dia nasceu','amarelinho. Plantei','trigo, fiz pao e vi','uma raposa dormindo','no jardim.']):esc(c,t,x+24,y+27+i*10,(0,0,0))
for px,t in((85,'Pagina 1 de 4'),(235,'Pagina 2 de 4')):esc(c,t,x+px,y+13,tuple(round(q*255) for q in json.load(open(H+'/para-a-base/ui/book_screen.json'))['page_number_label']['color']),meio=True)
bx=x+160+20
for n in('book_shiftleft_default','book_addtextpage_default','book_trash_default','book_shiftright_default'):
    i=img('ui/'+n);c.alpha_composite(i,(bx,y+170));bx+=i.width+6
c.alpha_composite(img('ui/book_pageright_default'),(x+320-7-24,y+207-9-24));c.alpha_composite(img('ui/close_button_default',14,14),(x+320-14-14,y+7));C.append(('Livro e pena',c))
c=cena(1,.6)
def placa(n,x,y,w,h):c.alpha_composite(img('ui/'+n).resize((w,h),0),(x,y))
placa('sign',10,14,192,93);placa('hanging_sign',222,2,168,168);placa('cherry_sign',10,120,96,46);placa('pale_oak_sign',112,120,96,46);placa('poplar_sign',10,176,96,46);placa('sign_spruce',112,176,96,46)
for i,t in enumerate(['Bom dia!','Padaria da','esquina']):esc(c,t,106,26+i*22,(30,20,15),meio=True,z=2)
for i,t in enumerate(['Aberto','ate tarde']):esc(c,t,306,90+i*22,(30,20,15),meio=True,z=2)
C.append(('Placas',c))
c=cena(2,.6);x,y=112,30;c.alpha_composite(img('ui/purpleBorder',176,150),(x,y));esc(c,'Saco',x+12,y+10,s=True)
I=['apple','bread','carrot','wheat','honeycomb','egg','sweet_berries','bone','feather','string','stick','flint']
for q,n in enumerate(I):
    X,Y=x+18+q%4*36,y+26+q//4*36;c.alpha_composite(img('ui/bundle_item_background',34,34),(X,Y));c.alpha_composite(item(n).resize((24,24),0) if 0 else item(n),(X+9,Y+9))
bc=json.load(open(H+'/juntar-em-ui_common.json'))['storage_bar']['primary_color'];ox=30
for q,n in enumerate(['bundle','bundle_red','bundle_yellow','bundle_lime','bundle_light_blue','bundle_pink']):
    i,_=tx('items/'+n);c.alpha_composite(i.crop((0,0,16,16)).resize((48,48),0),(ox+q*58,186));d=ImageDraw.Draw(c);d.rectangle((ox+q*58+6,234,ox+q*58+42,236),fill=(0,0,0,255));d.rectangle((ox+q*58+6,234,ox+q*58+12+q*6,235),fill=tuple(round(v*255) for v in bc[:3])+(255,))
C.append(('Saco',c))
c=cena(3,.8);c.alpha_composite(img('ui/emote_wheel_updated_select_1'),(128,20));esc(c,'Acenar',200,88,s=True,meio=True);c.alpha_composite(img('ui/button_borderless_light',120,23),(140,190));esc(c,'Trocar gestos',200,198,s=True,meio=True);C.append(('Roda de gestos',c))
c=cena(0,.6);c.alpha_composite(img('ui/dialog_background_opaque',336,160),(32,36));c.alpha_composite(img('ui/dialog_bubble',222,97),(138,46));c.alpha_composite(img('ui/dialog_bubble_point'),(123,86))
s=[p for p in(A+'entity/player/wide/steve.png',*glob.glob(R+'vanilla/**/player/wide/steve.png',recursive=True)) if os.path.exists(p)][0];s=Image.open(s).convert('RGBA');kk=s.width//64;f=Image.new('RGBA',(16,20))
for (a,b,w,h),p in [((8,8,8,8),(4,0)),((20,20,8,12),(4,8)),((44,20,4,12),(0,8)),((36,52,4,12),(12,8))]:f.alpha_composite(s.crop((a*kk,b*kk,(a+w)*kk,(b+h)*kk)).resize((w,h),0),p)
c.alpha_composite(f.resize((64,80),0),(48,63))
for i,t in enumerate(['Bom dia, viajante!','O moinho fica depois da ponte.','Quer uma carona?']):esc(c,t,150,58+i*12,(0,0,0))
for i,t in enumerate(['Quero sim','Agora nao','Ate logo']):c.alpha_composite(img('ui/button_borderless_light',106,18),(40+i*109,160));esc(c,t,40+i*109+53,165,s=True,meio=True)
C.append(('Conversa com NPC',c))
c=cena(1,1.0);d=Image.new('RGBA',(W,40),(0,0,0,110));c.alpha_composite(d,(0,0));esc(c,'<Gabi> bom dia!',6,4,s=True);esc(c,'<Leo> bora construir a ponte?',6,15,s=True)
c.alpha_composite(img('ui/button_borderless_light',27,27),(4,44));q=img('ui/chat_keyboard');c.alpha_composite(q,(13,54));c.alpha_composite(img('ui/edit_box_indent',310,27),(33,44));esc(c,'bora!',40,54,s=True);c.alpha_composite(img('ui/button_borderless_light',50,27),(346,44));c.alpha_composite(img('ui/chat_send'),(360,49))
c.alpha_composite(img('ui/joystick_frame'),(22,150));c.alpha_composite(img('ui/joystick_knob'),(38,162))
for n,X,Y in(('jump',350,190),('sneak',96,196),('sprint',96,166),('attack',312,172),('interact',350,146),('mount',312,136),('pick_block',274,190),('flyingascend_pressed',274,154)):c.alpha_composite(img('ui/'+n).resize((32,32),0) if 0 else img('ui/'+n).resize((33,33),0),(X,Y))
C.append(('Chat e botoes de toque',c))
Z=3;ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',40);G=30;o=Image.new('RGB',(3*W*Z+4*G,2*(Hh*Z+70)+G*2),(238,226,212));d=ImageDraw.Draw(o)
nome={'Chat e botoes de toque':'Chat e botões de toque'}
for q,(t,c) in enumerate(C):
    X=G+q%3*(W*Z+G);Y=G+q//3*(Hh*Z+70+10);d.text((X,Y),nome.get(t,t),font=ft,fill=(61,42,33));o.paste(c.convert('RGB').resize((W*Z,Hh*Z),0),(X,Y+55))
o.save(sys.argv[1])
