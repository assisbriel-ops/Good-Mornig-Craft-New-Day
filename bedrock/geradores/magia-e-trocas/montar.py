"""Monta bigorna, encantamento, pocoes, farol, aldeao e cavalo no pacote Bedrock. uso: python3 montar.py REPO"""
import json,os,sys
from PIL import Image
R=sys.argv[1];G=R+'/assets/minecraft/textures/';C=G+'gui/container/';SP=G+'gui/sprites/'
P=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'pacote')
T='textures/ui/gm/'
def im(p):return Image.open(p).convert('RGBA')
def tx(tela,nome,i,nine=None):
    d=f'{P}/{T}{tela}';os.makedirs(d,exist_ok=True);i.save(f'{d}/{nome}.png')
    if nine:json.dump({'nineslice_size':nine,'base_size':list(i.size)},open(f'{d}/{nome}.json','w'))
def spr(tela,d,*nomes):
    for n in nomes:tx(tela,n,im(f'{SP}container/{d}/{n}.png'))
def tela(ns,j):
    json.dump({'namespace':ns,**j},open(f'{P}/ui/{ARQ[ns]}_screen.json','w'),indent=2,ensure_ascii=False)
ARQ={'anvil':'anvil','enchanting':'enchanting','brewing_stand':'brewing_stand','beacon':'beacon','trade2':'trade_2','horse':'horse'}
def em(x,y,w=None,h=None,**k):
    d={'anchor_from':'top_left','anchor_to':'top_left','offset':[x,y]}
    if w is not None:d['size']=[w,h]
    d.update(k);return d
def fundo(t):return {'$dialog_background':'gm.fundo','$gm_fundo':f'{T}{t}/fundo'}
def põe(*v,op='insert_back'):return {'modifications':[{'array_name':'controls','operation':op,'value':list(v)}]}
FORA={'ignored':True}
INV=[{'gm_inventario@gm.inventario':{}},{'gm_barra@gm.barra':{}}]
def rot(x=7,y=72):return {'gm_rotulo_inventario@common.section_heading_label':em(x+1,y,layer=2,text='container.inventory')}
def vaga(nome,x,y,col,**k):return {f'{nome}@common.container_item':em(x,y,**{'$item_collection_name':col,'$background_images':'gm.espacos',**k})}
def foco(i=None,l=None,r=None):
    d={}
    if i:d.update({'$focus_id_binding_type':'none','$focus_id':i})
    if l:d.update({'$focus_override_left_binding_type':'none','$focus_override_left':l})
    if r:d.update({'$focus_override_right_binding_type':'none','$focus_override_right':r})
    return d

# ---------- bigorna
b=im(C+'anvil.png').crop((0,0,176,166));campo=im(SP+'container/anvil/text_field.png');b.paste(campo,(59,20))
tx('bigorna','fundo',b);spr('bigorna','anvil','text_field','error')
Q='anvil_panel/root_panel/'
custo=lambda cor,vis:{'color':cor,'anchor_from':'bottom_right','anchor_to':'bottom_right','offset':[-9,-88],
  'bindings':[{'binding_name':'#cost_text','binding_name_override':'#text'},{'binding_name':vis,'binding_name_override':'#visible'}]}
tela('anvil',{
 'gm_campo':{'type':'image','texture':T+'bigorna/text_field'},
 'gm_topo':{'type':'panel','size':['100%','100%'],'controls':[
  {'gm_titulo@anvil.generic_label':em(60,7,text='container.repair')},
  {'gm_nome@anvil.text_edit_control':em(59,20,110,16,**{'$text_background_default':'anvil.gm_campo','$text_background_hover':'anvil.gm_campo'})},
  vaga('gm_entrada',26,46,'anvil_input_items',**foco('anvil_input',r='anvil_material')),
  vaga('gm_material',75,46,'anvil_material_items',**foco('anvil_material','anvil_input','anvil_result')),
  vaga('gm_resultado',133,46,'anvil_result_items',**{'$button_ref':'anvil.anvil_output_slot_button'},**foco('anvil_result','anvil_material')),
  {'gm_erro@anvil.cross_out_icon':em(99,45,28,21,layer=2,texture=T+'bigorna/error')},
  {'gm_custo_falta@anvil.cost_label':custo('$anvil_cost_fail_text_color','#cost_text_red')},
  {'gm_custo_ok@anvil.cost_label':custo('$anvil_cost_success_text_color','#cost_text_green')}]},
 Q+'common_panel':fundo('bigorna'),
 Q+'anvil_screen_inventory/top_half_panel':FORA,
 Q+'anvil_screen_inventory/inventory_panel_bottom_half_with_label':FORA,
 Q+'anvil_screen_inventory/hotbar_grid':FORA,
 Q+'anvil_screen_inventory':põe({'gm_topo@anvil.gm_topo':{}},rot(),*INV)})

# ---------- encantamento
tx('encantamento','fundo',im(C+'enchanting_table.png').crop((0,0,176,166)))
spr('encantamento','enchanting_table','enchantment_slot','enchantment_slot_disabled','enchantment_slot_highlighted',*[f'level_{i}{s}' for i in(1,2,3) for s in('','_disabled')])
E=T+'encantamento/';Q='enchanting_panel/root_panel/'
def faixa(n,hover):return {'type':'image','texture':E+n,**({'controls':[{'hover_text@common.hover_text':{'bindings':[{'binding_name':'#hover_text','binding_collection_name':'#enchant_buttons','binding_type':'collection'}]}}]} if hover else {})}
nivel=lambda i:{f'gm_nivel_{i}@enchanting.dust_template':{'grid_position':[0,i-1],'$texture_selectable':f'{E}level_{i}','$texture_unselectable':f'{E}level_{i}_disabled',
  'controls':[{f'{a}@enchanting.{a}':em(1,1,16,16)} for a in('dust_image_selectable','dust_image_unselectable')]}}
tela('enchanting',{
 'gm_faixa_apagada':faixa('enchantment_slot_disabled',0),'gm_faixa_apagada_dica':faixa('enchantment_slot_disabled',1),
 'gm_faixa':faixa('enchantment_slot',0),'gm_faixa_acesa':faixa('enchantment_slot_highlighted',1),
 'gm_botao_apagado@enchanting.unselectable_button':{'controls':[{'default@enchanting.gm_faixa_apagada':{}},{'hover@enchanting.gm_faixa_apagada_dica':{}},{'pressed@enchanting.gm_faixa_apagada':{}},{'rune_text@enchanting.fail_runes':{}},{'enchant_cost@enchanting.fail_cost':{}}]},
 'gm_botao@enchanting.selectable_button':{'controls':[{'default@enchanting.gm_faixa':{}},{'hover@enchanting.gm_faixa_acesa':{}},{'pressed@enchanting.gm_faixa_acesa':{}},{'rune_text@enchanting.fail_runes':{}},{'enchant_cost@enchanting.success_cost':{}}]},
 'gm_linha':{'type':'panel','size':[108,19],'layer':7,'controls':[{'gm_vazia@enchanting.gm_faixa_apagada':{}},{'gm_apagado@enchanting.gm_botao_apagado':{}},{'gm_aceso@enchanting.gm_botao':{}}]},
 'gm_topo':{'type':'panel','size':['100%','100%'],'controls':[
  {'gm_titulo@enchanting.enchanting_label':em(12,5)},
  vaga('gm_item',14,46,'enchanting_input_items'),
  vaga('gm_lapis',34,46,'enchanting_lapis_items',**foco('enchanting_lapis')),
  {'gm_faixas':em(60,14,108,57,type='grid',layer=2,collection_name='#enchant_buttons',grid_dimensions=[1,3],grid_item_template='enchanting.gm_linha')},
  {'gm_niveis':em(60,14,108,57,type='grid',layer=10,collection_name='#enchant_buttons',grid_dimensions=[1,3],controls=[nivel(1),nivel(2),nivel(3)])}]},
 # o livro 3D do jogo ja cai em cima da sombra pintada; so o resto da metade de cima sai
 'gm_livro':{'type':'panel',**em(13,10,40,40),'controls':[{'enchanting_book':{'type':'custom','renderer':'enchanting_book_renderer','layer':13,'animation_reset_name':'screen_animation_reset',
   'anims':['@common.screen_exit_size_animation_push','@common.screen_exit_size_animation_pop','@common.screen_entrance_size_animation_push','@common.screen_entrance_size_animation_pop'],
   'bindings':[{'binding_name':'#open','binding_type':'global'}]}}]},
 Q+'common_panel':fundo('encantamento'),
 Q+'enchanting_screen_inventory/enchanting_panel_top_half':FORA,
 Q+'enchanting_screen_inventory/inventory_panel_bottom_half_with_label':FORA,
 Q+'enchanting_screen_inventory/hotbar_grid':FORA,
 Q+'enchanting_screen_inventory':põe({'gm_topo@enchanting.gm_topo':{}},{'gm_livro@enchanting.gm_livro':{}},rot(),*INV)})

# ---------- pocoes
tx('pocoes','fundo',im(C+'brewing_stand.png').crop((0,0,176,166)));spr('pocoes','brewing_stand','brew_progress','bubbles','fuel_length')
E=T+'pocoes/';Q='brewing_stand_panel/root_panel/'
tela('brewing_stand',{
 'gm_topo':{'type':'panel','size':['100%','100%'],'controls':[
  {'gm_titulo@brewing_stand.brewing_label':{'offset':[0,5]}},
  vaga('gm_combustivel',16,16,'brewing_fuel_item',**foco('brewing_fuel',r='brewing_input_item0')),
  vaga('gm_ingrediente',78,16,'brewing_input_item',**foco(l='brewing_fuel')),
  {'gm_garrafas':{'type':'grid',**em(55,50,54,18),'grid_dimensions':[3,1],'collection_name':'brewing_result_items','controls':[
    {f'gm_garrafa_{i}':{'type':'panel','grid_position':[i,0],'controls':[vaga(f'gm_garrafa_item_{i}',dx-i*18,dy,'brewing_result_items',**(foco(l='brewing_fuel') if i==0 else {}))]}} for i,(dx,dy) in enumerate(((0,0),(23,7),(46,0)))]}},
  {'gm_seta@brewing_stand.brewing_arrow_full_image':em(97,16,9,28,texture=E+'brew_progress')},
  {'gm_bolhas@brewing_stand.bubbles_full_image':em(63,14,12,29,texture=E+'bubbles')},
  {'gm_fogo@brewing_stand.brewing_fuel_bar_full_image':em(60,44,18,4,texture=E+'fuel_length')}]},
 Q+'common_panel':fundo('pocoes'),
 Q+'furnace_screen_inventory/brewing_panel_top_half':FORA,
 Q+'furnace_screen_inventory/inventory_panel_bottom_half_with_label':FORA,
 Q+'furnace_screen_inventory/hotbar_grid':FORA,
 Q+'furnace_screen_inventory':põe({'gm_topo@brewing_stand.gm_topo':{}},rot(),*INV)})

# ---------- farol
tx('farol','fundo',im(C+'beacon.png').crop((0,0,230,219)));spr('farol','beacon','button','button_disabled','button_highlighted','button_selected','cancel','confirm')
for n in('speed','haste','resistance','jump_boost','strength','regeneration'):tx('farol',n,im(f'{G}mob_effect/{n}.png'))
E=T+'farol/';Q='beacon_panel/root_panel/'
dica=[{'hover_text@beacon.hover_text':{}}]
def bt(n,d=0):return {'type':'image','texture':E+n,**({'controls':dica} if d else {})}
def alav(nome,x,y,ico=None):
    return {f'gm_{nome}@beacon.panel_template':em(x,y,**{'$button_name':nome,'$button_control':'beacon.gm_alavanca',**({'$image_texture':E+ico} if ico else {'$image_control':'beacon.gm_segundo_efeito'})})}
def conf(nome,x):return {f'gm_{nome}@beacon.panel_template':em(x,107,**{'$button_name':nome,'$image_texture':E+nome,'$button_control':'beacon.gm_botao'})}
def tres(a,h,p=None):return [{'default':bt(a)},{'hover':bt(h,1)}]+([{'pressed':bt(p)}] if p else [])
seg=[('speed','speed'),('haste','haste'),('resist','resistance'),('jump','jump_boost'),('strength','strength')]
tela('beacon',{
 'gm_solto':bt('button'),'gm_solto_dica':bt('button_highlighted',1),'gm_escolhido':bt('button_selected'),'gm_escolhido_dica':bt('button_selected',1),'gm_preso':bt('button_disabled'),'gm_preso_dica':bt('button_disabled',1),
 'gm_alavanca_botao@beacon.toggle_button':{'$unchecked_control':'beacon.gm_solto','$checked_control':'beacon.gm_escolhido','$unchecked_hover_control':'beacon.gm_solto_dica','$checked_hover_control':'beacon.gm_escolhido_dica',
   **{f'${a}_locked_control':'beacon.gm_preso' for a in('unchecked','checked')},**{f'${a}_locked_hover_control':'beacon.gm_preso_dica' for a in('unchecked','checked')}},
 'gm_alavanca@beacon.toggle_template':{'controls':[{'toggle_button@beacon.gm_alavanca_botao':{}},{'$image_control@$image_control':{}}]},
 'gm_segundo_efeito@beacon.image_template':{'controls':[{f'gm_{a}_2@beacon.{a}_secondary':{'$image_texture':E+t}} for a,t in seg]},
 'gm_botao@beacon.toggle_template':{'controls':[{'active_button@beacon.active_button':{'controls':tres('button','button_highlighted','button_selected')}},{'inactive_button@beacon.inactive_button':{'controls':tres('button_disabled','button_disabled')}},{'image_template@beacon.image_template':{}}]},
 'gm_topo':{'type':'panel','size':['100%','100%'],'layer':2,'controls':[
  {'gm_primario@beacon.beacon_label':{'text':'tile.beacon.primary','offset':[-53,10],'layer':2}},
  {'gm_secundario@beacon.beacon_label':{'text':'tile.beacon.secondary','offset':[54,10],'layer':2}},
  alav('speed',53,22,'speed'),alav('haste',77,22,'haste'),alav('resist',53,47,'resistance'),alav('jump',77,47,'jump_boost'),alav('strength',65,72,'strength'),
  alav('regen',144,47,'regeneration'),alav('extra',168,47),
  conf('confirm',164),conf('cancel',190),
  vaga('gm_pagamento',135,109,'beacon_payment_items'),
  {'gm_aceitos':{'type':'panel','size':['100%','100%'],'layer':1,'controls':[
    {f'gm_{n}@beacon.item_renderer':{'offset':[x,109],'property_bag':{'#item_id_aux':aux},**({'bindings':[{'binding_name':'#supports_netherite','binding_name_override':'#visible'}]} if n=='netherite' else {})}}
    for n,x,aux in(('netherite',20,48627712),('emerald',41,25427968),('diamond',63,17301504),('gold',86,17432576),('iron',108,17367040))]}}]},
 'beacon_panel/root_panel':{'size':[230,219]},
 Q+'common_panel':{**fundo('farol'),'$close_button_offset':[-7,17]},
 **{Q+'beacon_inventory/'+n:FORA for n in('beacon_inner_panel','payment_panel','inventory_panel_bottom_half','hotbar_grid_template')},
 Q+'beacon_inventory':põe({'gm_topo@beacon.gm_topo':{}},
   {'gm_inventario@gm.inventario':{'layer':2,'$gm_inventario_pos':[35,136],'$button_ref':'beacon.inventory_slot_button'}},
   {'gm_barra@gm.barra':{'layer':2,'$gm_barra_pos':[35,194],'$button_ref':'beacon.hotbar_slot_button'}})})

# ---------- cavalo, burro, lhama
tx('cavalo','fundo',im(C+'horse.png').crop((0,0,176,166)))
tx('cavalo','espaco',im(SP+'container/slot.png'))
N=R+'/proximas/1.21.11/assets/minecraft/textures/gui/sprites/container/slot/nautilus_armor.png'
for n in('saddle_slot','armor_slot','llama_armor_slot'):tx('cavalo',n,im(f'{SP}container/horse/{n}.png'))
i=im(SP+'container/horse/armor_slot.png');i.alpha_composite(im(N),(1,1));tx('cavalo','nautilus_armor_slot',i)
E=T+'cavalo/'
eq=lambda nome,y,t,b:{nome:em(0,y,18,18,type='image',texture=E+t,layer=1,bindings=[{'binding_name':b,'binding_name_override':'#visible'}])}
tela('horse',{
 'gm_espaco':{'type':'panel','controls':[{'gm_pintura':{'type':'image','texture':E+'espaco','layer':1}},{'gm_escolha@gm.espacos':{'layer':1}}]},
 'gm_equipamento':{'type':'panel',**em(7,17,18,36),'layer':3,'controls':[
  {'equip_grid@horse.equip_grid':{'layer':2,'$background_images':'gm.espacos'}},
  eq('sela',0,'saddle_slot','#has_saddle_slot'),eq('armadura_0',0,'armor_slot','#has_only_horse_armor_slot'),eq('tapete_0',0,'llama_armor_slot','#has_only_carpet_slot'),eq('nautilo_0',0,'nautilus_armor_slot','#has_only_nautilus_armor_slot'),
  eq('armadura_1',18,'armor_slot','#has_horse_armor_and_saddle_slot'),eq('tapete_1',18,'llama_armor_slot','#has_carpet_and_saddle_slot'),eq('nautilo_1',18,'nautilus_armor_slot','#has_nautilus_armor_and_saddle_slot')]},
 'gm_bau':{'type':'panel',**em(79,17,90,54),'layer':3,'controls':[{'inv_grid@horse.inv_grid':{'$background_images':'horse.gm_espaco'}}],
  'bindings':[{'binding_name':'#is_chested','binding_name_override':'#visible'}]},
 'gm_retrato':{'type':'panel',**em(25,17,54,54),'layer':3,'controls':[{'horse_custom_panel':{'type':'panel','size':['30%','30%'],'offset':[0,'30%'],'controls':[{'horse_custom':{
   'type':'custom','renderer':'live_horse_renderer','layer':4,'anchor_from':'center','anchor_to':'center','animation_reset_name':'screen_animation_reset',
   'anims':['@common.screen_exit_size_animation_push','@common.screen_exit_size_animation_pop','@common.screen_entrance_size_animation_push','@common.screen_entrance_size_animation_pop'],
   'bindings':[{'binding_name':'#entity_id'}]}}]}}]},
 **{'horse_panel/root_panel/'+n:FORA for n in('horse_section_label','inv_panel','equipment','renderer','inventory_panel_bottom_half_with_label','hotbar_grid_template')},
 'horse_panel/root_panel/common_panel':fundo('cavalo'),
 'horse_panel/root_panel':põe({'gm_titulo@horse.horse_label':em(8,6)},{'gm_equipamento@horse.gm_equipamento':{}},{'gm_bau@horse.gm_bau':{}},{'gm_retrato@horse.gm_retrato':{}},rot(),
   {'gm_inventario@gm.inventario':{'layer':2}},{'gm_barra@gm.barra':{'layer':2}})})

# ---------- aldeao
tx('aldeao','fundo',im(C+'villager.png').crop((0,0,276,166)))
spr('aldeao','villager','discount_strikethrough','experience_bar_background','experience_bar_current','experience_bar_result','out_of_stock','trade_arrow','trade_arrow_out_of_stock')
tx('aldeao','scroller',im(SP+'container/villager/scroller.png'),2)
for n in('button','button_highlighted','button_disabled'):
    w=im(f'{SP}widget/{n}.png')
    for q,l in(('linha',88),('botao',48),('mini',18)):
        o=Image.new('RGBA',(l,20));m=l//2;o.paste(w.crop((0,0,m,20)),(0,0));o.paste(w.crop((200-l+m,0,200,20)),(m,0));tx('aldeao',f'{q}_{n}',o)
verm=im(SP+'container/villager/discount_strikethrough.png');cor=max((p for p in verm.get_flattened_data() if p[3]>200),key=lambda p:p[0])
s=im(SP+'container/slot.png');o=Image.new('RGBA',s.size);o.putdata([(*cor[:3],110) if p[3]>60 else (0,0,0,0) for p in s.get_flattened_data()]);tx('aldeao','espaco_vermelho',o)
E=T+'aldeao/'
det={'binding_type':'collection_details'}
def ve(b):return [det,{'binding_name':b,'binding_name_override':'#visible'}]
def tex(q):return {'$default_button_texture':f'{E}{q}_button','$hover_button_texture':f'{E}{q}_button_highlighted','$pressed_button_texture':f'{E}{q}_button_highlighted','$locked_button_texture':f'{E}{q}_button_disabled',
  '$button_image_size':['100%','100%'],'$border_visible':False,'$default_text_color':[1,1,1],'$locked_text_color':[.75,.75,.75]}
def estado(base):return {'type':'panel','controls':[
  {f'gm_da@common_toggles.{base}':{'$new_ui_button_texture':E+('linha_button' if base=='toggle_unchecked' else 'linha_button_highlighted'),'bindings':ve('#trade_possible')}},
  {f'gm_nao_da@common_toggles.{base}':{'$new_ui_button_texture':E+'linha_button_disabled','bindings':ve('(not #trade_possible)')}}]}
def vg(nome,x,col,det_,fab,cam,**k):
    return {f'gm_{nome}@trade2.item_slot_holder':em(x,36,18,30,**{'$item_slot_control':f'trade2.gm_{nome}','$item_details_control':det_,'$factory_name':fab,'$factory_layer':cam})}
barra=lambda n,b,c:{'type':'image','size':['100%','100%'],'texture':E+n,'layer':c,'clip_direction':'left','clip_pixelperfect':False,'bindings':[{'binding_name':b,'binding_name_override':'#clip_ratio','binding_type':'global','binding_condition':'always_when_visible'}]}
def slot(col,**k):return {'$item_collection_name':col,'$background_images':'trade2.gm_espaco','$item_renderer_binding_condition':'always_when_visible','$stack_count_binding_condition':'always_when_visible','anchor_from':'top_left','anchor_to':'top_left',**k}
tela('trade2',{
 'gm_espaco':{'type':'panel','controls':[{'gm_escolha@gm.espacos':{}},{'gm_vermelho':{'type':'image','layer':1,'texture':E+'espaco_vermelho','bindings':[{'binding_name':'(not #item_valid)','binding_name_override':'#visible','binding_type':'collection','binding_collection_name':'$item_collection_name','binding_condition':'always'}]}}]},
 'gm_ingrediente_1@common.container_item':slot('trade2_ingredient1_item'),
 'gm_ingrediente_2@common.container_item':slot('trade2_ingredient2_item'),
 'gm_resultado@common.container_item':slot('trade2_result_item',**{'$button_ref':'trade2.trade_result_item_slot_button'}),
 'gm_detalhe_1@trade2.trade_details_1_button':tex('mini'),
 'gm_detalhe_2@trade2.trade_details_2_button':tex('mini'),
 'gm_detalhe_3@trade2.enchantment_details_button':tex('mini'),
 # lista de trocas
 'gm_seta':{'type':'panel','size':[10,9],'controls':[
   {'gm_seta_boa':{'type':'image','texture':E+'trade_arrow','bindings':ve('((not #trade_cross_out_visible) and #trade_toggle_enabled)')}},
   {'gm_seta_ruim':{'type':'image','texture':E+'trade_arrow_out_of_stock','bindings':ve('#trade_cross_out_visible')}},
   {'gm_cadeado@trade2.lock_image':{'bindings':ve('(not #trade_toggle_enabled)')}}]},
 'gm_troca':{'type':'panel','size':['100%','100%'],'controls':[
   {'gm_pede_1@trade2.trade_item_1':em(5,2,layer=10)},{'gm_pede_2@trade2.trade_item_2':em(35,2,layer=10)},
   {'gm_seta@trade2.gm_seta':em(55,5,layer=2)},{'gm_da_item@trade2.sell_item':em(68,2,layer=10)}]},
 'gm_solta':estado('toggle_unchecked'),'gm_escolhida':estado('toggle_checked'),
 'gm_linha_botao@trade2.trade_toggle':{'$toggle_size':[88,20],'$button_content':'trade2.gm_troca','$button_content_size':['100%','100%'],'$button_image_size':['100%','100%'],
   '$default_border_visible':False,'$hover_border_visible':False,'$locked_texture':E+'linha_button_disabled','$pressed_texture':E+'linha_button_highlighted','$pressed_no_hover_texture':E+'linha_button_highlighted',
   '$unchecked_control':'trade2.gm_solta','$checked_control':'trade2.gm_escolhida'},
 'gm_linha':{'type':'panel','size':['100%',20],'controls':[{'trade_toggle@trade2.gm_linha_botao':{}}]},
 'gm_linhas@trade2.trade_toggle_stack_panel':{'factory':{'name':'selected_pack_factory','control_name':'trade2.gm_linha'}},
 'gm_nivel@trade2.tier_stack_panel':{'controls':[{'gm_respiro':{'type':'panel','size':[0,2]}},
   {'gm_nome_nivel':{'type':'panel','size':['100%','100%cm'],'controls':[{f'{a}@trade2.{a}':{'size':['100%','default'],'offset':[2,0],'layer':2}} for a in('tier_label','tier_label_locked')],'bindings':[{'binding_name':'#show_level','binding_name_override':'#visible'}]}},
   {'gm_linhas@trade2.gm_linhas':{}}]},
 'gm_niveis@trade2.trade_selector_stack_panel':{'size':['100%','default'],'factory':{'name':'selected_pack_factory','control_name':'trade2.gm_nivel'}},
 'gm_dentro@trade2.scroll_inner_input_panel':{'controls':[{'gm_niveis@trade2.gm_niveis':{}}]},
 'gm_trilho':{'type':'panel'},
 'gm_puxador':{'type':'image','texture':E+'scroller'},
 'gm_rolagem@trade2.trade_scroll_panel':em(5,18,95,140,**{'$scrolling_content':'trade2.gm_dentro','$scroll_background_image_control':'common.empty_panel','$scroll_track_image_control':'trade2.gm_trilho','$scroll_box_mouse_image_control':'trade2.gm_puxador',
   '$scroll_view_port_size':['100%','100%'],'$scroll_view_port_offset':[0,0],'$scroll_view_port_size_touch':['100% - 10px','100%'],'$scroll_view_port_offset_touch':[0,0],'$scroll_size':[6,'100%'],'$scroll_box_size':[6,'100%'],'$scroll_bar_left_padding_size':[1,0]}),
 'gm_experiencia@trade2.exp_progress_bar':em(136,16,102,5,layer=2,controls=[{'gm_vazia':{'type':'image','size':['100%','100%'],'texture':E+'experience_bar_background','layer':1}},{'gm_ganho':barra('experience_bar_result','#exp_possible_progress',2)},{'gm_atual':barra('experience_bar_current','#exp_progress',3)}]),
 'gm_lado_lista@common.root_panel':em(0,0,104,166,layer=2,controls=[{'gm_rolagem@trade2.gm_rolagem':{}}]),
 'gm_lado_troca@common.root_panel':em(104,0,172,166,layer=2,controls=[{'gm_conteudo':{'type':'panel',**em(-104,0,276,166),'layer':2,'controls':[
   {'gm_nome@trade2.villager_name_label':{'offset':[49,5]}},{'gm_experiencia@trade2.gm_experiencia':{}},
   vg('ingrediente_1',135,0,'trade2.gm_detalhe_1','trade_details_1_factory',1),vg('ingrediente_2',161,0,'trade2.gm_detalhe_2','trade_details_2_factory',4),vg('resultado',219,0,'trade2.gm_detalhe_3','trade_enchantment_details_factory',7),
   {'gm_trocar@trade2.trade_button':em(180,62,48,18,**tex('botao'))},{'gm_ajuda@trade2.how_to_play_button':em(247,36,18,18,**tex('mini'))},
   rot(107,72),{'gm_inventario@gm.inventario':{'$gm_inventario_pos':[107,83]}},{'gm_barra@gm.barra':{'$gm_barra_pos':[107,141]}}]}}]),
 'gm_quadro':{'type':'panel','size':[276,166],'controls':[{'common_panel@common.common_panel':fundo('aldeao')},{'gm_lado_lista@trade2.gm_lado_lista':{}},{'gm_lado_troca@trade2.gm_lado_troca':{}}]},
 'screen_panel/screen_stack_panel':FORA,
 'screen_panel':põe({'gm_quadro@trade2.gm_quadro':{'layer':1}},op='insert_front')})
print('ok')
