import sys,json,os
from PIL import Image,ImageDraw,ImageFont
sys.argv=['x','/home/user/good-mornig-craft-new-day','/tmp/w/lixo.png']
src=open('/mnt/project-files/interface-bedrock/botoes/previa.py').read()
i=src.index('BR=(255')
exec(src[:i].replace("os.path.abspath(__file__)","'/mnt/project-files/interface-bedrock/botoes/previa.py'"))
O='/mnt/project-files/interface-bedrock/icones/para-a-base/textures/ui/'
W,H=460,352;im=Image.new('RGBA',(W*2,H*2),(0,0,0,255))
pan=Image.open(R+'gui/title/background/panorama_0.png').convert('RGB');pan=pan.resize((W*2,W*2)).crop((0,120,W*2,120+H*2));im.paste(pan,(0,0))
def put(a,x,y):im.alpha_composite(a,(int(x*2),int(y*2)))
def bt(x,y,w,h=20,n='button_borderless_light'):put(t(n,w,h),x,y)
def ic(n,x,y,w,h):
    "icone centrado na caixa w x h, como o jogo (mantem proporcao)"
    a=Image.open(O+n+'.png').convert('RGBA');k=min(w*2/a.width,h*2/a.height);a=a.resize((round(a.width*k),round(a.height*k)),0 if k>=1 else Image.BOX)
    im.alpha_composite(a,(int(x*2+(w*2-a.width)/2),int(y*2+(h*2-a.height)/2)))
WT=(255,255,255)
def painel(x,y,w,h):put(t('dialog_background_opaque',w,h),x,y)
# 1 pausa
txt(im,12,8,'Menu de pausa',WT,True)
names=[('Voltar ao jogo',None),('Configurações','settings_pause_menu_icon'),('Mercado','marketplace_pause_menu_icon'),('Histórias do Realms','realms_stories_pause_menu_icon'),('Convidar amigos','invite_base')]
for k,(s,i) in enumerate(names):
    y=20+k*24;bt(10,y,150);txt(im,36,y+6,s,WT,True,meio=120)
    if i:ic(i,14,y+3,24,14)
for k,i in enumerate(['Feedback','camera-yo','permissions_op_crown','icon_bell']):bt(10+k*27,142,24);ic(i,10+k*27,144,24,16)
# 2 tela de jogar
txt(im,180,8,'Tela de jogar',WT,True)
for k,(s,i) in enumerate((('Mundos','worldsIcon'),('Amigos','FriendsIcon'),('Servidores','servers'))):
    put(t('TabTopFront' if k==0 else 'TabTopBack',90,24),178+k*91,20);ic(i,182+k*91,24,16,16);txt(im,202+k*91,29,s,WT,True)
painel(178,42,272,122)
rows=[('Fazenda da serra','World','Ping_Green','online'),('Vila do Ilan','realmsIcon','Ping_Yellow','online'),('Ilha dos amigos','lan_icon','Ping_Red','online'),('Servidor antigo','Local','Ping_Offline_Red','offline')]
for k,(s,i,p,o) in enumerate(rows):
    y=49+k*27;bt(185,y,218,24);ic(i,190,y+4,16,16);txt(im,212,y+8,s,WT,True);ic(p,384,y+8,7,7);ic(o,370,y+8,7,7)
    bt(406,y,36,24);ic(['pencil_edit_icon','realmsSlotsEditIcon','world_download','trash'][k],408,y+3,32,18)
# 3 livro
txt(im,12,174,'Abas do livro de receitas',WT,True)
painel(10,186,150,72)
for k,i in enumerate(['icon_recipe_construction','icon_recipe_equipment','icon_recipe_item','icon_recipe_nature','magnifyingGlass']):
    put(t('TabTopFront' if k==0 else 'TabTopBack',27,26),14+k*28,192);ic(i,14+k*28,195,27,17)
for k,i in enumerate(['recipe_book_icon','inventory_icon','creative_icon','icon_crafting']):bt(16+k*34,226,30,24);ic(i,16+k*34,228,30,20)
# avisos
txt(im,12,266,'Avisos, hora e tempo',WT,True)
painel(10,278,150,64)
for k,i in enumerate(['WarningGlyph','ErrorGlyph','UpdateGlyph','infobulb','icon_mail','timer','trophy']):ic(i,16+k*20,283,18,20)
for k,i in enumerate(['time_1sunrise','time_2day','time_4sunset','time_5night','weather_clear','weather_rain','weather_thunderstorm']):ic(i,16+k*20,316,17,17)
# 4 ajustes
txt(im,180,174,'Configurações: colorido é o escolhido',WT,True)
painel(178,186,272,156)
g=[('Acessibilidade','accessibility_glyph'),('Teclado e mouse','keyboard_and_mouse_glyph'),('Controle','controller_glyph'),('Toque','touch_glyph'),('Vídeo','video_glyph'),('Som','sound_glyph'),('Idioma','language_glyph'),('Armazenamento','storageIcon'),('Assinaturas','subscription_glyph'),('Criador','creator_glyph'),('Perfil','profile_glyph'),('Multijogador','multiplayer_glyph')]
esc=(4,6)
for k,(s,i) in enumerate(g):
    x=184+(k%2)*131;y=191+k//2*25;on=k in(0,4,6,7,9);bt(x,y,128,22,'button_borderless_light' if not on else 'button_borderless_lighthover')
    n=i if not on else ('storageIconColor' if i=='storageIcon' else i+'_color');ic(n,x+3,y+2,25,18);txt(im,x+32,y+7,s,WT if not on else (76,46,32),not on)
os.makedirs('/mnt/project-files/interface-bedrock/icones/previas',exist_ok=True)
im.convert('RGB').save('/mnt/project-files/interface-bedrock/icones/previas/simulacao.png')
