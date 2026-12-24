"""Simulação das telas (não é o jogo). uso: python3 previa.py SAIDA.png"""
import json,os,sys
import numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));A=[H+'/para-a-base/textures/ui/',H+'/../pacote/textures/ui/','/tmp/bs/r/resource_pack/textures/ui/'];R='/home/user/good-mornig-craft-new-day/assets/minecraft/textures/'
S=3;W,Ht=400,225
def tex(n):
    for a in A:
        if os.path.exists(a+n+'.png'):
            j=a+n+'.json';return Image.open(a+n+'.png').convert('RGBA'),json.load(open(j)) if os.path.exists(j) else {}
def nine(n,w,h):
    i,m=tex(n);w,h=round(w*S),round(h*S);s=m.get('nineslice_size',0) or 0;s=s if isinstance(s,list) else [s]*4;bw,bh=m.get('base_size',i.size);f=i.width/bw
    l,t,r,b=[int(q*f) for q in s];L,T,RR,B=[q*S for q in s];o=Image.new('RGBA',(w,h))
    for x0,x1,X0,X1 in((0,l,0,L),(l,i.width-r,L,w-RR),(i.width-r,i.width,w-RR,w)):
        for y0,y1,Y0,Y1 in((0,t,0,T),(t,i.height-b,T,h-B),(i.height-b,i.height,h-B,h)):
            if x1>x0 and y1>y0 and X1>X0 and Y1>Y0:o.paste(i.crop((x0,y0,x1,y1)).resize((X1-X0,Y1-Y0),0),(X0,Y0))
    return o
def tile(n,w,h,k=1):
    i,_=tex(n);i=i.resize((i.width*S*k,i.height*S*k),0);o=Image.new('RGBA',(round(w*S),round(h*S)))
    for x in range(0,o.width,i.width):
        for y in range(0,o.height,i.height):o.paste(i,(x,y))
    return o
F=Image.open(R+'font/ascii.png').convert('RGBA');c=F.width//16
def txt(t,cor=(255,255,255),k=1):
    x=0;o=Image.new('RGBA',(len(t)*8*c//8+8,c))
    import unicodedata
    for ch in unicodedata.normalize('NFD',t).encode('ascii','ignore').decode():
        if ch==' ':x+=4*c//8;continue
        g=F.crop((ord(ch)%16*c,ord(ch)//16*c,ord(ch)%16*c+c,ord(ch)//16*c+c));b=g.getbbox();g=g.crop((b[0],0,b[2],c));o.paste(g,(x,0));x+=g.width+c//8
    o=o.crop((0,0,max(1,x),c));a=o.split()[3];z=Image.new('RGBA',o.size,cor+(255,));z.putalpha(a);f=8/c*S*k;return z.resize((round(z.width*f),round(z.height*f)),0)
class T:
    def __init__(s,f):s.i=f
    def put(s,i,x,y,al=1):
        if al<1:i=i.copy();i.putalpha(i.split()[3].point(lambda q:int(q*al)))
        s.i.alpha_composite(i,(round(x*S),round(y*S)))
    def t(s,t,x,y,cor=(255,255,255),k=1,sh=False,centro=True):
        i=txt(t,cor,k);x=x-i.width/S/2 if centro else x
        if sh:s.put(txt(t,(40,28,20),k),x+k,y+k)
        s.put(i,x,y)
    def b(s,t,x,y,w,h=20,n='NormalButtonThinStroke' ):
        s.put(nine(n,w,h),x,y);s.t(t,x+w/2,y+h/2-4,sh=True)
def persp(yaw=0,pitch=-4,fov=85):
    f=[np.array(Image.open(A[0]+f'panorama_{k}.png').convert('RGB')) for k in range(6)];w,h=W*S,Ht*S;n=f[0].shape[0]
    k=np.tan(np.radians(fov/2))/(h/2);X,Y=np.meshgrid((np.arange(w)-w/2)*k,(np.arange(h)-h/2)*k);p=np.radians(pitch);Z=np.ones_like(X);Y,Z=Y*np.cos(p)-Z*np.sin(p)*-1,Z*np.cos(p)-Y*np.sin(p);y=np.radians(yaw);X,Z=X*np.cos(y)+Z*np.sin(y),Z*np.cos(y)-X*np.sin(y)
    o=np.zeros((h,w,3),np.uint8);m=np.maximum(np.maximum(abs(X),abs(Y)),abs(Z))
    for q,(cond,u,v) in enumerate(((Z==m,X,Y),(X==m,-Z,Y),(-Z==m,-X,Y),(-X==m,Z,Y),(-Y==m,X,Z),(Y==m,X,-Z))):
        a=np.clip(((u/m+1)/2*n).astype(int),0,n-1);b=np.clip(((v/m+1)/2*n).astype(int),0,n-1);o[cond]=f[q][b[cond],a[cond]]
    return Image.fromarray(o).convert('RGBA')
def ico(n,w,h):return tex(n)[0].resize((round(w*S),round(h*S)),1 if tex(n)[0].width>300 else 0)
MARROM=(61,41,32)
def inicio():
    s=T(persp(40));s.put(ico('title',220,37.8),90,22)
    for k,t in enumerate(('Jogar','Configuracoes')):s.b(t,130,82+k*24,140)
    s.put(nine('realms_button_borderless_default',140,20),130,130);s.t('Realms',200,136,sh=True)
    s.b('Loja',130,154,140);return s.i
def janela(s,n,x,y,w,h,vao,titulo,al=.8):
    vx,vy,vw,vh=vao;s.put(tile('gm/menu/casca_escura',vw,vh),x+vx,y+vy,al);s.put(nine(n,w,h),x,y);s.t(titulo,x+w/2,y+9,MARROM)
def aviso():
    s=T(persp(130));s.put(Image.new('RGBA',s.i.size,tex('screen_background')[0].getpixel((0,0))),0,0,.6)
    janela(s,'dialog_background_hollow_1',90,35,220,155,(8,23,204,56),'Baixar pacotes do mundo?')
    s.t('Este mundo usa um pacote',200,46+18);s.t('de recursos. Baixar agora?',200,46+32)
    s.b('Baixar e entrar',97,35+155-69,206,28);s.b('Sair',97,35+155-37,206,28);return s.i
def carregar(fundo,t,al):
    s=T(tile(fundo,W,Ht,2));s.put(Image.new('RGBA',s.i.size,(0,0,0,255)),0,0,al);s.put(ico('title',220,37.8),90,18)
    janela(s,'dialog_background_hollow_3',90,80,220,100,(8,23,204,69),'Carregando o mundo')
    s.t(t,200,118);b=tex('loading_bar')[0].crop((64*4,0,64*5,8));s.put(b.resize((64*S,8*S),0),168,142);return s.i
def pausa():
    s=T(persp(-60));s.put(Image.new('RGBA',s.i.size,tex('screen_background')[0].getpixel((0,0))),0,0,.5)
    s.put(ico('title',180,31),20,18)
    for k,t in enumerate(('Voltar ao jogo','Configuracoes','Loja','Salvar e sair')):s.b(t,30,62+k*26,160,22)
    s.put(tile('gm/menu/casca_escura',168,225),232,0,.9);s.t('Jogadores',307,30)
    for k,t in enumerate(('Alex','Steve')):s.put(nine('MainBannersHover',134,24),240,46+k*28);s.t(t,275,54+k*28,centro=False)
    s.b('Convidar',240,106,134);return s.i
def pacotes():
    s=T(tile('bg32',W,Ht));janela(s,'dialog_background_hollow_3',10,8,380,209,(8,23,364,178),'Pacotes de recursos',1)
    s.b('Meus pacotes',26,38,164);s.b('Ativos',208,38,164,n='classic-button-hover' if tex('classic-button-hover') else 'NormalButtonThin')
    pk=Image.open(R+'../../../pack.png').convert('RGBA').resize((28*S,28*S),0)
    for k,(x,t) in enumerate(((26,'Pacote do mundo'),(26,'Outro pacote'),(208,'Good Morning Craft'))):
        y=64+(k%2 if k<2 else 0)*38;s.put(nine('gm/menu/madeira_lisa',164,34),x,y);s.put(nine('gm/menu/linha_pacote',162,32),x+1,y+1)
        s.put(pk if k==2 else ico('gm/menu/casca',28,28),x+3,y+3);s.t(t,x+36,y+8,centro=False)
    s.put(nine('packs_border',164,24),208,100,.6);s.b('Desativar',212,103,156,18);return s.i
if __name__=='__main__':
    L=[inicio(),pausa(),carregar('gm/menu/terra','Construindo o terreno',.6),carregar('gm/menu/netherrack','Entrando no Nether',.45),aviso(),pacotes()]
    g=24;o=Image.new('RGB',(2*W*S+3*g,3*Ht*S+4*g),(38,28,22))
    for k,i in enumerate(L):o.paste(i.convert('RGB'),(g+(k%2)*(W*S+g),g+(k//2)*(Ht*S+g)))
    o.save(sys.argv[1])
