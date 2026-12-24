"""Pinta o HUD do Bedrock com a arte da GM. uso: python3 montar.py <repo da GM> <bedrock-samples/resource_pack>
Saída em para-a-base/ (copiar por cima de pacote/)."""
import json,os,sys
from PIL import Image
R,V=sys.argv[1:3]
O=os.path.dirname(os.path.abspath(__file__))+'/para-a-base/'
T=R+'/assets/minecraft/textures/';H=T+'gui/sprites/hud/';C=H+'heart/';B=T+'gui/sprites/boss_bar/'
P2=R+'/proximas/1.21.2/assets/minecraft/textures/gui/sprites/hud/';P6=R+'/proximas/1.21.6/assets/minecraft/textures/gui/sprites/hud/'
os.makedirs(O+'textures/ui',exist_ok=True);os.makedirs(O+'textures/gui',exist_ok=True);os.makedirs(O+'textures/misc',exist_ok=True)
ab=lambda p:Image.open(p).convert('RGBA')
S={}
def ui(n,im,fatia=None):
    S[n]=im;im.save(O+f'textures/ui/{n}.png')
    if fatia:json.dump({'nineslice_size':fatia,'base_size':list(im.size)},open(O+f'textures/ui/{n}.json','w'),indent=2)
def pedaco(im,box,tam,pos=(0,0)):
    o=Image.new('RGBA',tam);o.paste(im.crop(box),pos);return o
def clarear(im,k=.45):
    # o piscar da comida: mesma passagem "cheio -> piscando" do coração da GM, rumo ao branco
    o=im.copy();q=o.load()
    for y in range(o.height):
        for x in range(o.width):
            r,g,b,a=q[x,y]
            if a:q[x,y]=tuple(round(c+(255-c)*k) for c in (r,g,b))+(a,)
    return o
# corações
for b,j in dict(heart='full',heart_half='half',heart_flash='full_blinking',heart_flash_half='half_blinking',heart_background='container',heart_blink='container_blinking',
    absorption_heart='absorbing_full',absorption_heart_half='absorbing_half',poison_heart='poisoned_full',poison_heart_half='poisoned_half',poison_heart_flash='poisoned_full_blinking',
    poison_heart_flash_half='poisoned_half_blinking',wither_heart='withered_full',wither_heart_half='withered_half',wither_heart_flash='withered_full_blinking',wither_heart_flash_half='withered_half_blinking',
    freeze_heart='frozen_full',freeze_heart_half='frozen_half',freeze_heart_flash='frozen_full_blinking',freeze_heart_flash_half='frozen_half_blinking').items():ui(b,ab(C+j+'.png'))
cheio=ab(C+'container.png');cheio.alpha_composite(S['heart']);ui('heart_new',cheio)
# montaria: no jogo ela enche da direita para a esquerda, então a metade é a da direita
m=ab(C+'vehicle_full.png');mh=ab(C+'vehicle_half.png').transpose(0)
d=m.copy();q=d.load();k=mh.load()
for y in range(9):
    for x in range(9):
        if not k[x,y][3]:q[x,y]=(0,0,0,0)
ui('horse_heart',m);ui('horse_heart_half',d);ui('horse_heart_flash',clarear(m));ui('horse_heart_flash_half',clarear(d))
# fome
e=ab(H+'food_empty.png');ui('hunger_background',e);ui('hunger_effect_background',ab(H+'food_empty_hunger.png'))
br=e.copy();q=br.load();a=e.load()
for y in range(9):
    for x in range(9):
        if not a[x,y][3] and any(0<=x+i<9 and 0<=y+j<9 and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):q[x,y]=(255,255,255,255)
ui('hunger_blink',br)
for t in('full','half'):
    f=ab(H+f'food_{t}.png');g=ab(H+f'food_{t}_hunger.png')
    ui('hunger_'+t,f);ui('hunger_flash_'+t,clarear(f));ui('hunger_effect_'+t,g);ui('hunger_effect_flash_'+t,clarear(g))
# armadura e bolhas
for t in('empty','half','full'):ui('armor_'+t,ab(H+f'armor_{t}.png'))
ui('bubble',ab(H+'air.png'));ui('bubble_pop',ab(H+'air_bursting.png'));ui('bubble_empty',ab(P2+'air_empty.png'))
# barra de itens
h=ab(H+'hotbar.png')
ui('hotbar_start_cap',h.crop((0,0,1,22)));ui('hotbar_end_cap',h.crop((181,0,182,22)))
for i in range(9):ui(f'hotbar_{i}',h.crop((1+20*i,0,21+20*i,22)))
ui('selected_hotbar_slot',pedaco(ab(H+'hotbar_selection.png'),(0,0,24,23),(24,24)))
# experiência, salto, investida, localizador
ui('experiencebarempty',ab(H+'experience_bar_background.png'),[1,0,1,0]);ui('experiencebarfull',ab(H+'experience_bar_progress.png'),[1,0,1,0])
ui('experiencenub',Image.new('RGBA',(11,5)))
ui('horse_jump_empty',ab(H+'jump_bar_background.png'));ui('horse_jump_full',ab(H+'jump_bar_progress.png'));ui('dash_cooldown',ab(H+'jump_bar_cooldown.png'))
ui('locator_bg',ab(P6+'locator_bar_background.png'),[1,0,1,0])
for n in('up','down'):
    f=ab(P6+f'locator_bar_arrow_{n}.png').crop((0,0,7,5));y=f.getbbox()[1];ui('locator_arrow_'+n,f.crop((0,min(y,1),7,min(y,1)+4)))
for i,t in enumerate((7,7,5,3)):
    f=ab(P6+f'locator_bar_dot/default_{i}.png');c={7:1,5:2,3:3}[t];ui(f'locator_bar_dot_{i}',f.crop((c,c,c+t,c+t)))
# chefe: o jogo pinta por cima com a cor do chefe, por isso vai a versão branca, clareada até o branco
f=ab(B+'white_progress.png');mx=max(max(p[:3]) for p in f.get_flattened_data() if p[3])
ui('filled_progress_bar',Image.merge('RGBA',[c.point(lambda v:min(255,round(v*255/mx))) for c in f.split()[:3]]+[f.getchannel('A')]),[1,0,1,0])
ui('empty_progress_bar',ab(B+'white_background.png'),[1,0,1,0])
# luneta e abóbora
ui('spyglass_scope',ab(T+'misc/spyglass_scope.png'));ab(T+'misc/pumpkinblur.png').save(O+'textures/misc/pumpkinblur.png')
# folha antiga: a mira mora aqui; o resto vai junto para o caso de o jogo ainda ler daqui
ic=ab(V+'/textures/gui/icons.png')
def cola(n,x,y):
    im=S[n] if isinstance(n,str) else n
    ic.paste(im,(x,y))
cola(pedaco(ab(H+'crosshair.png'),(0,0,15,15),(16,16)),0,0)
hb=['heart_background','heart_blink']
for y0 in(0,45):
    for x,n in zip((16,25,34,43),hb*2):cola(n,x,y0)
    for x,n in zip(range(52,178,9),['heart','heart_half','heart_flash','heart_flash_half','poison_heart','poison_heart_half','poison_heart_flash','poison_heart_flash_half','wither_heart','wither_heart_half','wither_heart_flash','wither_heart_flash_half','absorption_heart','absorption_heart_half']):cola(n,x,y0)
for x,n in zip((16,25,34),('armor_empty','armor_half','armor_full')):cola(n,x,9)
for x,n in zip(range(88,124,9),('horse_heart','horse_heart_half','horse_heart_flash','horse_heart_flash_half')):cola(n,x,9)
cola('bubble',16,18);cola('bubble_pop',25,18)
for x,n in zip((16,25,34,43),['hunger_background','hunger_blink']*2):cola(n,x,27)
for x,n in zip(range(52,124,9),('hunger_full','hunger_half','hunger_flash_full','hunger_flash_half','hunger_effect_full','hunger_effect_half','hunger_effect_flash_full','hunger_effect_flash_half')):cola(n,x,27)
cola('hunger_effect_background',133,27)
cola('experiencebarempty',0,64);cola('experiencebarfull',0,69);cola('horse_jump_empty',0,84);cola('horse_jump_full',0,89)
ic.save(O+'textures/gui/icons.png')
# conferência de tamanho com o original
for n,im in S.items():
    v=Image.open(V+f'/textures/ui/{n}.png').size
    if v!=im.size:print('tamanho diferente',n,v,'->',im.size)
print(len(S),'texturas')
