"""Menu inicial, fundos e janelas da GM no Bedrock. Gera para-a-base/. uso: python3 montar.py"""
import json,os
import numpy as np
from PIL import Image
R=os.environ.get('GM','/home/user/good-mornig-craft-new-day/');J=R+'assets/minecraft/textures/'
V=os.environ.get('BEDROCK','/tmp/bs/r/')+'resource_pack/textures/ui/'
H=os.path.dirname(os.path.abspath(__file__));O=H+'/para-a-base/textures/ui/';K=H+'/../pacote/textures/ui/'
ab=lambda p:Image.open(p).convert('RGBA')
def sv(n,i,ns=None,base=None):
    p=O+n+'.png';os.makedirs(os.path.dirname(p),exist_ok=True);i.save(p)
    if ns is not None:json.dump({'nineslice_size':ns,'base_size':list(base or i.size)},open(p[:-3]+'json','w'),indent=2)
    elif base:json.dump({'base_size':list(base)},open(p[:-3]+'json','w'),indent=2)
def px(i):return np.array(i).reshape(-1,4)
def tom(i,q):
    p=px(i);p=p[p[:,3]>200];l=p[:,:3]@[.3,.59,.11];o=np.argsort(l);return tuple(int(x) for x in p[o[int(q*(len(o)-1))]])
def flat(c,s=4):return Image.new('RGBA',(s,s),c)
casca=ab(J+'gui/menu_background.png');escura=ab(J+'gui/menu_list_background.png')
for i in(casca,escura):i.putalpha(255)
ESC,MED,FUN=tom(escura,.5),tom(casca,.5),tom(escura,.05)
moldura=ab(K+'dialog_background_opaque.png')
# panorama e logo
for k in range(6):sv(f'panorama_{k}',Image.open(J+f'gui/title/background/panorama_{k}.png').convert('RGB'))
logo=ab(J+'gui/title/minecraft.png').crop((0,0,1024,176));sv('title',logo)
# realms: a nossa logo sobre a faixa de la roxa, letras da fonte GM
rb=ab(R+'proximas/26.3/assets/minecraft/textures/gui/sprites/widget/realms_button.png')
rh=ab(R+'proximas/26.3/assets/minecraft/textures/gui/sprites/widget/realms_button_highlighted.png')
fonte=ab(J+'font/ascii.png');c=fonte.width//16
def texto(t,cor):
    L=[]
    for ch in t:
        g=fonte.crop((ord(ch)%16*c,ord(ch)//16*c,ord(ch)%16*c+c,ord(ch)//16*c+c));b=g.getbbox();L.append(g.crop((b[0],0,b[2],c)))
    u=max(1,c//8);w=sum(g.width+u for g in L)-u;i=Image.new('RGBA',(w,c));x=0
    for g in L:i.paste(g,(x,0));x+=g.width+u
    a=i.split()[3];o=Image.new('RGBA',i.size,cor);o.putalpha(a);return o.crop(o.getbbox())
def fatia(i,w,h,s,k=1):
    l,t,r,b=s;o=Image.new('RGBA',(w,h));X=[(0,l,0,l*k),(l,i.width-r,l*k,w-r*k),(i.width-r,i.width,w-r*k,w)];Y=[(0,t,0,t*k),(t,i.height-b,t*k,h-b*k),(i.height-b,i.height,h-b*k,h)]
    for a,z,A,Z in X:
        for d,e,D,E in Y:
            if z>a and e>d and Z>A and E>D:o.paste(i.crop((a,d,z,e)).resize((Z-A,E-D),0),(A,D))
    return o
tela=Image.new('RGBA',(1436,548));lg=logo.resize((820,141),1);tela.alpha_composite(lg,(308,100))
fx=rb.crop((0,0,130,20)).copy();fx.paste(rb.crop((190,0,200,20)),(120,0));fx=fx.resize((130*8,160),0);tela.alpha_composite(fx,(198,262))
creme=tom(ab(R+'proximas/26.4/assets/minecraft/textures/gui/sprites/widget/loading.png'),.98);sombra=tom(rb,.0)
z=100/ (texto('REALMS',creme).height)
for cor,d in((sombra,8),(creme,0)):
    t=texto('REALMS',cor);t=t.resize((round(t.width*z),100),0);tela.alpha_composite(t,(198+(1040-t.width)//2+d,262+30+d))
sv('realms_title',tela)
def capsula(i,w=60):
    o=i.crop((0,0,w,20));o.paste(i.crop((190,0,200,20)),(w-10,0));return o
for n,i in(('default',rb),('hover',rh),('hover_pressed',rh)):sv('realms_button_borderless_'+n,capsula(i),[10,3,10,3])
sv('navy_blue',flat(tom(ab(J+'block/crying_obsidian.png'),.03),24))
# fundos
sv('bg32',casca.resize((32,32),0));sv('gm/menu/casca',casca);sv('gm/menu/casca_escura',escura)
sv('gm/menu/madeira_lisa',flat(ESC),1);sv('gm/menu/linha_pacote',flat(MED),1)
p=ab(J+'block/nether_portal.png').crop((0,0,16,16)).resize((32,32),0);p.putalpha(255);sv('portalBg',p)
for a,b in(('terra','dirt'),('netherrack','netherrack'),('pedra_do_fim','end_stone')):
    i=ab(J+f'block/{b}.png');sv('gm/menu/'+a,i.crop((0,0,16,16)))
sv('screen_background',flat(FUN,1),0);sv('control',flat(ESC),1);sv('menubackground',flat(ESC),1)
# janelas com vao
esc,luz=moldura.getpixel((8,13)),moldura.getpixel((8,3))
for n in [f'dialog_background_hollow_{k}' for k in(1,2,3,4,5,6,7,8,'4_thin')]+['thin_dialog']:
    v=ab(V+n+'.png');m=json.load(open(V+n+'.json'));w,h=m['base_size'];v=v.resize((w,h),0) if v.size!=(w,h) else v
    a=np.array(v);o=np.array(fatia(moldura,w,h,(4,)*4));lum=a[:,:,:3]@np.array([.3,.59,.11])
    for y in range(5,h-5):
        for x in range(5,w-5):
            if a[y,x,3]<128:o[y,x]=0
            elif lum[y,x]<90:o[y,x]=esc
            elif lum[y,x]>240:o[y,x]=luz
    sv(n,Image.fromarray(o),m['nineslice_size'],(w,h))
g=[moldura.getpixel(q) for q in((2,8),(8,8),(8,13))]
d=Image.new('RGBA',(3,1));[d.putpixel((x,0),q) for x,q in enumerate(g)];sv('dialog_divider',d,**{'ns':json.load(open(V+'dialog_divider.json')).get('nineslice_size',0)})
# faixas lisas: cinza do original -> madeira GM do mesmo nivel
rampa=[tuple(int(x) for x in q) for q in np.unique(np.concatenate([px(casca),px(escura),px(moldura)]),axis=0)]
rl=np.array([q[0]*.3+q[1]*.59+q[2]*.11 for q in rampa])
def madeira(n,lo,hi):
    v=np.array(ab(V+n+'.png'));l=v[:,:,:3]@np.array([.3,.59,.11]);k=l.max()-l.min() or 1;t=lo+(l-l.min())/k*(hi-lo);o=v.copy()
    for y in range(v.shape[0]):
        for x in range(v.shape[1]):o[y,x,:3]=rampa[int(abs(rl-t[y,x]).argmin())][:3]
    return Image.fromarray(o)
for n,lo,hi in(('Banners',18,45),('BannersLight',22,34),('banners_no_border',45,45),('MainBannersHover',18,52),('default_indent',22,110),('packs_border',130,160),
    ('StoreTopBar',45,130),('sidebar_icons/button_panel',22,80),('sidebar_icons/side_drawer_button_hover_focused',45,95),('sidebar_icons/side_drawer_button_selected',45,70)):
    m=json.load(open(V+n+'.json'));sv(n,madeira(n,lo,hi),m.get('nineslice_size',0),m.get('base_size'))
# quadro de madeira com fundo de tronco (mural dos amigos)
mural=ab(R+'proximas/26.2/assets/minecraft/textures/gui/sprites/friends/background.png').crop((4,4,232,60))
sv('gameTipBorder',mural,4)
b=np.array(mural);b[4:-4,4:-4]=0;sv('pause_screen_border',Image.fromarray(b),4)
sv('tooltip_default_background',ab(K+'greyBorder.png'),4)
# carregando
ld=np.array(ab(R+'proximas/26.4/assets/minecraft/textures/gui/sprites/widget/loading.png'))
q=ld.reshape(-1,4);trilho=min(q.tolist(),key=lambda p:sum(p[:3]) if p[3] else 999)
o=np.zeros((8,640,4),np.uint8)
for f in range(10):
    o[2:6,f*64+1:f*64+63]=trilho;x=round(f*(62-16)/9)+1;o[2:4,f*64+x:f*64+x+16]=creme;o[4:6,f*64+x:f*64+x+16]=tom(ab(R+'proximas/26.4/assets/minecraft/textures/gui/sprites/widget/loading.png'),.75)
    o[5,f*64+x:f*64+x+16,:3]=o[4,f*64+x,:3]
sv('loading_bar',Image.fromarray(o),None,(640,8))
v=np.array(ab(V+'loading_spin.png'));v[v[:,:,3]>0,:3]=creme[:3];sv('loading_spin',Image.fromarray(v),None,(70,7))
# salvando: bau GM com a seta subindo e descendo
ch=ab(J+'entity/chest/normal.png');u=ch.width//64
def cr(x,y,w,h):return ch.crop((x*u,y*u,(x+w)*u,(y+h)*u)).transpose(1).resize((w,h),0)
bau=Image.new('RGBA',(14,14));bau.paste(cr(14,33,14,10),(0,4));bau.paste(cr(14,14,14,5),(0,0));tr=cr(1,1,2,4);bau.paste(tr,(6,3))
sv('gm/menu/_bau',bau)
seta=ab(J+'gui/sprites/transferable_list/move_down.png');seta=seta.crop(seta.getbbox());cs=seta.getpixel((seta.width//2,0))
o=Image.new('RGBA',(162,30))
for f in range(9):
    dy=round(2*(1-abs(f-4)/4)*1.5);x=f*18;o.alpha_composite(bau,(x+2,16))
    hx=x+9-seta.width//2;o.paste(cs,(x+7,1+dy,x+11,7+dy));o.alpha_composite(seta,(hx,7+dy))
sv('auto_save',o,None,(162,30))
os.remove(O+'gm/menu/_bau.png');os.remove(O+'gm/menu/_bau.json') if os.path.exists(O+'gm/menu/_bau.json') else 0
# telas
U=H+'/para-a-base/ui/';os.makedirs(U,exist_ok=True)
def ui(n,d):json.dump(d,open(U+n+'_screen.json','w'),indent=2)
T='textures/ui/gm/menu/'
ui('progress',{'namespace':'progress','overworld_loading_background':{'texture':T+'terra'},'nether_loading_background':{'texture':T+'netherrack'},'theend_loading_background':{'texture':T+'pedra_do_fim'},
 'progress_loading_bars':{'color':[1,1,1,1]},
 'simple_popup_dialog_base/dialog_background_hollow_3/control':{'texture':T+'casca_escura','tiled':True}})
ui('pause',{'namespace':'pause','transparent_background':{'texture':T+'casca_escura','tiled':True,'alpha':.9},'non_transparent_background':{'texture':T+'casca_escura','tiled':True}})
ui('resource_packs',{'namespace':'resource_packs','black_image':{'texture':T+'madeira_lisa'},'gray_image':{'texture':T+'linha_pacote'}})
for n,ns in(('ui_common','common'),('ui_template_dialogs','common_dialogs')):
    json.dump({'namespace':ns,'dialog_background_hollow_common':{'$dialog_background_texture|default':T+'casca_escura'},'dialog_background_hollow_common/control':{'tiled':True}},open(U+n+'.json','w'),indent=2)
print('ok')
