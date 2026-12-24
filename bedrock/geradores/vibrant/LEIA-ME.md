# GM no Vibrant Visuals (Bedrock)
Só simulação: ninguém abriu no jogo ainda. Alvo: `Mojang/bedrock-samples` 1.26.70.

## Juntar
1. `ferramentas/juntar.py vibrant` copia `para-a-base/` para `pacote/`. Só há arquivos novos, nenhum repete.
2. No `manifest.json`: acrescentar `"capabilities": ["pbr"]` na raiz e subir `min_engine_version` para `[1, 21, 120]`. Sem isso o jogo não usa nada daqui.
3. Os `*_mers.tga` guardam dado, não cor: não otimizar nem converter.

## O que tem
- `textures/**/<nome>.texture_set.json` + `<nome>_mers.tga` para as 3.445 texturas de bloco, item, mob, quadro, partícula e molde (canais: metal, brilho próprio, aspereza, luz que atravessa).
- `local_lighting/`: cor da luz de cada bloco, tirada dos pixels acesos da própria textura da GM (alma = roxo, cobre = azul, tocha e lanterna = laranja).
- `lighting/` e `color_grading/`: os do original, com o nascer e o pôr do sol puxados 35% para o amarelo do nosso sol e o contraste extra reduzido a 40% do que era.
- `pbr/`: fosco para o que não tiver material.

## Decisões
- Sem relevo (normal ou heightmap): a GM já é pintada com luz, e o original também quase não usa.
- Tudo fosco; metal acetinado (70% do metal do original); brilho de verdade só em vidro, água, gelo e gema.
- O que acende segue o desenho da GM, não o do original (`regras.py`, tabela `LUZ`).
- Água, céu e sombras ficam como no jogo.

## Refazer (sempre que uma textura mudar)
`sh montar.sh <pacote> <bedrock-samples> <saida>`. O tamanho do material tem de ser igual ao da textura; `conferir.py` acusa. Prévia: `previa.py <pacote> <entrega> <saida.png>`.
