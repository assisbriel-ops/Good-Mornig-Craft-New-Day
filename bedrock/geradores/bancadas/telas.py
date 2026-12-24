import json
U='/mnt/project-files/interface-bedrock/pacote/ui/'
F=json.load(open(U+'furnace_screen.json'))
TL={"anchor_from":"top_left","anchor_to":"top_left"}
IG={"ignored":True}
def pos(x,y,**k):return {**TL,"offset":[x,y],**k}
def T(t):return 'textures/ui/gm/'+t
def fundo(t):return {"$dialog_background":"gm.fundo","$gm_fundo":T(t+'/fundo')}
CHEIO=pos(0,0,size=[176,166])
def sv(n,ns,d):open(U+n+'_screen.json','w').write(json.dumps({"namespace":ns,**d},indent=2,ensure_ascii=False)+'\n')
def inv(p,extra=(),ivar={},bvar={}):
    return {p+'/inventory_panel_bottom_half_with_label':IG,p+'/hotbar_grid':IG,
     p:{"modifications":[{"array_name":"controls","operation":"insert_back","value":[*extra,{"gm_inventario@gm.inventario":ivar},{"gm_barra@gm.barra":bvar}]}]}}
ESP={"$background_images":"gm.espacos"}

# rebolo
sv('grindstone','grindstone',{
 "grindstone_panel/root_panel/common_panel":fundo('rebolo'),
 **inv("grindstone_panel/root_panel/grindstone_screen_inventory"),
 "title_label":IG,"arrow_icon":IG,
 "cross_out_icon":{"texture":T('rebolo/erro'),"size":[28,21]},
 "top_half_panel":CHEIO,
 "top_half_panel/grindstone_slots_panel":{"offset":[0,0]},
 "grindstone_slots_panel":{"size":[176,166]},
 "grindstone_slots_panel/grindstone_middle_panel":pos(48,17),
 "grindstone_slots_panel/yields":pos(92,31,size=[28,21]),
 "grindstone_slots_panel/result_item_slot":pos(128,33),
 "grindstone_item_slot/container_item":ESP})

# ferraria
q='smithing_table_panel/root_panel/'
sv('smithing_table_2','smithing_table_2',{
 q+'common_panel':fundo('ferraria'),**inv(q+'smithing_table_screen_inventory'),
 "top_half_panel":CHEIO,"icon_and_text_panel":IG,"arrow_icon":IG,
 "cross_out_icon_image":{"texture":T('ferraria/erro'),"size":[28,21]},
 "recipe_panel":pos(7,47,size=[162,18]),
 "recipe_grid":{"size":[162,18]},
 "smithing_table_item_slot/container_item":ESP,
 "result_item_preview_inner":{"offset":[-1,-4]},
 "smithing_input_image_templates":{"texture":T('ferraria/moldes')},
 "smithing_input_image_armors":{"texture":T('ferraria/armaduras')},
 "smithing_input_image_armors_and_tools":{"texture":T('ferraria/pecas')},
 "smithing_material_image_all":{"texture":T('ferraria/materiais')},
 "smithing_material_image_ingot":{"texture":T('ferraria/lingote')}})

# tear e cortador: a lista de opcoes entra no meio da pintura, como no Java
def opcoes(t,larg,bind):
    esc=' or '.join(f"(#gm_estado = 'textures/ui/{x}')" for x in('cell_image_invert','cell_image_selected','cell_image_darkgrey','recipe_book_touch_cell_selected','recipe_book_dark_button_pressed'))
    return {
     "gm_botao_rolagem":{"type":"panel","controls":[{"botao":{"type":"image","texture":T(t+'/rolagem'),"size":[12,15],"layer":4}}]},
     "gm_opcao":{"type":"panel","controls":[
       {"normal":{"type":"image","texture":T(t+'/opcao'),"layer":1}},
       {"escolhida":{"type":"image","texture":T(t+'/opcao_escolhida'),"layer":2,"visible":False,"bindings":[
         {"binding_name":bind,"binding_name_override":"#gm_estado","binding_type":"collection","binding_collection_name":"$collection_name","binding_condition":"always"},
         {"binding_type":"view","source_property_name":f"({esc})","target_property_name":"#visible"}]}}]},
     "highlight_slot_panel/highlight":{"texture":T(t+'/opcao_mouse'),"size":["100%","100%"],"alpha":1.0},
     "highlight_slot_panel/white_border":IG,
     "scroll_grid_panel":{"size":["100%","100%c"]},
     "scroll_panel":{"$scroll_background_image_control":"gm.vazio","$show_background":False,
       "$scroll_track_image_control":"gm.vazio","$scroll_box_mouse_image_control":f"{t_ns[t]}.gm_botao_rolagem","$scroll_box_touch_image_control":f"{t_ns[t]}.gm_botao_rolagem",
       "$scroll_bar_left_padding_size":[2,0],"$scroll_size":[12,"100%"],"$scroll_size_touch":[12,"100%"],"$scroll_box_size":["100%","100%"],
       "$scroll_view_port_size":["100%","100%"],"$scroll_view_port_offset":[0,0],
       "$scrolling_pane_size_touch":["100%","100%"],"$scroll_view_port_size_touch":[larg,"100%"],"$scroll_view_port_offset_touch":[0,0]}}
t_ns=dict(tear='loom',cortador='stonecutter')
sv('loom','loom',{
 "right_panel/common_panel":fundo('tear'),
 **inv("right_panel/loom_screen_inventory",[{"gm_padroes@loom.scroll_panel":{**pos(60,13,size=[71,56]),"layer":3}}]),
 "loom_label":IG,
 "screen_stack_panel/pattern_book_panel":IG,"screen_stack_panel/center_fold":IG,
 **opcoes('tear',57,"#pattern_cell_background_texture"),
 "pattern_button":{"size":[14,14],"$background_images|default":"loom.gm_opcao"},
 "banner_pattern":{"size":[5,10]},
 "top_half_panel":CHEIO,
 "top_half_stack_panel":{"type":"panel","size":[176,166],"controls":[
  {"input_item_slot@loom.input_item_slot":pos(12,25)},{"dye_item_slot@loom.dye_item_slot":pos(32,25)},
  {"material_item_slot@loom.material_item_slot":pos(22,44)},{"result_item_slot@loom.result_item_slot":pos(142,56)},
  {"result_banner_renderer@loom.result_banner_renderer":pos(141,8,layer=2)}]},
 "input_item_slot":ESP,"dye_item_slot":ESP,"material_item_slot":ESP,"result_item_slot":ESP,
 "banner_empty_image":{"texture":T('tear/estandarte')},"dye_empty_image":{"texture":T('tear/tinta')},"pattern_item_empty_image":{"texture":T('tear/molde')}})
sv('stonecutter','stonecutter',{
 "right_panel/common_panel":fundo('cortador'),
 **inv("right_panel/stonecutter_screen_inventory",[{"gm_cortes@stonecutter.scroll_panel":{**pos(52,15,size=[79,54]),"layer":3}}]),
 "stonecutter_label":IG,
 "screen_stack_panel/stone_book_panel":IG,"screen_stack_panel/center_fold":IG,
 **opcoes('cortador',65,"#stone_cell_background_texture"),
 "stone_button":{"size":[16,18],"$background_images|default":"stonecutter.gm_opcao"},
 "item_panel":{"$item_renderer_panel_size|default":[16,18]},
 "top_half_panel":CHEIO,
 "top_half_stack_panel":{"type":"panel","size":[176,166],"controls":[
  {"input_item_slot@stonecutter.input_item_slot":pos(19,32)},{"result_item_slot@stonecutter.result_item_slot":pos(138,28)}]},
 "input_item_slot":ESP,"result_item_slot":ESP})

# cartografia
q='cartography_panel/root_panel'
mapas=dict(none_map='vazio',copy_map='copiar',rename_map='mapa',map='mapa',locator_map='mapa',zoom_map='ampliar',lock_map='travar')
sv('cartography','cartography',{
 q:{"size":[176,190],"max_size":[176,190]},q+'/common_panel':fundo('cartografia'),
 **inv(q+'/cartography_screen_inventory',(),{"$gm_inventario_pos":[7,107]},{"$gm_barra_pos":[7,165]}),
 "arrow_icon":IG,"plus_sign_icon":IG,
 **{f"map_image_panel/{k}":{"$map_texture":T('cartografia/'+v)} for k,v in mapas.items()},
 "cartography_item_slot/container_item":ESP,
 "gm_campo":{"type":"panel"},
 "text_edit_control":{"$text_background_default":"cartography.gm_campo","$text_background_hover":"cartography.gm_campo"},
 "top_half_panel":{"type":"panel",**pos(0,0,size=[176,190]),"controls":[
  {"gm_nome":{"type":"label","text":"map.name","color":"$title_text_color",**pos(10,13),"size":[70,10]}},
  {"text_edit_control@cartography.text_edit_control":pos(82,10,size=[81,14])},
  {"output_description_label@cartography.output_description_label":pos(34,27,size=[132,10])},
  {"input_item_slot_panel":{"type":"panel",**pos(0,24,size=[176,166]),"controls":[
   {"input_slots@cartography.input_slots":pos(14,14)},
   {"map_image_panel@cartography.map_image_panel":pos(67,13)},
   {"result_item_slot@cartography.cartography_item_slot":{**pos(144,38),
     "$item_collection_name":"cartography_result_items","$button_ref":"cartography.cartography_output_slot_button",
     "$focus_id_binding_type":"none","$focus_id":"cartography_result","$focus_override_left_binding_type":"none","$focus_override_left":"cartography_additional"}}]}}]},
 "input_slots":{"type":"panel","size":[18,55]},
 "input_slots/input_item_slot":{"offset":[0,0]},"input_slots/additional_item_slot":{"offset":[0,0]},"input_slots/plus_centerer":IG})

# inventario e bancada (mesma tela no Bedrock)
LV={k:v for k,v in F.items() if k in('filter_toggle','scroll_panel') or k.startswith('tab_content/')}
fl={k:(v.replace('livro/filtro_','livro/filtro_bancada_') if isinstance(v,str) else v) for k,v in LV['filter_toggle'].items()}
abas={k:v for k,v in F['top_tab'].items() if k!='variables'}
GR={"$button_ref":"crafting.inventory_container_slot_button","layer":2}
sv('inventory','crafting',{
 "crafting_screen":{"$gm_inv_fundo":T('bancada/fundo')},"inventory_screen":{"$gm_inv_fundo":T('inventario/fundo')},
 "player_inventory/common_panel":{"$gm_inv_fundo|default":T('inventario/fundo'),"$dialog_background":"gm.fundo","$gm_fundo":"$gm_inv_fundo"},
 "player_inventory/inventory_panel_bottom_half":IG,"player_inventory/hotbar_grid":IG,
 "gm_espacos":{"type":"panel","$cell_images_binding_condition|default":"visible","controls":[
   {"cell_red@crafting.cell_image_red":{}},{"cell_selected@crafting.cell_image_selected":{}}],
   "bindings":[{"binding_name":"#container_item_background","binding_type":"collection","binding_collection_name":"$item_collection_name","binding_condition":"$cell_images_binding_condition"}]},
 "gm_espacos_receita@crafting.gm_espacos":{"$cell_images_binding_condition":"always"},
 "gm_item_inventario@common.grid_item_for_inventory":{"$background_images":"crafting.gm_espacos"},
 "gm_item_barra@common.grid_item_for_hotbar":{"$background_images":"crafting.gm_espacos"},
 "player_inventory":{"modifications":[{"array_name":"controls","operation":"insert_back","value":[
   {"gm_inventario@gm.inventario":{**GR,"grid_item_template":"crafting.gm_item_inventario"}},{"gm_barra@gm.barra":{**GR,"grid_item_template":"crafting.gm_item_barra"}}]}]},
 "crafting_label":IG,"crafting_arrow":IG,"crafting_arrow_large":IG,
 "crafting_input_grid_item":{"$background_images":"crafting.gm_espacos_receita"},
 "output_grid_3x3/work_bench_output":{"$background_images":"crafting.gm_espacos_receita"},
 "output_grid_2x2/work_bench_output":{"$background_images":"crafting.gm_espacos_receita"},
 # inventario
 "survival_panel_top_half/crafting_panel":pos(88,0),
 "crafting_panel_2x2/crafting_grid_2x2":pos(9,17,size=[36,36]),
 "crafting_grid_2x2_with_label/crafting_grid_2x2":{"offset":[0,0]},
 "crafting_panel_2x2/survival_crafting_output_grid":{"offset":[65,27]},
 "crafting_panel_2x2/crafting_table":pos(47,28),
 "player_armor_panel/player_bg":{"texture":T('inventario/vazio'),"offset":[23,6]},
 "player_armor_panel/player_preview_border":{"visible":False},
 "player_armor_panel/offhand_grid":{"offset":[76,61]},
 **{f"player_armor_panel/armor_grid/{k}":ESP for k in('head_grid_item','chest_grid_item','legs_grid_item','feet_grid_item')},
 "player_armor_panel/offhand_grid/offhand_grid_item":ESP,
 **{k:{"texture":T('inventario/'+v)} for k,v in dict(armor_overlay_helmet='elmo',armor_overlay_chest='peitoral',armor_overlay_legs='calca',armor_image_feet='botas',armor_overlay_shield='escudo').items()},
 # bancada
 "crafting_panel_top_half/crafting_panel":{"offset":[0,0]},
 "work_bench_panel_3x3/inventory_label":IG,
 "work_bench_panel_3x3/crafting_grid_3x3_with_label_0":pos(29,16,size=[54,54]),
 "crafting_grid_3x3_with_label/crafting_grid_3x3":{"offset":[0,0]},
 "work_bench_panel_3x3/work_bench_output_grid":{"offset":[119,30]},
 # livro
 "recipe_book/bg":{"$dialog_background":"gm.fundo","$gm_fundo":T('livro/pagina')},
 "top_tab":F['top_tab'],"construction_tab":abas,"filter_toggle":fl,
 **{k:v for k,v in LV.items() if k!='filter_toggle'}})
