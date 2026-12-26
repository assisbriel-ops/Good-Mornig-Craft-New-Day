"""Prancha das telas de celular. uso: python3 previa.py SAIDA.png [LARGURA ALTURA] [so,estas,telas]  (simulacao; nada testado no jogo)"""
import sys
from multiprocessing import Pool
from simular import *
from PIL import ImageDraw,ImageFont
W,H=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (480,216)
INV={0:'iron_sword',1:'iron_pickaxe',2:'apple',3:'bread',12:'carrot',17:'diamond',22:'emerald',30:'gold_ingot'};BAR={0:'iron_sword',1:'iron_pickaxe',2:'apple',4:'bread'};MIO={3:'carrot',8:'diamond',14:'emerald'}
I={'combined_hotbar_and_inventory_items':INV,'hotbar_items':BAR,'inventory_items':MIO,'inventory_icon':'item/bundle','survival_icon':'item/bundle','chest_item_renderer':'item/bundle'}
X=['toggle_locked','lock_image','cell_invert','cell_darkgrey','cell_classic','cell_red','cell_selected','durability_bar','gm_escolha','cell_image_selected','inactive_button','selected_button','pressed','button_checked','checked','checked_hover','checked_locked','unchecked_hover','unchecked_locked','unchecked_locked_hover','checked_locked_hover','full_screen_tab','trade_details_1_factory_holder']
BOOK=['recipes_scrolling_panel','recipe_book_tab_content','gm_livro'];MINHA=['inventory_scrolling_panel','inventory_tab_content','gm_papel','inventory_panel_']
PC='pocket_containers.'
def t(el,titulo,itens={},esconder=(),**k):
    v={'$container_title':titulo,**k.pop('vars',{})};return dict(el=el,itens={**I,**itens},esconder=X+list(esconder),vars=v,**k)
C3={'$top_half_variant':'crafting_pocket.survival_panel_crafting_pocket','$show_inventory_screen_button':False};C2={'$top_half_variant':'crafting_pocket.survival_panel_pocket','$show_inventory_screen_button':False}
import os
REC={i:n for i,n in enumerate(n for n in 'oak_door iron_axe bucket shears bow arrow shield fishing_rod map lantern'.split() if os.path.exists(REPO+'item/'+n+'.png'))}
INVEL='crafting_pocket.recipe_inventory_screen_content_pocket'
baul={0:'diamond',4:'gold_ingot',10:'emerald',19:'bread'}
gemas={'emerald':'emerald','diamond':'diamond','gold':'gold_ingot','iron':'iron_ingot','netherite':'netherite_ingot'}
FOR={'furnace_ingredient_items':{None:0},'ingredient_item':'beef','fuel_item':'coal','output_item':'cooked_beef','furnace_icon':'block/furnace_front'}
def forno(n):return {} if n=='fornalha' else {'$gm_forno_fogo':f'textures/ui/gm/{n}/fogo','$gm_forno_seta':f'textures/ui/gm/{n}/seta'}
TELAS={
 'Inventário':t(INVEL,'',{'equipment_icon':'x'} and {},BOOK+['crafting_tab_content','crafting_label','filter_toggle'],vars=C2),
 'Inventário: fabricar':t(INVEL,'',{'crafting_input_items':{0:'iron_ingot',3:'iron_ingot'},'crafting_output_items':{0:'shears'}},BOOK+['armor_tab_content','crafting_table'],vars=C2),
 'Bancada de trabalho':t(INVEL,'',{'crafting_input_items':{0:'diamond',1:'diamond',2:'diamond',4:'stick',7:'stick'},'crafting_output_items':{0:'diamond_pickaxe'},'recipe_book':REC},MINHA+['armor_tab_content'],vars=C3),
 'Baú':t(PC+'small_chest_panel','Baú',{'container_items':baul}),
 'Baú grande':t(PC+'large_chest_panel','Baú grande',{'container_items':{**baul,40:'apple'}},totais={'container_items':54}),
 'Caixa de shulker':t(PC+'shulker_box_panel','Caixa de shulker',{'container_items':{0:'ender_pearl',12:'shulker_shell',20:'chorus_fruit'}}),
 'Fornalha':t('furnace_pocket.furnace_panel','Fornalha',FOR,BOOK,clip={'flame_full':.6,'full_arrow':.5}),
 'Alto-forno (receitas)':t('furnace_pocket.furnace_panel','Alto-forno',{**FOR,'recipe_book':{0:'iron_ingot',1:'gold_ingot',2:'copper_ingot'},'ingredient_item':'raw_iron','output_item':'iron_ingot','furnace_icon':'block/blast_furnace_front'},MINHA,clip={'flame_full':.6,'full_arrow':.5},vars=forno('alto_forno')),
 'Funil':t(PC+'hopper_panel','Funil',{'container_items':{0:'coal',4:'sugar'}},totais={'container_items':5}),
 'Ejetor':t(PC+'dispenser_panel','Ejetor',{'container_items':{0:'arrow',4:'fire_charge',8:'snowball'}},totais={'container_items':9}),
 'Fabricador':t('crafter_pocket.crafter','Fabricador',{'container_items':{0:'iron_ingot',2:'iron_ingot',4:'iron_ingot'},'output_slot':'bucket'},[f'disabled_slot_{i}_button' for i in(0,1,2,3,4,5)],trocas={'redstone_wire_line':'textures/ui/redstone_arrow_powered'}),
 'Bigorna':t('anvil_pocket.anvil_panel','Bigorna',{'input_slot':'iron_pickaxe','material_slot':'iron_ingot','result_slot':'iron_pickaxe'},['red_cost'],nomes={'green_cost':'Custo: 3','text':'Picareta'}),
 'Rebolo':t('grindstone_pocket.grindstone_panel','Rebolo',{'input_slot':'iron_sword','additional_slot':'iron_sword','result_slot':'iron_sword'},['cross_out_icon','cross_out']),
 'Mesa de encantamento':t('enchanting_pocket.enchanting_panel','Encantar',{'input_slot':'diamond_sword','lapis_slot':'lapis_lazuli','input_item_renderer':'diamond_sword','output_item_renderer':'enchanted_book'},['unselectable_button','dust_image_unselectable','arrow_inactive','player_level_label'],nomes={'enchant_cost':'8','level_label':'30','rune_text':''}),
 'Suporte de poções':t('brewing_stand_pocket.brewing_stand_panel','Suporte de poções',{'fuel_slot':'blaze_powder','input_slot':'nether_wart','output_slot1':'experience_bottle'},clip={'brewing_arrow_full_image':.5,'brewing_fuel_bar_full_image':.8}),
 'Farol':t('beacon_pocket.beacon_panel','Sinalizador',gemas,['haste_secondary','resist_secondary','jump_secondary','strength_secondary']),
 'Tear':t('loom_pocket.loom_panel','Tear',{'input_item_slot':'white_banner' and 'item/white_dye','right_tab_loom':'block/loom_front'},['inventory_panel','dye_empty_image'],totais={'pattern_items':38}),
 'Cortador de pedra':t('stonecutter_pocket.stonecutter_panel','Cortador',{'input_item_slot':'block/stone','result_item_slot':'block/stone_bricks'},['inventory_panel']),
 'Mesa de cartografia':t('cartography_pocket.cartography_panel','Cartografia',{'input_item_slot':'filled_map','additional_item_slot':'paper','result_item_slot':'filled_map'},['output_description_label']),
 'Mesa de ferraria':t('smithing_table_2_pocket.smithing_table_panel','Ferraria',{'smithing_table_result_items':'x'} and {}),
 'Aldeão':t('trade2_pocket.screen_panel','Fazendeiro',{},['trade_scroll_panel','name_label','gm_nao_da','trade_details_1_button','trade_details_2_button','enchantment_details_button'],nomes={'villager_name_label':'Fazendeiro'}),
 'Aldeão: trocas':t('trade2_pocket.screen_panel','Fazendeiro',{'trade_item_1':'emerald','trade_item_2':'x','sell_item':'bread'},['inventory_panel','gm_nao_da','tier_label_locked','locked','cross_out_image','trade_details_1_button','trade_details_2_button','enchantment_details_button'],nomes={'villager_name_label':'Fazendeiro','tier_label':'Aprendiz'},totais={'gm_niveis':2,'gm_linhas':2}),
 'Burro com baú':t('horse_pocket.horse_panel','Burro',{'equip_container_item':'x'} and {},['renderer_tab'],mostrar=['chest_tab'],vars={'$chest_size':15},totais={'horse_equip_items':1}),
 'Cavalo':t('horse_pocket.horse_panel','Cavalo',{},['chest_tab','centered_0','centered_1','centered_2','offset','carpet_image','camel_custom_panel'],totais={'horse_equip_items':2}),
}
def faz(n):
    s=Sim();k=dict(TELAS[n]);el=k.pop('el')
    if k['itens'].get('equip_container_item')=='x':k['itens'].pop('equip_container_item')
    return n,s.tela(el,W,H,**k),sorted(s.avisos),s.pos
if __name__=='__main__':
    q=[n for n in TELAS if len(sys.argv)<5 or any(p.lower() in n.lower() for p in sys.argv[4].split(','))]
    with Pool(4) as p:R_=p.map(faz,q)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20);c=min(3,len(q)) if len(q)!=4 else 2;cw,ch=W*S+24,H*S+52;o=Image.new('RGBA',(c*cw+24,-(-len(q)//c)*ch+20),(58,68,62,255));d=ImageDraw.Draw(o)
    for i,(n,m,a,_) in enumerate(R_):
        x,y=24+i%c*cw,14+i//c*ch;d.text((x,y+4),n,font=f,fill=(255,255,255));o.paste(m,(x,y+34))
        if a:print(n,a)
    o.convert('RGB').save(sys.argv[1]);print(o.size)
