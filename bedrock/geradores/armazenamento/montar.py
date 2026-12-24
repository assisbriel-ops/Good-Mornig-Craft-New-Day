"""Recorta as pinturas da GM (Java 1.21.1) e escreve as telas de armazenamento do Bedrock."""
import json,os
from PIL import Image
R='/home/user/good-mornig-craft-new-day/assets/minecraft/textures/gui/'
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(os.path.dirname(H),'pacote'); TG='textures/ui/gm/'
op=lambda n:Image.open(R+n+'.png').convert('RGBA')
# --- pinturas ---
g=op('container/generic_54')
def bau(linhas):  # mesmo corte que o Java faz
    h=linhas*18+17; o=Image.new('RGBA',(176,h+96)); o.paste(g.crop((0,0,176,h)),(0,0)); o.paste(g.crop((0,126,176,222)),(0,h)); return o
arte={'bau':bau(3),'bau_grande':bau(6),'shulker':op('container/shulker_box').crop((0,0,176,167)),
 'funil':op('container/hopper').crop((0,0,176,133)),'ejetor':op('container/dispenser').crop((0,0,176,166)),
 'fabricador':op('container/crafter').crop((0,0,176,166)),'lugar_desligado':op('sprites/container/crafter/disabled_slot')}
CAM={n:TG+n+'/fundo' for n in arte}; CAM['lugar_desligado']=TG+'fabricador/lugar_desligado'
for n,i in arte.items():
    q=f'{P}/{CAM[n]}.png'; os.makedirs(os.path.dirname(q),exist_ok=True); i.save(q)
# o jogo procura estes dois nomes fixos em textures/ui/ (quem coloca lá é a frente da base)
os.makedirs(H+'/para-a-base',exist_ok=True)
for a,b in(('powered_redstone','redstone_arrow_powered'),('unpowered_redstone','redstone_arrow_unpowered')): op('sprites/container/crafter/'+a).save(f'{H}/para-a-base/{b}.png')

TL={"anchor_from":"top_left","anchor_to":"top_left"}
def poe(): return {"modifications":[{"array_name":"controls","operation":"insert_back","value":[{"gm_inventario@gm.inventario":{}},{"gm_barra@gm.barra":{}}]}]}
some={"ignored":True}

# --- baú, baú grande, barril, baú do fim, shulker ---
c={"namespace":"chest"}
c["chest_grid_item"]={"$background_images":"gm.espacos"}
c["chest_label"]={"offset":[8,-6]}
c["large_chest_panel_top_half/chest_label"]={"offset":[8,-5]}
c["small_chest_panel_top_half/small_chest_grid"]={"offset":[7,5]}
c["large_chest_panel_top_half/large_chest_grid"]={"offset":[7,6]}
for tam,n,h,inv in(("small","bau",167,84),("large","bau_grande",221,138)):
    p=tam+"_chest_panel"; q=p+"/root_panel/chest_panel"
    c[p]={"$gm_pintura|default":CAM[n],"$gm_inventario_pos|default":[7,inv],"$gm_barra_pos|default":[7,inv+58]}
    c[p+"/root_panel"]={"size":[176,h]}
    c[p+"/root_panel/common_panel"]={"$dialog_background":"gm.fundo","$gm_fundo":"$gm_pintura"}
    c[q+"/inventory_panel_bottom_half_with_label"]=some
    c[q+"/hotbar_grid"]=some
    c[q]=poe()
c["shulker_box_panel"]={"$gm_pintura":CAM["shulker"],"$gm_inventario_pos":[7,83],"$gm_barra_pos":[7,141]}

# --- funil, ejetor, liberador, fabricador ---
r={"namespace":"redstone"}
r["gm_item@common.container_item"]={"$background_images":"gm.espacos"}
r["redstone_input_grid"]={**TL,"size":"$gm_tam_grade","offset":"$gm_pos_grade","grid_item_template":"redstone.gm_item"}
r["panel/root_panel/common_panel"]={"$dialog_background":"gm.fundo","$gm_fundo":"$gm_pintura","$close_button_offset":"$gm_pos_fechar","$use_compact_close_button":"$gm_fechar_pequeno"}
q="panel/root_panel/redstone_screen_inventory"
r[q+"/red_bottom_half"]=some; r[q+"/hotbar_grid"]=some; r[q]=poe()
r["hopper_screen"]={"$gm_pintura":CAM["funil"],"$gm_tam_grade":[90,18],"$gm_pos_grade":[43,12],"$gm_inventario_pos":[7,50],"$gm_barra_pos":[7,108],"$gm_pos_fechar":[-20,0],"$gm_fechar_pequeno":True}
for s in("dispenser","dropper"):
    r[s+"_screen"]={"$gm_pintura":CAM["ejetor"],"$gm_tam_grade":[54,54],"$gm_pos_grade":[61,9],"$gm_inventario_pos":[7,83],"$gm_barra_pos":[7,141],"$gm_pos_fechar":[-2,67],"$gm_fechar_pequeno":True}
    r[s+"_label"]={"offset":[0,-4],"color":[1,1,1]}
r["hopper_label"]={"offset":[0,2],"anchor_from":"top_middle","anchor_to":"top_middle"}
r["crafter_label"]={"offset":[32,7]}
k="panel_crafter/root_panel/"
r[k+"common_panel"]={"$dialog_background":"gm.fundo","$gm_fundo":CAM["fabricador"]}
for i in range(9): r[f"{k}disabled_slot_{i}_button"]={"offset":[-54+18*(i%3),-58+18*(i//3)]}
for e in("default","hover","pressed"): r["crafter_disabled_slot/"+e]={"texture":CAM["lugar_desligado"]}
r["crafter_highlight_slot"]={"texture":"textures/ui/highlight_slot"}
r["crafter_enabled_slot_template"]={"$background_images":"gm.espacos"}
r["crafter_input_grid"]={**TL,"size":[54,54],"offset":[61,5]}
r["output_slot_hover_info"]={"offset":[54,-40]}
r["output_slot_hover_info/output_slot_border"]={"visible":False}
q=k+"redstone_screen_inventory"
r[q+"/redstone_wire_line"]={"size":[16,16],"offset":[97,35]}
r[q+"/red_bottom_half"]=some; r[q+"/hotbar_grid"]=some
r[q]=poe(); r["panel_crafter"]={"$gm_inventario_pos":[7,83],"$gm_barra_pos":[7,141]}
for f,d in(("chest_screen",c),("redstone_screen",r)): json.dump(d,open(f"{P}/ui/{f}.json","w"),indent=2,ensure_ascii=False)
