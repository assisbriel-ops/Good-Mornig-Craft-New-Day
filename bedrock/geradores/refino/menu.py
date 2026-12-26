"""Tela de carregando, contorno dos botoes do menu e icones de cama (26/12). Roda depois de polimento.py; pode repetir.
uso: python3 menu.py PACOTE CAMAS_DO_JAVA   (CAMAS = assets/minecraft/textures/entity/bed)"""
import sys,os,json
import numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cama_icone import CORES,desenha
P=sys.argv[1].rstrip('/')+'/';J=sys.argv[2].rstrip('/')+'/'
def le(n):
    f=P+f'ui/{n}.json';return json.load(open(f,encoding='utf-8')) if os.path.exists(f) else {}
def sv(n,d):json.dump(d,open(P+f'ui/{n}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
# 1. o miolo dos paineis era 80% opaco: o cenario aparecia por dentro. Agora e cheio, e no aviso de pacotes ele fica na frente do fundo
for n in('ui_common','ui_template_dialogs'):
    d=le(n);d['dialog_background_hollow_common']['$fill_alpha|default']=1.0;sv(n,d)
d=le('progress_screen')
for k in('modal_progress_panel_no_cancel','modal_progress_panel_with_cancel'):d.setdefault(k,{})['$background_fill_alpha|default']=1.0
d['simple_popup_dialog_base/dialog_background_hollow_3/control']['layer']=-1
sv('progress_screen',d)
# casca do miolo mais clara e com listra mais mansa (a media e dela mesma), porque agora cobre tudo
C=P+'textures/ui/gm/menu/casca_escura.png';G=os.path.join(os.path.dirname(os.path.abspath(__file__)),'polimento_base','casca_escura.png')
if not os.path.exists(G):Image.open(C).save(G)
a=np.array(Image.open(G).convert('RGBA')).astype(float);m=a[...,:3].mean((0,1));a[...,:3]=(m+(a[...,:3]-m)*.5)*1.35
Image.fromarray(np.clip(a.round(),0,255).astype('uint8'),'RGBA').save(C)
# 2. contorno preto: nos botoes que abracam o texto ele e o pai do botao, entao fica transparente; nos escuros (Realms) sai
Image.new('RGBA',(5,5),(0,0,0,0)).save(P+'textures/ui/gm/celular/sem_contorno.png')
json.dump({'nineslice_size':1,'base_size':[5,5]},open(P+'textures/ui/gm/celular/sem_contorno.json','w'))
d=le('ui_template_buttons')
for k in('form','width','height'):d[f'new_ui_{k}_fitting_button_panel/border']={'$focus_border_texture':'textures/ui/gm/celular/sem_contorno'}
for b in('dark_text_button','dark_content_button'):
    for e in('default','hover','pressed','locked'):d.setdefault(f'{b}/{e}',{})['$border_visible']=False
for e in('default','hover','pressed','locked'):d.setdefault(f'dark_glyph_button_{e}',{})['$border_visible']=False
sv('ui_template_buttons',d)
d=le('start_screen') or {'namespace':'start'}
d['profile_button_content/gamerpic_offset_wrapper/gamerpic_with_border/border_black']={'color':[.259,.157,.086]}   # casca_escura
sv('start_screen',d)
# 3. camas em pe, da cama da GM, em 16x16 (opcao 3.2, aprovada 26/12)
for c in CORES:
    desenha(Image.open(J+('light_gray' if c=='silver' else c)+'.png'),16).save(P+f'textures/items/bed_{c}.png')
    Image.new('RGBA',(16,16),(0,0,230,255)).save(P+f'textures/items/bed_{c}_mers.tga')
print('menu ok')
