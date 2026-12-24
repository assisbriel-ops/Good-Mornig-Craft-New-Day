"""Monta efeitos e avisos da GM para o Bedrock. Rodar da raiz do repo da GM."""
import os,json,shutil,numpy as np
from PIL import Image,ImageFilter
R='/mnt/project-files/interface-bedrock/pacote/'; U=R+'textures/ui/'; G='assets/minecraft/textures/'; X='proximas/'
E=U+'gm/efeitos/'; A=U+'gm/avisos/'
for d in(E,A):os.makedirs(d,exist_ok=True)
op=lambda p:Image.open(p).convert('RGBA')
arr=lambda p:np.array(op(p)).astype(float)
sv=lambda a,p:Image.fromarray(np.clip(np.rint(a),0,255).astype('uint8'),'RGBA').save(p)
def ns(p,s,b):json.dump({'nineslice_size':s,'base_size':b},open(p,'w'),indent=2)
# icones: nome do Bedrock = nome do Java + _effect (heroi muda de nome)
for n in('absorption bad_omen blindness conduit_power darkness fire_resistance haste health_boost hunger infested invisibility jump_boost levitation mining_fatigue nausea night_vision oozing poison raid_omen regeneration resistance slow_falling slowness speed strength trial_omen water_breathing weakness weaving wind_charged wither').split():
    op(G+f'mob_effect/{n}.png').save(U+n+'_effect.png')
op(G+'mob_effect/hero_of_the_village.png').save(U+'village_hero_effect.png')
op(X+'26.4/'+G+'mob_effect/freezing.png').save(U+'freezing_effect.png')
# provisorio: concha do nautilo (item GM) centrada em 18x18
c=Image.new('RGBA',(18,18));c.paste(op(G+'item/nautilus_shell.png'),(1,1));c.save(U+'breath_of_the_nautilus_effect.png')
# fundos na tela de jogo
op(G+'gui/sprites/hud/effect_background.png').save(U+'hud_mob_effect_background.png')
op(G+'gui/sprites/hud/effect_background_ambient.png').save(U+'hud_mob_ambient_effect_background.png')
# faixas da lista
I=X+'1.21.11/'+G+'gui/sprites/container/inventory/effect_background'
for s,d in(('','faixa'),('_ambient','faixa_ambiente')):
    op(I+s+'.png').save(E+d+'.png');ns(E+d+'.json',[28,4,3,4],[32,32])
# painel: papel do livro de receitas (dobras + grao) nas cores do papel do inventario
pg=arr(G+'gui/recipe_book.png')[12:132,24:130,:3]; inv=arr(G+'gui/container/inventory.png')[4:16,118:170,:3]
W,H=512,288
low=Image.fromarray(pg.astype('uint8')).filter(ImageFilter.GaussianBlur(2))
g=pg-np.array(low).astype(float)
rng=np.random.default_rng(7);f=g.reshape(-1,3);t=f[rng.integers(0,len(f),(H,W))]*.8  # grao do proprio papel, sem repetir dobras
b=np.array(low.resize((W,H),Image.BICUBIC)).astype(float)
b=(b-b.mean((0,1)))*.8+inv.mean((0,1))+t
yy,xx=np.mgrid[:H,:W];d=np.minimum.reduce([xx,yy,W-1-xx,H-1-yy])
b*=np.where(d<1,.72,np.where(d<3,.86,1-.10*np.exp(-(d-3)/10)))[...,None]
al=np.full((H,W),255.);
for y,x in((0,0),(0,1),(1,0)):
    for q in((y,x),(y,W-1-x),(H-1-y,x),(H-1-y,W-1-x)):al[q]=0
p=np.dstack([b,al]);sv(p,E+'painel.png');ns(E+'painel.json',[4,4,4,4],[W,H])
a=np.dstack([b[40:65,200:225].copy(),np.full((25,25),255.)])
yy,xx=np.mgrid[:25,:25];d=np.minimum.reduce([yy,24-yy,24-xx]);a[...,:3]*=np.where(d<1,.72,np.where(d<3,.86,1))[...,None]
for q in((0,24),(0,23),(1,24),(24,24),(24,23),(23,24)):a[q][3]=0
sv(a,E+'aba.png')
# avisos
w=arr(G+'gui/sprites/toast/advancement.png');w[1:31,2:31]=w[1:31,2+48:31+48];sv(w,A+'conquista.png');ns(A+'conquista.json',[4,4,4,4],[160,32])
r=arr(G+'gui/sprites/toast/recipe.png')
yy,xx=np.mgrid[:32,:160];rr=np.hypot(xx-15.5,yy-15.5);m=(rr<13)&(r[...,:3].sum(2)<570);an=(rr>12.8)&(rr<15)&(yy>2)&(yy<29)
r[m,:3]*=r[an,:3].mean(0)/r[rr<11,:3].mean(0);sv(r,A+'receita.png');ns(A+'receita.json',[4,4,4,4],[160,32])
yy,xx=np.mgrid[:24,:24];c=np.zeros((24,24,4));c[np.hypot(xx-11.5,yy-11.5)<11.9,3]=255*.18;sv(c,A+'circulo.png')
shutil.copy(G+'gui/sprites/toast/system.png',U+'greyBorder.png');ns(U+'greyBorder.json',4,[160,32])
b=op(G+'item/book.png').resize((32,32),0);b.save(U+'achievements_pause_menu_icon.png')
# telas
eff={"namespace":"mob_effect",
"effect_background/default_background":{"texture":"textures/ui/gm/efeitos/faixa"},
"effect_background/ambient_background":{"texture":"textures/ui/gm/efeitos/faixa_ambiente"},
"main_background":{"texture":"textures/ui/gm/efeitos/painel"},
"button_background":{"texture":"textures/ui/gm/efeitos/aba"},
"effect_name":{"offset":[34,6]},
"effect_timer":{"offset":[34,-6],"color":[.93,.88,.80]},
"effect_icon":{"size":[18,18],"offset":[-105,0]},
"mob_effect_grid_item":{"size":[240,32]}}
creme=[.93,.88,.80];esc=[.29,.20,.14]
def rec(p,lab):return {p+"":{"texture":"textures/ui/gm/avisos/receita"},
 p+"/input_panel/label_panel/"+lab:{"color":esc}}
to={"namespace":"toast_screen",
"popup":{"modifications":[{"array_name":"controls","operation":"insert_after","control_name":"background","value":[{"gm_madeira":{"type":"image","texture":"textures/ui/gm/avisos/conquista","size":["100%","100%"],"layer":1,"anims":"$alpha_anims","bindings":[{"binding_name":"#is_achievement","binding_name_override":"#visible"}]}}]}]},
"text_stack_panel/subtitle/subtext_offset/subtext":{"color":creme},
"recipe_unlocked_icon/item_renderer":{"layer":2,"controls":[{"gm_circulo":{"type":"image","texture":"textures/ui/gm/avisos/circulo","size":[24,24],"layer":-1}}]},
**rec("recipe_unlocked_popup","panel/label_panel/label"),
"recipe_unlocked_popup/input_panel/label_panel/panel/label_panel/title":{"color":[.45,.34,.25]},
**rec("recipe_unlocked_pocket_popup","label_panel/label")}
json.dump(eff,open(R+'ui/mob_effect_screen.json','w'),indent=2);json.dump(to,open(R+'ui/toast_screen.json','w'),indent=2)
