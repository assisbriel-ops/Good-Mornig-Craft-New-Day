# Criação de natal (produção de natal, 25/12/2026)

Leva que põe a GM em dia com o Minecraft Java 26.4.1. Tudo o que está listado aqui faz parte dela. Aprovado pelo Ilan em 25/12; falta ver no jogo.
O que ainda falta: `docs/auditoria/`.

## Primeira parte: 476 imagens
- **Nomes novos (167):** peças que já eram da GM, copiadas com o nome e a pasta que o jogo passou a usar. Mesmos pixels.
- **Camas no molde novo (114):** as 16 camas GM de hoje, sem redesenho.
- **Outros moldes novos:** lua em 8 fases, selas separadas do bicho, flechas, ferrão, peixe tropical, cubo de magma, escudo, lã da ovelha, armadura de couro do cavalo, rachaduras, Steve de braço fino, papel do mapa, estados do Realms e seta de entrar.
- **Trazidas da nossa Bedrock:** arbusto, flores-selvagens, dente-de-leão dourado, fundo do toca-discos, folhas caindo, gêiser, gás e bolha do enxofre, fôlego do náutilo, arreios, mapas de exploração e suas marcas, armadura de cobre (ícones e cavalo), pepita, moldes de estandarte, disco Bounce, acabamento nos ícones, cobre escuro, armadura de cobre de bebê, creaking, camelo e esqueleto ressecados, filhote do farejador e cordas do ghast feliz.

## Decisões do Ilan (25/12)
1. Folhas de carvalho pálido mais cheias, sem sobreposição, como as outras da GM.
2. Folhelho das almas cinzelado em verde-água.
3. Vaga-lume: pontinhos de luz.
4. Neve caindo: floquinhos.
5. Folhas secas dos biomas: dourado.
6. Ovelha tosquiada: a que a GM já tem, sem resto de lã (`sheep_wool_undercoat` fica vazia de propósito).
7. Chama da tocha de cobre: azul, a luz da lâmpada de cobre.
8. Clarão do End: roxo, em espiral como o nosso sol.
9. Borda do mundo: espirais.
10. Tela congelando: cristais desenhados, bem GM.
11. Ícones de busca, avisos e estatísticas: madeira e papel, o nosso padrão.
12. Mundo ou servidor sem foto: o nosso sol nascendo.
13. Itens e mobs da Bedrock aprovados.
14. Armadura de cobre de bebê com a manga curta, como as outras (feita).
15. Realms, letras e blocos de teste ficam por último (feitos).

## Lista das imagens da primeira parte
Na versão 1.21.1 vale para o pacote atual; as demais estão em `proximas/<versão>/`.

### 1.21.1 (29)
- `entity/player/slim/`: steve
- `gui/`: inworld_footer_separator, inworld_header_separator, inworld_menu_background, inworld_menu_list_background
- `gui/sprites/icon/`: ping_1, ping_2, ping_3, ping_4, ping_5, ping_unknown
- `gui/sprites/pending_invite/`: accept, accept_highlighted, reject, reject_highlighted
- `gui/sprites/popup/`: background
- `gui/sprites/realm_status/`: closed, expires_soon, open
- `gui/sprites/server_list/`: incompatible, join, join_highlighted
- `gui/sprites/world_list/`: join, join_highlighted
- `map/`: map_background_checkerboard
- `trims/items/`: boots_trim, chestplate_trim, helmet_trim, leggings_trim

### 1.21.2 (95)
- `entity/bee/`: bee_stinger
- `entity/creaking/`: creaking, creaking_eyes
- `entity/equipment/horse_body/`: diamond, gold, iron, leather
- `entity/equipment/humanoid/`: chainmail, diamond, gold, iron, leather, leather_overlay, netherite, turtle_scute
- `entity/equipment/humanoid_leggings/`: chainmail, diamond, gold, iron, leather, leather_overlay, netherite
- `entity/equipment/llama_body/`: black, blue, brown, cyan, gray, green, light_blue, light_gray, lime, magenta, orange, pink, purple, red, trader_llama, white, yellow
- `entity/equipment/wings/`: elytra
- `entity/equipment/wolf_body/`: armadillo_scute, armadillo_scute_overlay
- `entity/fish/`: tropical_a_pattern_1, tropical_a_pattern_2, tropical_a_pattern_3, tropical_a_pattern_4, tropical_a_pattern_5, tropical_a_pattern_6, tropical_b_pattern_1, tropical_b_pattern_2, tropical_b_pattern_3, tropical_b_pattern_4, tropical_b_pattern_5, tropical_b_pattern_6
- `entity/projectiles/`: arrow, spectral_arrow, tipped_arrow
- `item/`: bordure_indented_banner_pattern, field_masoned_banner_pattern
- `trims/entity/humanoid/`: bolt, coast, dune, eye, flow, host, raiser, rib, sentry, shaper, silence, snout, spire, tide, vex, ward, wayfinder, wild
- `trims/entity/humanoid_leggings/`: bolt, coast, dune, eye, flow, host, raiser, rib, sentry, shaper, silence, snout, spire, tide, vex, ward, wayfinder, wild

### 1.21.4 (16)
- `entity/`: shield_base, shield_base_nopattern
- `entity/slime/`: magmacube
- `item/`: elytra_broken
- `particle/`: pale_oak_0, pale_oak_1, pale_oak_10, pale_oak_11, pale_oak_2, pale_oak_3, pale_oak_4, pale_oak_5, pale_oak_6, pale_oak_7, pale_oak_8, pale_oak_9

### 1.21.5 (28)
- `block/`: bush, wildflowers, wildflowers_stem
- `entity/equipment/camel_saddle/`: saddle
- `entity/equipment/donkey_saddle/`: saddle
- `entity/equipment/horse_saddle/`: saddle
- `entity/equipment/mule_saddle/`: saddle
- `entity/equipment/pig_saddle/`: saddle
- `entity/equipment/skeleton_horse_saddle/`: saddle
- `entity/equipment/strider_saddle/`: saddle
- `entity/equipment/zombie_horse_saddle/`: saddle
- `entity/sheep/`: sheep_wool, sheep_wool_undercoat
- `item/`: leaf_litter, wildflowers
- `misc/`: enchanted_glint_armor
- `particle/`: leaf_0, leaf_1, leaf_10, leaf_11, leaf_2, leaf_3, leaf_4, leaf_5, leaf_6, leaf_7, leaf_8, leaf_9

### 1.21.6 (17)
- `entity/ghast/`: happy_ghast_ropes
- `item/`: black_harness, blue_harness, brown_harness, cyan_harness, gray_harness, green_harness, light_blue_harness, light_gray_harness, lime_harness, magenta_harness, orange_harness, pink_harness, purple_harness, red_harness, white_harness, yellow_harness

### 1.21.9 (8)
- `entity/equipment/horse_body/`: copper
- `item/`: copper_boots, copper_chestplate, copper_helmet, copper_horse_armor, copper_leggings, copper_nugget
- `trims/color_palettes/`: copper_darker

### 1.21.11 (14)
- `entity/camel/`: camel_husk
- `entity/equipment/camel_husk_saddle/`: saddle
- `entity/equipment/horse_body/`: leather_overlay
- `entity/skeleton/`: parched
- `environment/celestial/`: sun
- `environment/celestial/moon/`: first_quarter, full_moon, new_moon, third_quarter, waning_crescent, waning_gibbous, waxing_crescent, waxing_gibbous
- `mob_effect/`: breath_of_the_nautilus

### 26.1 (59)
- `entity/equipment/humanoid_baby/`: copper
- `block/`: golden_dandelion
- `entity/armadillo/`: armadillo
- `entity/armorstand/`: armorstand
- `entity/banner/`: banner_base
- `entity/bat/`: bat
- `entity/beacon/`: beacon_beam
- `entity/blaze/`: blaze
- `entity/cat/`: cat_black, cat_red, cat_siamese
- `entity/chicken/`: chicken_cold, chicken_temperate, chicken_warm
- `entity/dolphin/`: dolphin
- `entity/enchantment/`: enchanting_table_book
- `entity/end_portal/`: end_portal
- `entity/endermite/`: endermite
- `entity/experience/`: experience_orb
- `entity/fishing/`: fishing_hook
- `entity/fox/`: fox_snow, fox_snow_sleep
- `entity/frog/`: frog_cold, frog_temperate, frog_warm
- `entity/guardian/`: guardian, guardian_beam, guardian_elder
- `entity/lead_knot/`: lead_knot
- `entity/llama/`: llama_brown, llama_creamy, llama_gray, llama_spit, llama_white
- `entity/minecart/`: minecart
- `entity/panda/`: panda_aggressive, panda_brown, panda_lazy, panda_playful, panda_weak, panda_worried
- `entity/phantom/`: phantom, phantom_eyes
- `entity/pig/`: pig_cold, pig_temperate, pig_warm
- `entity/projectiles/`: arrow_spectral, arrow_tipped
- `entity/shield/`: shield_base, shield_base_nopattern
- `entity/silverfish/`: silverfish
- `entity/sniffer/`: snifflet
- `entity/snow_golem/`: snow_golem
- `entity/spider/`: spider_eyes
- `entity/trident/`: trident, trident_riptide
- `entity/turtle/`: turtle
- `entity/wandering_trader/`: wandering_trader
- `entity/witch/`: witch

### 26.2 (151)
- `block/`: bed_down, bed_head_north, black_bed_foot_east, black_bed_foot_south, black_bed_foot_up, black_bed_foot_west, black_bed_head_east, black_bed_head_up, black_bed_head_west, blue_bed_foot_east, blue_bed_foot_south, blue_bed_foot_up, blue_bed_foot_west, blue_bed_head_east, blue_bed_head_up, blue_bed_head_west, brown_bed_foot_east, brown_bed_foot_south, brown_bed_foot_up, brown_bed_foot_west, brown_bed_head_east, brown_bed_head_up, brown_bed_head_west, cyan_bed_foot_east, cyan_bed_foot_south, cyan_bed_foot_up, cyan_bed_foot_west, cyan_bed_head_east, cyan_bed_head_up, cyan_bed_head_west, gray_bed_foot_east, gray_bed_foot_south, gray_bed_foot_up, gray_bed_foot_west, gray_bed_head_east, gray_bed_head_up, gray_bed_head_west, green_bed_foot_east, green_bed_foot_south, green_bed_foot_up, green_bed_foot_west, green_bed_head_east, green_bed_head_up, green_bed_head_west, light_blue_bed_foot_east, light_blue_bed_foot_south, light_blue_bed_foot_up, light_blue_bed_foot_west, light_blue_bed_head_east, light_blue_bed_head_up, light_blue_bed_head_west, light_gray_bed_foot_east, light_gray_bed_foot_south, light_gray_bed_foot_up, light_gray_bed_foot_west, light_gray_bed_head_east, light_gray_bed_head_up, light_gray_bed_head_west, lime_bed_foot_east, lime_bed_foot_south, lime_bed_foot_up, lime_bed_foot_west, lime_bed_head_east, lime_bed_head_up, lime_bed_head_west, magenta_bed_foot_east, magenta_bed_foot_south, magenta_bed_foot_up, magenta_bed_foot_west, magenta_bed_head_east, magenta_bed_head_up, magenta_bed_head_west, orange_bed_foot_east, orange_bed_foot_south, orange_bed_foot_up, orange_bed_foot_west, orange_bed_head_east, orange_bed_head_up, orange_bed_head_west, pink_bed_foot_east, pink_bed_foot_south, pink_bed_foot_up, pink_bed_foot_west, pink_bed_head_east, pink_bed_head_up, pink_bed_head_west, purple_bed_foot_east, purple_bed_foot_south, purple_bed_foot_up, purple_bed_foot_west, purple_bed_head_east, purple_bed_head_up, purple_bed_head_west, purpur_pillar_side, quartz_pillar_side, red_bed_foot_east, red_bed_foot_south, red_bed_foot_up, red_bed_foot_west, red_bed_head_east, red_bed_head_up, red_bed_head_west, white_bed_foot_east, white_bed_foot_south, white_bed_foot_up, white_bed_foot_west, white_bed_head_east, white_bed_head_up, white_bed_head_west, yellow_bed_foot_east, yellow_bed_foot_south, yellow_bed_foot_up, yellow_bed_foot_west, yellow_bed_head_east, yellow_bed_head_up, yellow_bed_head_west
- `item/`: music_disc_bounce, sulfur_spike
- `particle/`: bubble_white, geyser_base_01, geyser_base_02, geyser_base_03, geyser_base_04, geyser_base_05, geyser_base_06, geyser_base_07, geyser_base_08, geyser_plume_01, geyser_plume_02, geyser_plume_03, geyser_plume_04, geyser_plume_05, geyser_plume_06, geyser_plume_07, geyser_plume_08, geyser_poof_01, geyser_poof_02, geyser_poof_03, geyser_poof_04, geyser_poof_05, geyser_poof_06, geyser_poof_07, geyser_poof_08, noxious_gas_01, noxious_gas_02, noxious_gas_03, noxious_gas_04, noxious_gas_05, noxious_gas_06, noxious_gas_07, noxious_gas_08

### 26.3 (58)
- `block/`: destroy_oit_stage_0, destroy_oit_stage_1, destroy_oit_stage_2, destroy_oit_stage_3, destroy_oit_stage_4, destroy_oit_stage_5, destroy_oit_stage_6, destroy_oit_stage_7, destroy_oit_stage_8, destroy_oit_stage_9
- `item/`: abandoned_camp_map, buried_ancient_city_map, buried_mineshaft_map, buried_treasure_map, buried_trial_chambers_map, desert_pyramid_map, desert_village_map, jungle_pyramid_map, ocean_monument_map, plains_village_map, savanna_village_map, snowy_village_map, swamp_hut_map, taiga_village_map, warm_ocean_ruins_map, woodland_mansion_map
- `map/decorations/`: abandoned_camp, ancient_city, desert_pyramid, mineshaft, warm_ocean_ruins
- `palettes/trim/`: amethyst, copper, copper_darker, diamond, diamond_darker, emerald, gold, gold_darker, iron, iron_darker, lapis, netherite, netherite_darker, quartz, redstone
- `particle/`: orange_poplar_1, orange_poplar_2, orange_poplar_3, orange_poplar_4, red_poplar_1, red_poplar_2, red_poplar_3, red_poplar_4, yellow_poplar_1, yellow_poplar_2, yellow_poplar_3, yellow_poplar_4

### 26.4 (1)
- `block/`: jukebox_bottom

## Segunda parte: folhas de carvalho pálido e folhelho cinzelado (3 imagens)
- 1.21.4: `block/pale_oak_leaves`
- 1.21.11: `block/pale_oak_leaves`
- 26.4: `block/chiseled_soulshale`

## Luz, clima e tela (13 imagens)
- 1.21.1: `environment/snow`, `misc/credits_vignette`, `misc/forcefield`, `misc/nausea`, `misc/powder_snow_outline`, `misc/shadow`, `misc/vignette`
- 1.21.2: `misc/nausea`
- 1.21.5: `colormap/dry_foliage`, `particle/firefly`
- 1.21.9: `environment/end_flash`, `particle/copper_fire_flame`
- 1.21.11: `environment/celestial/end_flash`
- Fontes: neve = `freezing_*`; borda = `gm_puf_0`; cristais = `ice_crystal`; vaga-lume = `firefly_bush_emissive`; folhas secas = trigo, feno, mel e bloco de ouro da GM; chama de cobre = `copper_bulb_lit`; clarão = `soul_fire_flame`.
- O jogo muda de pasta ou pede `.mcmeta` novo entre versões, por isso `nausea` e `end_flash` aparecem duas vezes.

## Ícones e capas de menu (33 imagens)
- 1.21.1: `gui/sprites/hud/heart/container_blinking`, `gui/sprites/hud/heart/container_hardcore_blinking`, `gui/sprites/icon/chat_modified`, `gui/sprites/icon/checkmark`, `gui/sprites/icon/draft_report`, `gui/sprites/icon/info`, `gui/sprites/icon/link`, `gui/sprites/icon/link_highlighted`, `gui/sprites/icon/search`, `gui/sprites/icon/unseen_notification`, `gui/sprites/icon/video_link`, `gui/sprites/icon/video_link_highlighted`, `gui/sprites/server_list/move_down`, `gui/sprites/server_list/move_down_highlighted`, `gui/sprites/server_list/move_up`, `gui/sprites/server_list/move_up_highlighted`, `gui/sprites/statistics/block_mined`, `gui/sprites/statistics/header`, `gui/sprites/statistics/item_broken`, `gui/sprites/statistics/item_crafted`, `gui/sprites/statistics/item_dropped`, `gui/sprites/statistics/item_picked_up`, `gui/sprites/statistics/item_used`, `gui/sprites/statistics/sort_down`, `gui/sprites/statistics/sort_up`, `gui/sprites/world_list/error`, `gui/sprites/world_list/error_highlighted`, `gui/sprites/world_list/marked_join`, `gui/sprites/world_list/marked_join_highlighted`, `gui/sprites/world_list/warning`, `gui/sprites/world_list/warning_highlighted`, `misc/unknown_pack`, `misc/unknown_server`

## Ajuste da tocha de cobre (1 imagens)
- 1.21.9: `block/copper_torch`

## Extras: Realms, logos, letras e blocos de teste (39 imagens)
- 1.21.1: `font/accented`, `font/ascii_sga`, `font/asciillager`, `font/nonlatin_european`, `gui/presets/isles`, `gui/realms/adventure`, `gui/realms/empty_frame`, `gui/realms/experience`, `gui/realms/inspiration`, `gui/realms/new_world`, `gui/realms/no_realms`, `gui/realms/snapshot_realms`, `gui/realms/survival_spawn`, `gui/realms/upload`, `gui/sprites/icon/invite`, `gui/sprites/icon/new_realm`, `gui/sprites/icon/news`, `gui/sprites/icon/trial_available`, `gui/sprites/notification/1`, `gui/sprites/notification/2`, `gui/sprites/notification/3`, `gui/sprites/notification/4`, `gui/sprites/notification/5`, `gui/sprites/notification/more`, `gui/sprites/player_list/make_operator`, `gui/sprites/player_list/remove_operator`, `gui/sprites/player_list/remove_player`, `gui/sprites/realm_status/expired`, `gui/sprites/widget/slot_frame`, `gui/title/minceraft`, `gui/title/mojangstudios`, `gui/title/realms`
- 1.21.5: `block/test_block_accept`, `block/test_block_fail`, `block/test_block_log`, `block/test_block_start`, `block/test_instance_block`
- 26.3: `gui/realms/friends`, `gui/sprites/icon/trial_available`

## Lanterna de cobre no azul da chama (8 imagens)
- 1.21.9: `block/copper_lantern`, `block/exposed_copper_lantern`, `block/oxidized_copper_lantern`, `block/weathered_copper_lantern`, `item/copper_lantern`, `item/exposed_copper_lantern`, `item/oxidized_copper_lantern`, `item/weathered_copper_lantern`

## Bedrock (0.8.0 a 0.10.0)
O pacote `bedrock/` recebeu as peças desta leva que têm lugar lá, com a mesma arte do Java, e as nove skins num pacote à parte (`bedrock/GM-skins.mcpack`). Lista e o que ficou de fora: `bedrock/LEIA-ME.md`, seção Criação de natal. Falta ver no jogo.
A 0.9.0 fechou o que não era criativo: letras, botões de controle, peças da loja, do Realms e do personagem, livro de receitas (847 arquivos). A 0.10.0 trouxe as 136 ilustrações aprovadas pelo Ilan: bichos da loja, personagens, telas do "Como jogar" e dicas animadas. Para baixar: `bedrock/GM-bedrock.mcpack` e `bedrock/GM-skins.mcpack`.
