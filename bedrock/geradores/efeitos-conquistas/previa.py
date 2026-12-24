import sys,json
from PIL import Image,ImageDraw
P='/mnt/project-files/interface-bedrock/pacote/textures/ui/';G='/home/user/good-mornig-craft-new-day/assets/minecraft/textures/'
V='/home/user/mojang/bedrock-samples/resource_pack/textures/ui/'
F=Image.open(G+'font/ascii.png').convert('RGBA');acc=Image.open('/home/user/good-mornig-craft-new-day/vanilla/1.21.1/textures/font/ascii.png').convert('RGBA')
k0=F.width//128
SUB=str.maketrans('áâãçéêíóôõúÁ','aaaceeiooouA')
def txt(im,x,y,s,c,sh=True):
    for ch in s.translate(SUB):
        o=ord(ch)
        g=acc.crop((o%16*8,o//16*8,o%16*8+8,o//16*8+8));bb=g.split()[3].getbbox();w=(bb[2] if bb else 3)
        for d,col in(((1,1),tuple(v//4 for v in c)),((0,0),c)):
            if d==(1,1) and not sh:continue
            im.paste(Image.new('RGBA',g.size,col+(255,)),(x+d[0],y+d[1]),g.split()[3])
        x+=w+1
    return x
def o(p):return Image.open(p).convert('RGBA')
def ns(p,w,h):
    i=o(p+'.png');j=json.load(open(p+'.json'));s=j['nineslice_size'];s=s if isinstance(s,list) else [s]*4;l,t,r,b=s;W,H=i.size;r_=Image.new('RGBA',(w,h))
    for a,c,A,C in((0,l,0,l),(l,W-r,l,w-r),(W-r,W,w-r,w)):
        for d,e,D,E in((0,t,0,t),(t,H-b,t,h-b),(H-b,H,h-b,h)):r_.paste(i.crop((a,d,c,e)).resize((C-A,E-D),0),(A,D))
    return r_
bg=lambda w,h:Image.new('RGBA',(w,h),(112,146,104,255))
S=bg(560,330) 
# lista
m=ns(P+'gm/efeitos/painel',330,206);S.alpha_composite(o(P+'gm/efeitos/aba.png'),(336,20));S.alpha_composite(m,(8,20));txt(S,344,28,'x',(255,255,255))
L=[('speed','Velocidade II','2:41',0),('strength','Força','1:12',0),('regeneration','Regeneração','0:38',1),('night_vision','Visão noturna','7:55',0),('bad_omen','Mau presságio','99:12',0),('conduit_power','Poder do canal','0:16',1)]
for n,(e,t,u,a) in enumerate(L):
    y=26+n*32;S.alpha_composite(ns(P+'gm/efeitos/faixa'+('_ambiente' if a else ''),240,32),(48,y));S.alpha_composite(o(P+e+'_effect.png'),(54,y+7));txt(S,82,y+6,t,(255,255,255));txt(S,82,y+18,u,(237,224,204),False)
txt(S,8,6,'Tela de efeitos',(255,255,255));txt(S,376,6,'Durante o jogo',(255,255,255));txt(S,376,84,'Todos os ícones',(255,255,255))
for n,(e,_,_,a) in enumerate(L[:6]):
    x=376+n*26;S.alpha_composite(o(P+('hud_mob_ambient_effect_background' if a else 'hud_mob_effect_background')+'.png'),(x,20));S.alpha_composite(o(P+e+'_effect.png'),(x+3,23))
import glob
for n,f in enumerate(sorted(glob.glob(P+'*_effect.png'))):S.alpha_composite(o(f),(376+n%7*24,98+n//7*24))
S.crop((0,0,556,236)).resize((1668,708),0).save('/mnt/project-files/interface-bedrock/previas/efeitos.png')
T=bg(420,176)
txt(T,8,6,'Conquista',(255,255,255));T.alpha_composite(ns(P+'gm/avisos/conquista',184,28),(8,18));T.alpha_composite(o(V+'xbox4.png').resize((13,13),1),(14,25));txt(T,31,22,'Conquista desbloqueada!',(255,255,255),False);T.alpha_composite(o(V+'gamerscore.png').resize((7,7),0),(31,34));txt(T,41,33,'10 - Hora da mina!',(237,224,204),False)
txt(T,216,6,'Outros avisos',(255,255,255));T.alpha_composite(ns(P+'greyBorder',184,28),(216,18));txt(T,224,22,'Captura de tela salva',(255,255,255),False);txt(T,224,33,'Toque para ver',(237,224,204),False)
txt(T,8,62,'Receita nova',(255,255,255));T.alpha_composite(ns(P+'gm/avisos/receita',164,34),(8,74));T.alpha_composite(o(P+'gm/avisos/circulo.png'),(14,79));T.alpha_composite(o(G+'item/bread.png').crop((0,0,16,16)),(18,83));txt(T,41,82,'Receita desbloqueada!',(74,51,36),False);txt(T,41,93,'Pão',(115,87,64),False)
txt(T,216,62,'Botão de conquistas',(255,255,255));T.alpha_composite(o(P+'achievements_pause_menu_icon.png'),(216,76))
T.crop((0,0,408,116)).resize((1632,464),0).save('/mnt/project-files/interface-bedrock/previas/avisos-conquistas.png')
