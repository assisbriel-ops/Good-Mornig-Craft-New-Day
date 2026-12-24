"""Previa dos botoes. uso: python3 previa.py /caminho/do/repo saida.png"""
import sys,os,json
from PIL import Image,ImageChops
R=sys.argv[1]+'/assets/minecraft/textures/';A=os.path.dirname(os.path.abspath(__file__))
T=A+'/para-a-base/textures/ui/';P=os.path.dirname(A)+'/pacote/textures/ui/'
def t(n,w,h):
    q=T+n if os.path.exists(T+n+'.png') else P+n
    i=Image.open(q+'.png').convert('RGBA');o=Image.new('RGBA',(w*2,h*2))
    j=json.load(open(q+'.json')) if os.path.exists(q+'.json') else {}
    s=j.get('nineslice_size',0)
    if not s:return i.resize((w*2,h*2),0)
    s=s if isinstance(s,list) else [s]*4;f=i.width/j['base_size'][0];W,H=i.size;l,u,r,b=[round(k*f) for k in s];L,U,Q,B=[k*2 for k in s]
    for a,c,X,Y in((0,l,0,L),(l,W-r,L,w*2-Q),(W-r,W,w*2-Q,w*2)):
        for d,e,x,y in((0,u,0,U),(u,H-b,U,h*2-B),(H-b,H,h*2-B,h*2)):
            if Y>X and y>x and c>a and e>d:o.paste(i.crop((a,d,c,e)).resize((Y-X,y-x),0),(X,x))
    return o
FT=Image.open(R+'font/ascii.png').convert('RGBA');K=FT.width//128
AC={'ã':('a','~'),'õ':('o','~'),'ç':('c',','),'á':('a',"'"),'é':('e',"'"),'ê':('e','^'),'í':('i',"'"),'ú':('u',"'"),'ó':('o',"'")}
def letra(c):
    n=ord(c);g=FT.crop((n%16*8*K,n//16*8*K,(n%16+1)*8*K,(n//16+1)*8*K)).getchannel('A').resize((16,16),0)
    return g,(4*2 if c==' ' else (g.getbbox() or (0,0,6,0))[2]+2)
def txt(im,x,y,s,cor,sombra=False,meio=None):
    n=''.join(AC.get(c,(c,))[0] for c in s);w=sum(letra(c)[1] for c in n)
    if meio is not None:x=x+(meio*2-w)//2/2
    for dx,co in(((1,tuple(v//4 for v in cor)),) if sombra else ())+((0,cor),):
        X=int(x*2)+dx*2
        for o,c in zip(s,n):
            g,a=letra(c);im.paste(co,(X,int(y*2)+dx*2),g)
            if o in AC:
                m=AC[o][1];Y=int(y*2)+dx*2;d={'~':[(2,0),(4,-2),(6,0),(8,-2)],"'":[(6,-2),(4,0)],'^':[(4,-2),(2,0),(6,0)],',':[(4,14),(2,16)]}[m]
                for p,q in d:im.paste(co,(X+p,Y+q,X+p+2,Y+q+2))
            X+=a
BR=(255,255,255);ES=(43,32,32);CZ=(224,224,224)
W,H=400,318;im=Image.new('RGBA',(W*2,H*2))
def ladr(n,box,esc=1):
    a=Image.open(R+'block/'+n+'.png').convert('RGBA').crop((0,0,16,16)).resize((32,32),0);a=Image.eval(a,lambda v:int(v*esc));a.putalpha(255)
    q=Image.new('RGBA',(box[2]*2,box[3]*2))
    for x in range(0,q.width,32):
        for y in range(0,q.height,32):q.paste(a,(x,y))
    im.paste(q,(box[0]*2,box[1]*2))
ladr('moss_block',(0,0,W,H),.72)
def por(n,x,y,w,h):im.alpha_composite(t(n,w,h),(int(x*2),int(y*2)))
def bot(n,x,y,w,h,s,c,so=False,d=0):por(n,x+1,y+1,w-2,h-2);txt(im,x,y+(h-8)/2+d,s,c,so,w)
def tit(x,y,s):txt(im,x,y,s,BR,True)
tit(10,8,'Botões')
for i,(n,s,c,so,d) in enumerate([('button_borderless_light','Jogar',BR,1,0),('button_borderless_lighthover','Com o dedo em cima',ES,0,0),('button_borderless_lightpressed','Apertado',ES,0,1),('disabledButtonNoBorder','Desativado',CZ,1,0)]):bot(n,10,22+i*26,150,24,s,c,so,d)
for X,c in((10,(19,19,19)),(87,BR)):im.paste(c,(X*2,260,X*2+146,308))
bot('button_borderless_dark',10,130,73,24,'Escuro',BR);bot('button_borderless_darkhover',87,130,73,24,'Em cima',BR)
tit(180,8,'Chaves')
for i,n in enumerate(('toggle_off','toggle_off_hover','toggle_on','toggle_on_hover')):por(n,180+i*38,22,30,16)
tit(180,48,'Caixas e bolinhas')
for i,n in enumerate(('checkbox_space','checkbox_spaceHover','checkbox_check','checkbox_checkHover','checkbox_checkDisabled','radio_off','radio_off_hover','radio_on','radio_on_hover')):por(n,180+i*17,62,10,10)
tit(180,82,'Barra deslizante')
def bar(y,h,p):
    f='_hover' if h else '';im.paste((255,)*3 if h else (0,0,0),(360,int(y*2)+6,720,int(y*2)+26));por('slider_background'+f,181,y+4,178,8);por('slider_progress'+f,181,y+4,p,8);por('slider_button_'+('hover' if h else 'default'),176+p,y,10,16)
bar(95,0,110);bar(117,1,60)
tit(180,140,'Fechar');por('close_button_default',220,136,15,15);por('close_button_hover',240,136,15,15)
tit(275,140,'Farol')
for i,n in enumerate(('default','hover','pressed','locked')):por('beacon_button_'+n,305+i*23,133,22,22)
# configuracoes
tit(10,166,'Tela de opções')
por('dialog_background_opaque',10,178,230,130)
im.alpha_composite(Image.new('RGBA',(300,236),(20,16,14,150)),(170,366))
for i,(n,s,c,so) in enumerate([('button_borderless_light','Geral',BR,1),('button_borderless_lightpressednohover','Vídeo',ES,0),('button_borderless_light','Som',BR,1),('button_borderless_light','Idioma',BR,1)]):bot(n,16,184+i*23,66,22,s,c,so)
txt(im,92,190,'Nuvens',BR);por('toggle_on',192,186,30,16);txt(im,92,212,'Tela cheia',BR);por('toggle_off',192,208,30,16)
txt(im,92,234,'Brilho',BR);im.paste((0,0,0),(184,492,440,512));por('slider_background',93,247,126,8);por('slider_progress',93,247,80,8);por('slider_button_default',168,243,10,16)
bot('button_borderless_light',90,272,128,24,'Pronto',BR,1);por('ScrollRail',228,186,3,112);por('ScrollHandle',227,188,5,44)
# abas
tit(260,166,'Abas')
ic=['item/compass','item/iron_sword','item/apple','item/book']
for i,n in enumerate(('TabTopFrontLeftMost','TabTopBack','TabTopBackHover','TabTopBackRightMost')):
    por(n,262+i*27,180,26,32);a=Image.open(R+ic[i]+'.png' if os.path.exists(R+ic[i]+'.png') else R+'item/apple.png').convert('RGBA').crop((0,0,16,16)).resize((32,32),0);im.alpha_composite(a,((267+i*27)*2,188*2))
por('dialog_background_opaque',260,207,125,101)
im.save(sys.argv[2])
im.resize((W*4,H*4),0).convert('RGB').save(sys.argv[2])
