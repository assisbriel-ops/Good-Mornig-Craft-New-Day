# Auditoria: o que falta para o Minecraft Java 26.4.1

Atualizada em 25/12/2026, com a leva "Criação de natal". Planilha com prévias: `auditoria-26.4.1.xlsx`. Nada foi visto no jogo ainda.

| Categoria | Pronto | Não precisa | Aguardando aprovação | Criar | Total |
|---|---|---|---|---|---|
| Blocos | 1309 | 4 | 2 | 5 | 1320 |
| Itens | 839 | 0 | 0 | 0 | 839 |
| Mobs e entidades | 780 | 0 | 0 | 0 | 780 |
| Partículas | 283 | 22 | 0 | 2 | 307 |
| Efeitos | 41 | 0 | 0 | 0 | 41 |
| Quadros | 52 | 0 | 0 | 0 | 52 |
| Mapas | 42 | 0 | 0 | 0 | 42 |
| Telas e menus | 511 | 4 | 0 | 59 | 574 |
| Céu e tela | 19 | 0 | 0 | 11 | 30 |
| Skins padrão | 2 | 0 | 0 | 16 | 18 |
| Letras | 1 | 0 | 0 | 4 | 5 |
| Outros | 0 | 2 | 0 | 0 | 2 |
| **Total** | **3879** | **32** | **2** | **97** | **4010** |

## Aguardando aprovação (2)

- **Blocos:** Folhelho das Almas Cinzelado (1): criação de natal · `block/chiseled_soulshale`
- **Blocos:** Folhas de Carvalho Pálido (1): criação de natal · `block/pale_oak_leaves`

## Criar (97)

- **Blocos:** Blocos de teste (só para criadores de mapa) (5): pouca prioridade · `block/test_block_accept` …
- **Partículas:** Chama da tocha de cobre (1): azul, como a nossa tocha · `particle/copper_fire_flame`
- **Partículas:** Vaga-lume voando (1): cores do nosso arbusto · `particle/firefly`
- **Telas e menus:** Logos e capa de mundo plano (3): opcional · `gui/presets/isles` …
- **Telas e menus:** Realms: capas, avisos e ícones (25): opcional, só para quem usa Realms · `gui/realms/adventure` …
- **Telas e menus:** Contorno do coração piscando (1): hoje igual ao do Vanilla · `gui/sprites/hud/heart/container_blinking`
- **Telas e menus:** Iconezinhos de menu: busca, link, vídeo, informação (10) · `gui/sprites/icon/chat_modified` …
- **Telas e menus:** Lista de mundos e servidores: setas e avisos (10) · `gui/sprites/server_list/move_down` …
- **Telas e menus:** Ícones da tela de estatísticas (9) · `gui/sprites/statistics/block_mined` …
- **Telas e menus:** Moldura de slot do Realms (1): opcional · `gui/sprites/widget/slot_frame`
- **Céu e tela:** Cor das folhas secas por bioma (1) · `colormap/dry_foliage`
- **Céu e tela:** Clarão do céu do End (1) · `environment/celestial/end_flash`
- **Céu e tela:** Neve caindo (1): hoje é a do Vanilla · `environment/snow`
- **Céu e tela:** Escurecido dos créditos (1) · `misc/credits_vignette`
- **Céu e tela:** Barreira da borda do mundo (1) · `misc/forcefield`
- **Céu e tela:** Tela do enjoo (1) · `misc/nausea`
- **Céu e tela:** Tela congelando (1) · `misc/powder_snow_outline`
- **Céu e tela:** Sombra dos bichos no chão (1) · `misc/shadow`
- **Céu e tela:** Capa de pacote sem imagem (1) · `misc/unknown_pack`
- **Céu e tela:** Capa de servidor sem imagem (1) · `misc/unknown_server`
- **Céu e tela:** Escurecido nos cantos da tela (1) · `misc/vignette`
- **Skins padrão:** Skins padrão do jogador (8 personagens, 2 braços) (16): opcional · `entity/player/slim/alex` …
- **Letras:** Letras: acentos, línguas europeias, runas da mesa e dos illagers (4): opcional · `font/accented` …

## Não precisa (32)

- **Blocos:** Texturas internas que o jogo não mostra (4) · `block/bell_side` …
- **Partículas:** Partículas que a GM já troca por outras próprias (ou que o jogo não usa) (22): fumaça da fogueira, estouro de bolha, conduíte, infestação · `particle/big_smoke_0` …
- **Telas e menus:** Imagens vazias (transparentes) no próprio jogo (4) · `block/redstone_dust_overlay` …
- **Outros:** Peças técnicas do jogo, sem desenho (2) · `effect/dither` …

## Conferir no jogo

- Escudo: na 1.21.1 é um modelo próprio; da 1.21.4 em diante o jogo pede `items/shield.json`. Sem ele, valem as imagens novas do escudo.
- Lã da ovelha tosquiada e capa de couro do cavalo: a segunda camada fica vazia de propósito.
- `gui/sprites/social_interactions/background`: sem o arquivo de esticar que o Vanilla tem.

## Para montar o pacote da 26.4.1

Juntar as pastas de `proximas/` na ordem das versões, por cima do pacote atual, conferir os modelos próprios da GM e usar `pack_format` 104.
