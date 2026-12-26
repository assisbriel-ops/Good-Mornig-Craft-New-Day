# Interface da GM no Bedrock: base comum

Alvo: Bedrock atual (JSON UI de `Mojang/bedrock-samples`, branch main), com a arte da nossa 1.21.1. Só o perfil Clássico de interface por enquanto. Ninguém testou no jogo ainda: tudo é simulação.

## Quem mexe onde (o último a salvar vence, então cada um só no seu)
- `pacote/` é o pacote único. Cada frente cria **só** `pacote/ui/<tela>_screen.json` (mesmo nome do original) e `pacote/textures/ui/gm/<tela>/`.
- Só a frente dos fornos mexe em: `manifest.json`, `ui/_ui_defs.json`, `ui/gm_base.json`, `ui/ui_common.json`, `ferramentas/` e nas texturas soltas de `textures/ui/`. Precisa de algo ali? Peça a ela.
- Prévia de cada tela em `previas/<tela>.png`.

## Receita
1. Fundo = recorte da pintura do Java (`gui/container/x.png`), no tamanho do painel, com os espaços já pintados.
2. No JSON da tela, mudar só o necessário, por caminho (`"painel/filho": {...}`). Não copiar o arquivo original inteiro. Só dá para entrar em filhos escritos ali dentro, não nos que vêm por `@referência`.
3. Trocar o fundo: `"x/common_panel": {"$dialog_background": "gm.fundo", "$gm_fundo": "textures/ui/gm/<tela>/fundo"}`.
4. Esconder o inventário e a barra originais com `"ignored": true` e inserir (`modifications` / `insert_back`) `{"gm_inventario@gm.inventario": {}}` e `{"gm_barra@gm.barra": {}}`. Posição padrão 7,83 e 7,141; mudar com `$gm_inventario_pos` e `$gm_barra_pos`.
5. Espaços da tela: `"$background_images": "gm.espacos"` (transparente, só mostra a seleção) ou `"gm.espacos_receita"` (também mostra receita inválida; usa `#container_item_background`, só onde o original já usa).
6. Mover os espaços para cima dos pintados: posição Java do item menos 1 = posição da célula 18x18.

Exemplo pronto: `pacote/ui/furnace_screen.json`.

## Conferir
`python3 ferramentas/simular.py furnace.right_panel 176 166 /tmp/x.png --itens ingredient_item=coal --posicoes ingredient_item`
Para com ERRO se um caminho não existir no original.

## O que a base já troca no jogo todo
Moldura padrão (`dialog_background_opaque`) e quadradinhos (`cell_image*`) já são da GM, então tela sem pintura própria não fica cinza.

## Livro de receitas (pronto para reusar)
Peças em `textures/ui/gm/livro/`: `pagina` (146x166), `aba`, `aba_escolhida`, `filtro_*` (forno) e `filtro_bancada_*` (26x16), `trilho`, `puxador`. Elementos `gm.vazio`, `gm.livro_trilho`, `gm.livro_puxador`. Copiar o jeito dos trechos `recipe_book_panel/bg`, `top_tab`, `filter_toggle`, `scroll_panel` e `tab_content/...` de `ui/furnace_screen.json`. O campo de busca (`edit_box_indent`) e a lombada (`recipe_back_panel`) já são trocados no jogo todo.

## Texturas soltas reservadas para a frente de efeitos e conquistas
`*_effect`, `hud_mob_effect_background`, `hud_mob_ambient_effect_background`, `greyBorder`, `achievements_pause_menu_icon` (em `textures/ui/`), e os `ui/mob_effect_screen.json` e `ui/toast_screen.json`.

Também na base, a pedido do armazenamento: `redstone_arrow_powered` e `redstone_arrow_unpowered` (fabricador).

## Botões (já na base)
Vieram de `botoes/para-a-base/`: botões, chaves, caixas, bolinhas, barra deslizante, fechar, rolagem, farol e abas, mais `ui/ui_template_{buttons,toggles,tabs}.json`. Para mudar, falar com a frente dos botões, que regera, e a dos fornos copia.

## Segunda leva: `hud/`, `menu/`, `icones/`, `jogo/`  (juntada em 24/12)
Cada frente entrega em `<frente>/para-a-base/`, espelhando as pastas de `pacote/` (`ui/`, `textures/ui/`), sem gravar direto em `pacote/`, e avisa a frente dos fornos. Ela junta com `ferramentas/juntar.py <frente>` (para se houver nome repetido) e refaz o arquivo com `ferramentas/empacotar.py`. Arrumação do celular (`*_pocket`) fica para depois.

`ui/ui_common.json` do pacote junta trechos do menu e do jogo (`storage_bar`): não substituir pelo arquivo de uma frente só.

## Terceira leva: celular, blocos, itens, mobs, conteúdo novo
Continua sendo um pacote só (`pacote/`). Cada frente entrega em `interface-bedrock/<frente>/para-a-base/`, espelhando as pastas do Bedrock (`textures/blocks`, `textures/items`, `textures/entity`, `ui/`...), com os nomes **do Bedrock**, e avisa a frente dos fornos, que junta, refaz o `.mcpack` e salva no repositório em `bedrock/`.
- Só os nomes que existem em `Mojang/bedrock-samples` (branch main). Textura com nome errado é ignorada pelo jogo sem avisar: conferir contra o original.
- Arquivos que várias frentes tocam (`textures/terrain_texture.json`, `item_texture.json`, `flipbook_textures.json`, `blocks.json`, `ui/ui_common.json`): não entregar inteiros. Entregar só as chaves mudadas em `<frente>/juntar/<mesmo caminho>.json`.
- Não mexer em `.geo.json`, `entity/` nem `render_controllers/` sem necessidade. Se precisar, dizer por quê.
- Guardar o gerador em `<frente>/montar.py` e a prévia em `previas/`.

## Antes de publicar
`ferramentas/empacotar.py` confere e monta; `ferramentas/auditar.py` procura no arquivo final o que costuma quebrar (nomes, herança de telas, blocos sem textura). Em 24/12, na 0.5.0: só avisos conhecidos (png e tga juntos existem também no original; tiras de animação mais longas têm entrada no flipbook).

## Vibrant Visuals (0.7.0)
`textures/**/*_mers.tga` e `*.texture_set.json`, `lighting/`, `color_grading/`, `local_lighting/` e `pbr/` vêm de `vibrant/` (gerador próprio). Se uma textura mudar de tamanho, refazer com `vibrant/montar.sh`. O manifest tem `"capabilities": ["pbr"]` e versão mínima 1.21.120.

## Criação de natal (0.8.0, 25/12)
Produção de natal: a arte nova do Java levada para cá. `natal/montar.py` roda **por último**, por cima de `blocos/`, `itens/`, `mobs/`, `jogo/` e `revisao/`, porque troca peças que elas desenharam pelas aprovadas no Java. Depois dele, refazer `vibrant/montar.sh`.
- Entraram: tocha, chama e lanternas de cobre no azul novo (a chama fica nas casas verdes de `particle/particles.png`), folhas de carvalho pálido, folhelho cinzelado, prateleira, barcos e placas das madeiras novas, alçapão de choupo, folhas secas, clarão do End, enjoo, tela congelando (`ui/frozen_effect`), neve, armadura de cobre de bebê, abelhinhas, capas de mundo, pacote e Realms sem foto, Alex.
- `GM-skins.mcpack`: as nove skins, braço largo e fino, num pacote de skins à parte, porque as do próprio jogo são fechadas.
- Sem lugar no Bedrock: blocos de teste, sombra, vinheta e borda do mundo (o jogo desenha sozinho), ícones de estatísticas e telas do Realms (interface fechada). Letras: não conferido se o jogo aceita, ficaram de fora.

## O resto (0.9.0, 25/12, produção de natal)
`resto/montar.py` roda por último e só preenche nome que nenhuma frente fez: mesmo desenho e claridade do jogo, nas cores da GM (madeira e papel nos cinzas; lã, ouro e tábua nas cores), e arte do Java onde há par. `resto/letras.py` faz `font/default8.png` (casas de 8x8; maiúscula com acento fica mais baixa) e `font/ascii_sga.png`.
Conta: a lista do jogo (1.26.70) tem 5.126 imagens; o pacote cobre 4.745. Das 381 que ficam:
- 117 são máscara lisa (branco ou preto) que o jogo pinta sozinho, 30 têm função técnica (calibração, mapas de cor iguais ao Java), 33 são sobras de versões antigas e 6 já vêm estragadas no original.
- 59 são marcas (Xbox, Realms, parceiros, letreiros da loja).
- 136 são ilustrações e personagens (dicas animadas, "Como jogar", bichos da loja, Alex e Steve posando): pedem arte nova.
Fechado a pacotes (Ore UI): jogar, criar e editar mundo, quase todas as configurações, perfil, conquistas, morte, dormir, Realms e a página principal da loja. O resto da loja e o provador têm peças prontas aqui; falta ver no jogo se ele aceita.

## Artes de natal (0.10.0, 25/12)
As 136 ilustrações que faltavam, aprovadas pelo Ilan em 25/12: bichos da loja e personagens (`natal-loja/`), telas do "Como jogar" (`natal-como-jogar/`, em 4x o tamanho do jogo) e dicas animadas e sobras (`natal-dicas/`). O pacote cobre agora 4.881 das 5.126 imagens do jogo; as 245 restantes são marcas (59) e peças que não precisam mudar (186).

## Refino do telefone (0.11.0, 25/12)
Primeiro teste no jogo, no celular do Ilan. `refino/montar.py PACOTE ORIGINAIS` roda por último, depois das outras frentes:
- mira sem quadrado (o jogo soma a cor até do pixel transparente; agora transparente é sempre 0,0,0);
- botões, campos e barras que esticam ficaram lisos no sentido em que esticam, com o canto inteiro;
- papel, chapa, pedra do fim, madeira e fios refeitos sem marcas de espaço nem emendas;
- caixa marrom que sobrava atrás do inventário em cinco telas foi retirada.

## Ajustes dos mobs (`geradores/ajustes-mobs/`)
`montar.py <pacote> <bedrock-samples/resource_pack>` roda por último, depois do vibrant, e **uma vez só** por pacote novo: tira do modelo as peças que a GM deixou vazias, vira os baús de burro, mula e lhama para fora, põe o golem de cobre lâmpada e sobe a abertura do shulker em 2 pixels. Só o passo do shulker pode repetir: `montar.py <pacote> <resource_pack> shulker`. O `pacote/` do repositório já passou por ele. O camelo, o camelo ressecado, o cordeirinho, o náutilo, o devastador e o filhote do farejador vêm dos aprovados do Java.

## Interface aprovada no telefone (0.11.7, 26/12)
Depois de `refino/montar.py`, nesta ordem, cada um com `PACOTE ORIGINAIS` (podem repetir):
- `refino/telefone.py`: sem o risco nos painéis (imagem esticada pede `"keep_ratio": false`), telas acima do escurecido do mundo, barra de rolagem fina, cortador de pedra e suporte de poções sem a sombra de canto;
- `refino/abas.py`: a aba é só a pedra lisa; o círculo é uma imagem à parte, de tamanho fixo, sempre redondo;
- `refino/polimento.py`: títulos em marrom escuro, sinalizador redesenhado, ejetor, funil, fabricador e ferraria mais claros.
- `refino/menu.py PACOTE CAMAS_DO_JAVA` (0.11.18): miolo dos painéis cheio (o cenário não aparece mais na tela de carregando), botões do menu sem contorno preto e ícones das camas em pé. A moldura do Marketplace vem na imagem da loja.

## Partículas (0.11.19, 26/12)
`geradores/particulas/montar.py PACOTE ORIGINAIS REPO` roda por último, depois de `itens/`, `natal/` e `vibrant/`, e pode repetir. Os `particles/*.json` são cópias do original em que só o desenho muda: se o jogo atualizar uma partícula, rodar de novo com os originais novos. Prévias em `previas/particulas.png` (a 17 foi trocada pela opção 1 de `previas/particulas-fogo.png`).
