"""Escreve ui/*_pocket.json (so o que muda) em para-a-base/ e juntar/ui/. Cada tela do celular = papel do inventario a esquerda + material da bancada a direita."""
import json,os
AQUI=os.path.dirname(os.path.abspath(__file__));U=AQUI+'/para-a-base/ui/';J=AQUI+'/juntar/ui/'
os.makedirs(U,exist_ok=True);os.makedirs(J,exist_ok=True)
T='textures/ui/gm/celular/';P='pocket_containers.'
def sv(arq,ns,d,onde=U):json.dump({'namespace':ns,**d},open(onde+arq+'.json','w'),indent=2,ensure_ascii=False)
def add(*v,op='insert_front',**k):return {'modifications':[{'array_name':'controls','operation':op,**k,'value':list(v)}]}
def dois(a,b):return {'modifications':a['modifications']+b['modifications']}
def img(t,w,h,x=0,y=0,f='center',l=1,**k):return {'type':'image','texture':T+t,'size':[w,h],'anchor_from':f,'anchor_to':f,'offset':[x,y],'layer':l,**k}
def fundo(m):return {'$dialog_background':P+'gm_painel','$gm_chao':T+'chao_'+m}
FORA={'ignored':True}
SEMFUNDO={'$scroll_background_image_control':'pocket_containers.gm_nada'}
CHEIO=['100%','100%']
def ancora(f,x=0,y=0,**k):return {'anchor_from':f,'anchor_to':f,'offset':[x,y],**k}
def rotulo(t,**k):return {'type':'label','text':t,'color':'$title_text_color','layer':2,**k}

# ---------- pecas de todas as telas e os baus (pocket_containers)
sv('pocket_containers','pocket_containers',{
 'gm_painel':{'type':'panel','$gm_chao|default':T+'chao_papel','controls':[
   {'gm_chao':{'type':'image','texture':'$gm_chao','tiled':True,'size':CHEIO,'layer':-1}},
   {'gm_degrade':{'type':'image','texture':T+'degrade','size':CHEIO,'layer':0}},
   {'gm_borda':{'type':'image','texture':T+'borda','size':CHEIO,'layer':0}}]},
 'gm_nada':{'type':'panel'},
 # lugar com desenho proprio: aparece sempre, e a selecao do jogo continua por cima
 'gm_lugar':{'type':'panel','$gm_lugar|default':T+'lugar_redondo','controls':[
   {'gm_desenho':{'type':'image','texture':'$gm_lugar','layer':0}},{'gm_escolha@gm.espacos':{'layer':1}}]},
 'gm_furo@pocket_containers.gm_lugar':{'$gm_lugar':T+'lugar_furo'},
 'gm_redondo@pocket_containers.gm_lugar':{},
 'gm_redondo_grande@pocket_containers.gm_lugar':{'$gm_lugar':T+'lugar_redondo_grande'},
 'gm_item@common.pocket_ui_container_item':{'$gm_fundo_lugar|default':'common.cell_image_panel','$background_images':'$gm_fundo_lugar'},
 'inventory_grid':{'grid_item_template':'pocket_containers.gm_item'},
 'inventory_panel':{'$gm_tam|default':['100% - 12px','95%'],'size':'$gm_tam',**add({'gm_enfeite@$gm_enfeite':{'layer':1}})},
 'inventory_panel/scrolling_panel':SEMFUNDO,
 'half_screen':{'$gm_lado|default':T+'chao_papel','$gm_enfeite|default':'pocket_containers.gm_nada','$gm_fundo_lugar|default':'common.cell_image_panel',
   **add({'gm_lado@pocket_containers.gm_painel':{'$gm_chao':'$gm_lado'}})},
 'panel/bg':FORA,
 'panel':{**add({'gm_tudo@pocket_containers.gm_painel':{'layer':-3,'$gm_chao':'$gm_lado_inventario'}}),'$gm_tam_bau|default':['100% - 12px','95%'],'$gm_lado_bau|default':T+'chao_papel','$gm_lado_inventario|default':T+'chao_papel','$gm_enfeite_bau|default':'pocket_containers.gm_nada','$gm_lugar_bau|default':'common.cell_image_panel'},
 'panel/inventory':{'$gm_lado':'$gm_lado_inventario'},
 'panel/container':{'$gm_lado':'$gm_lado_bau','$gm_enfeite':'$gm_enfeite_bau','$gm_fundo_lugar':'$gm_lugar_bau','$gm_tam':'$gm_tam_bau'},
 'header_panel/header_background':{'layer':2},'header_panel/title_label':{'layer':3},
 'shulker_box_panel':{'$gm_lado_bau':T+'chao_fim','$gm_lado_inventario':T+'chao_fim','$gm_lugar_bau':'pocket_containers.gm_furo'},
 'gm_funil':{'type':'panel','size':CHEIO,'controls':[{'gm_f':img('funil',152,54,-6,-8,'top_left',0)}]},
 'hopper_panel':{'$gm_lado_bau':T+'chao_papel','$gm_enfeite_bau':'pocket_containers.gm_funil'},
 'gm_disco':{'type':'panel','size':CHEIO,'$gm_disco_x|default':0,'controls':[{'gm_d':img('ejetor',132,132,0,0,'center',0)}]},
 **{k:{'$gm_lado_bau':T+'chao_papel','$gm_enfeite_bau':'pocket_containers.gm_disco','variables':[{'requires':'$touch','$gm_tam_bau':[84,86]},{'requires':'(not $touch)','$gm_tam_bau':[96,86]}]} for k in('dispenser_panel','dropper_panel')},
 'inventory_scroll_shadow/top_shadow':{'visible':False},'inventory_scroll_shadow/top_overlay':{'visible':False}})

# ---------- fornalha, defumador e alto-forno
F='furnace_content/'
sv('furnace_screen_pocket','furnace_pocket',{
 'inventory_half_screen/bg':{'visible':False},
 'inventory_half_screen':add({'gm_livro@pocket_containers.gm_painel':{'$gm_chao':T+'chao_pagina','bindings':[{'binding_type':'global','binding_name':'(not #is_left_tab_inventory)','binding_name_override':'#visible'}]}},
   {'gm_papel@pocket_containers.gm_painel':{'$gm_chao':T+'chao_chapa','bindings':[{'binding_type':'global','binding_name':'#is_left_tab_inventory','binding_name_override':'#visible'}]}}),
 'furnace_half_screen/bg':{'visible':False},
 'furnace_half_screen':add({'gm_chapa@pocket_containers.gm_painel':{'$gm_chao':T+'chao_chapa'}}),
 F+'flame_empty':{'texture':'$gm_forno_fogo','$gm_forno_fogo|default':'textures/ui/gm/fornalha/fogo','size':[14,14],'color':[.25,.24,.24],'alpha':.45},
 F+'flame_full':{'texture':'$gm_forno_fogo','$gm_forno_fogo|default':'textures/ui/gm/fornalha/fogo','size':[14,14]},
 F+'empty_arrow':{'texture':'$gm_forno_seta','$gm_forno_seta|default':'textures/ui/gm/fornalha/seta','size':[24,17],'color':[.25,.24,.24],'alpha':.45},
 F+'full_arrow':{'texture':'$gm_forno_seta','$gm_forno_seta|default':'textures/ui/gm/fornalha/seta','size':[24,17]}})

# ---------- inventario e bancada
A='pocket_armor_tab_content/equipment_and_renderer/armor_panel/armor_and_player/player_preview_border'
GI='#is_left_tab_inventory'
def lig(b):return [{'binding_type':'global','binding_name':b,'binding_name_override':'#visible'}]
sv('inventory_screen_pocket','crafting_pocket',{
 'left_panel/left_background':{'visible':False},
 'left_panel':add({'gm_livro@pocket_containers.gm_painel':{'$gm_chao':T+'chao_pagina','bindings':lig('(not '+GI+')')}},{'gm_papel@pocket_containers.gm_painel':{'bindings':lig(GI)}}),
 'right_panel/right_background':fundo('papel'),
 'right_tab_content/bg':{'$dialog_background':'pocket_containers.gm_nada'},
 'crafting_arrow_down':{'texture':T+'seta_baixo','size':[20,22]},
 'crafting_grid_3x3_with_label':add({'gm_folha':img('folha',104,104,0,4,'top_middle',1)}),
 'crafting_grid_2x2_with_label':add({'gm_folha':img('folha',76,76,0,4,'top_middle',1)}),
 'hotbar_grid_item':{'$background_images':'pocket_containers.gm_redondo'},
 A:{'texture':T+'vazio'},A+'/player_bg':{'texture':T+'foto_jogador','size':[96,138]}})

# ---------- moldes repetidos: telas de painel unico (85%) com cabecalho
TELA=dict(anvil_pocket='anvil_panel',grindstone_pocket='grindstone_panel',enchanting_pocket='enchanting_panel',brewing_stand_pocket='brewing_stand_panel',beacon_pocket='beacon_panel')
def par(ns,meio,mat,enf=()):
    q=f'inventory_and_{meio}_panel/'
    return {'background_image':FORA,f'{TELA[ns]}':add({'gm_tudo@pocket_containers.gm_painel':{'size':['85%','85%'],'layer':-3}}),'inventory_content/scrolling_panel':SEMFUNDO,
     q+'inventory_half_screen':add({'gm_lado@pocket_containers.gm_painel':{}}),
     q+meio+'_half_screen':add({'gm_lado@pocket_containers.gm_painel':{'$gm_chao':T+'chao_'+mat}},*enf)}
sv('anvil_screen_pocket','anvil_pocket',{**par('anvil_pocket','anvil','papel'),
 'anvil_contents_panel':add({'gm_martelo':img('martelo',35,35,0,-37,'top_right',2)}),
 'slots_panel/plus_sign':{'visible':False},'slots_panel/arrow':{'texture':T+'seta','size':[22,18]},
 'slots_panel':add({'gm_mais':img('mais',18,18,31,0,'left_middle',1)}),
 'slots_panel/arrow/cross_out':{'texture':T+'erro'}})
sv('grindstone_screen_pocket','grindstone_pocket',{**par('grindstone_pocket','grindstone','chapa'),
 'grindstone_middle_panel':add({'gm_roda':img('rebolo',56,96,0,-8,'top_middle',0)}),
 'slots_panel/arrow':{'texture':T+'seta','size':[22,18]},'slots_panel/arrow/cross_out':{'texture':T+'erro'},
 'grindstone_contents_panel/repair_title_label':{'offset':[0,-54]}})

# encantamento: tiras de papel e moedas da GM
fx=lambda t,dica=False:{'type':'image','texture':T+t,**({'controls':[{'hover_text@common.hover_text':{'bindings':[{'binding_name':'#hover_text','binding_collection_name':'#enchant_buttons','binding_type':'collection'}]}}]} if dica else {})}
custo=lambda n:{f'enchant_cost@enchanting.{n}':ancora('right_middle',-5,0)}
E='textures/ui/gm/encantamento/'
bt=lambda i:{'$texture_selectable':f'{E}level_{i}','$texture_unselectable':f'{E}level_{i}_disabled'}
sv('enchanting_screen_pocket','enchanting_pocket',{**par('enchanting_pocket','enchanting','papel'),
 'gm_tira':fx('enchantment_slot'),'gm_tira_dica':fx('enchantment_slot_highlighted',True),'gm_apagada':fx('enchantment_slot_disabled'),'gm_apagada_dica':fx('enchantment_slot_disabled',True),
 'inactive_background':{'texture':T+'enchantment_slot_disabled'},
 'selectable_button':{'controls':[{'default@enchanting_pocket.gm_tira':{}},{'hover@enchanting_pocket.gm_tira_dica':{}},{'pressed@enchanting_pocket.gm_tira_dica':{}},custo('success_cost')]},
 'unselectable_button':{'controls':[{'default@enchanting_pocket.gm_apagada':{}},{'hover@enchanting_pocket.gm_apagada_dica':{}},{'pressed@enchanting_pocket.gm_apagada':{}},custo('fail_cost')]},
 **{f'enchant_selection_panel/grid/button{i}':bt(i) for i in(1,2,3)},
 'enchant_button_panel/dust':{'size':[16,16],'offset':[2,0]},
 'enchanting_confirm_button/arrow_active':{'texture':T+'seta','size':[22,18],'color':[1,1,1]},
 'enchanting_confirm_button/arrow_inactive':{'texture':T+'seta','size':[22,18],'alpha':.5}})

# pocoes
B='slots_panel/'
sv('brewing_stand_screen_pocket','brewing_stand_pocket',{**par('brewing_stand_pocket','brewing','papel'),
 'output_slot':{'$background_images':'pocket_containers.gm_redondo_grande'},
 'bottle_empty_image':{'texture':T+'garrafa','size':[18,20]},
 B+'brewing_pipes':{'texture':T+'canos'},
 B+'brewing_fuel_pipes':{'texture':T+'cano_po','size':[26,16],'layer':0,'offset':[0,30]},
 B+'brewing_fuel_bar_panel/brewing_fuel_bar_empty_image':{'texture':T+'po_vazio','size':[20,6]},
 B+'brewing_fuel_bar_panel/brewing_fuel_bar_full_image':{'texture':T+'po','size':[18,4]}})

# farol
def pir(q,i):return {q:{'$image_texture':T+f'piramide_{i}'}}
L_='beacon_button_left_panel/panel/pyramids_and_buttons/';R_='beacon_button_right_panel/panel/buttons_and_pyramid/'
cx={'gm_caixa':{'type':'image','texture':T+'caixa','size':CHEIO,'layer':0}}
sv('beacon_screen_pocket','beacon_pocket',{**par('beacon_pocket','beacon','papel'),
 'beacon_buttons_panel/beacon_background':FORA,
 'beacon_button_left_panel':add(cx),'beacon_button_right_panel':add(cx),
 **pir(L_+'level1',1),**pir(L_+'level2',2),**pir(L_+'level3',3),**pir(R_+'level4',4),
 'usable_items_panel':add({'gm_sombras':img('sombras',104,18,0,0,'left_middle',0)})})

# montaria
sv('horse_screen_pocket','horse_pocket',{
 'horse_panel/base_panel/bg':fundo('papel'),
 'base_grid_panel/panel_outline':{'visible':False},'base_grid_panel/dark_bg':{'visible':False},
 'half_screen_renderer/renderer_bg':{'texture':T+'foto_montaria','size':['100%y','90%'],'max_size':[171,171]}})

# fabricador
sv('crafter_screen_pocket','crafter_pocket',{
 'left_screen':add({'gm_lado@pocket_containers.gm_painel':{}}),
 'right_screen':add({'gm_lado@pocket_containers.gm_painel':{}}),
 'panel/bg':FORA,'panel':add({'gm_tudo@pocket_containers.gm_painel':{'layer':-3}}),'inventory_panel/scrolling_panel':SEMFUNDO,'inventory_panel':{'size':['100% - 12px','95%']},
 'right_screen_background':{'visible':True,'alpha':0},
 'panel_crafter/root_panel/redstone_screen_inventory/crafting_grid':add({'gm_quadro':img('quadro_fabricador',98,98,3,4,'center',0)}),
 'panel_crafter/root_panel/redstone_screen_inventory':add({'gm_fio':{'type':'image','texture':T+'fio','size':[4,60],'anchor_from':'center','anchor_to':'center','offset':[3,30],'layer':0}})})

# tear, cortador, cartografia: painel duplo com abas
LISTA={'$scroll_view_port_size_touch':['100% - 18px','100% - 2px'],'$scroll_view_port_size':['100% - 2px','100% - 2px'],'$scrolling_pane_size_touch':['100% + 10px','100%'],'$scroll_size':[6,'100%'],'$scroll_size_touch':[18,'100%'],'$scroll_box_mouse_image_control':'gm.livro_puxador','$scroll_box_touch_image_control':'common.container_touch_scrollbar_box_image'}
def duplo(esq,dir,lab):
    d={'left_panel/content/bg':fundo(esq),'right_panel/content/bg':fundo(dir)}
    return d
sv('loom_screen_pocket','loom_pocket',{**duplo('papel','fios',1),
 'right_panel/content':add({'gm_pano':{'type':'image','texture':T+'pano','size':[112,'100% - 8px'],'layer':1}},op='insert_after',control_name='bg'),
 'vertical_arrow_icon':{'texture':T+'seta_baixo','size':[20,22]},
 'pattern_scroll_panel':LISTA,
 'loom_content_stack_panel/label_holder':add({'gm_titulo':rotulo('container.loom',color=[1,1,1])},op='insert_back')})
sv('stonecutter_screen_pocket','stonecutter_pocket',{**duplo('chapa','chapa',1),
 'vertical_arrow_icon':{'texture':T+'seta_baixo','size':[20,22]},
 'pattern_scroll_panel':LISTA,
 'stonecutter_content_stack_panel/label_holder':add({'gm_titulo':rotulo('container.stonecutter')},op='insert_back')})
sv('cartography_screen_pocket','cartography_pocket',{**duplo('papel','mapa',1),
 'gm_campo':{'type':'image','texture':'textures/ui/edit_box_indent'},
 'input_slots/plus_centerer':add({'gm_mais':img('mais',18,18)}),
 'cartography_content_stack_panel/text_box_panel':{'controls':[{'map_name_label':rotulo('map.name')},{'text_edit_control@cartography.text_edit_control':{'$text_background_default':'cartography_pocket.gm_campo','$text_background_hover':'cartography_pocket.gm_campo'}}]}})

# ferraria: aco em cima, tabuas embaixo
sv('smithing_table_2_screen_pocket','smithing_table_2_pocket',{
 'left_panel/content/bg':fundo('papel'),'right_panel/content/bg':fundo('madeira'),
 'gm_escuro@pocket_containers.gm_lugar':{'$gm_lugar':T+'lugar_escuro'},'slot_grid_item/slot':{'$background_images':'smithing_table_2_pocket.gm_escuro'},
 'right_panel/content':add({'gm_aco':{'type':'image','texture':T+'bancada_aco','tiled':'x','size':['100% - 6px',28],'anchor_from':'top_middle','anchor_to':'top_middle','offset':[0,3],'layer':1,'controls':[{'gm_titulo':rotulo('container.smithing_table.upgrade',color=[.2,.2,.2],layer=2,offset=[-12,0])}]}},{'gm_martelo':img('martelo',35,35,-12,8,'top_right',3)},op='insert_after',control_name='bg'),
 'smithing_input_image_templates':{'texture':'textures/ui/gm/ferraria/moldes'},'smithing_input_image_armors':{'texture':'textures/ui/gm/ferraria/armaduras'},
 'smithing_input_image_armors_and_tools':{'texture':'textures/ui/gm/ferraria/pecas'},'smithing_material_image_all':{'texture':'textures/ui/gm/ferraria/materiais'},
 'smithing_material_image_ingot':{'texture':'textures/ui/gm/ferraria/lingote'},'smithing_icon':{'texture':T+'martelo','size':[35,35]},
 'upgrade_label':{'ignored':True},'smithing_table_contents_panel':{'offset':[0,14],'size':['100% - 40px','100% - 52px']},
 'crafting_arrow':{'texture':T+'seta_clara','max_size':[26,22]},'cross_out_image':{'texture':T+'erro'}})

# aldeao
def estado(nome,base,arte):
    return {nome:{'type':'panel','controls':[{f'gm_{k}@common_toggles.{base}':{'$new_ui_button_texture':T+a_,'bindings':[{'binding_type':'collection_details'},{'binding_name':b,'binding_name_override':'#visible'}]}} for k,a_,b in(('da',arte,'#trade_possible'),('nao_da','linha_off','(not #trade_possible)'))]}}
sv('trade_2_screen_pocket','trade2_pocket',{
 **estado('gm_solta','toggle_unchecked','linha'),**estado('gm_escolhida','toggle_checked','linha_on'),
 'gm_linha_botao@trade2.trade_toggle':{'$default_border_visible':False,'$hover_border_visible':False,'$locked_texture':T+'linha_off','$pressed_texture':T+'linha_on','$pressed_no_hover_texture':T+'linha_on','$unchecked_control':'trade2_pocket.gm_solta','$checked_control':'trade2_pocket.gm_escolhida'},
 'gm_linha':{'type':'panel','size':['100%',33],'controls':[{'trade_toggle@trade2_pocket.gm_linha_botao':{'anchor_from':'top_middle','anchor_to':'top_middle'}}]},
 'gm_linhas@trade2.trade_toggle_stack_panel':{'factory':{'name':'selected_pack_factory','control_name':'trade2_pocket.gm_linha'}},
 'gm_nivel@trade2.tier_stack_panel':{'controls':[
  {'gm_respiro':{'type':'panel','size':[0,2]}},
  {'gm_nome_nivel':{'type':'panel','size':['100%','100%cm'],'controls':[{f'{q}@trade2.{q}':{'size':['100%','default'],'offset':[2,0],'layer':2,'color':[.25,.19,.16]}} for q in('tier_label','tier_label_locked')],'bindings':[{'binding_name':'#show_level','binding_name_override':'#visible'}]}},
  {'gm_linhas@trade2_pocket.gm_linhas':{}}]},
 'gm_niveis@trade2.trade_selector_stack_panel':{'factory':{'name':'selected_pack_factory','control_name':'trade2_pocket.gm_nivel'}},
 'gm_dentro@trade2.scroll_inner_input_panel':{'controls':[{'gm_niveis@trade2_pocket.gm_niveis':{}}]},
 'left_panel/content/bg':fundo('papel'),'right_panel/content/bg':fundo('papel'),
 'left_panel/content/trade_scroll_panel':{**SEMFUNDO,'$scrolling_content':'trade2_pocket.gm_dentro'},
 'arrow_right_image':{'texture':'textures/ui/gm/aldeao/trade_arrow','size':[20,18]},
 'trade_slots_panel':{'texture':T+'caixa'},'name_and_trade_slots_stack_panel/exp_progress_bar_holder':{'controls':[{'gm_experiencia@trade2.gm_experiencia':{'offset':[0,0],'anchor_from':'center','anchor_to':'center'}}]}})

# ---------- barra de baixo redonda em todas (mora em ui_common)
sv('ui_common','common',{'pocket_hotbar_panel/hotbar_grid':{'grid_item_template':'pocket_containers.gm_item','$gm_fundo_lugar':'pocket_containers.gm_redondo'},
 'pocket_hotbar_panel/bg':{'$dialog_background':'pocket_containers.gm_painel'}},J)
