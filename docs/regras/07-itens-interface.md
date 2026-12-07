# 7. Itens e interface

- Os itens são pintados (~45 cores), claros, de pouco contraste, um pouco menores e menos saturados que o vanilla. Sem pixel abaixo de L 0,30. A borda fica só 0,02 mais escura que o miolo.
- **Armaduras = figurino:** o couro é o explorador; o ferro, o cavaleiro cruzado; o ouro, o rei (tecido vermelho, enfeite dourado); o diamante, o cristal; a netherite, o samurai de laca vermelha.
- Ferramentas: o cabo conta a história (ferro com amarração vermelha; ouro com joia vermelha).
- Os corantes são frascos de nanquim. Os monstros viram pedaços em caricatura (carne podre = pedaço de rosto).
- **Interface = o caderno do explorador:** papel envelhecido (L 0,54, h 60), polaroide, desenho à mão em nanquim. A hotbar é feita de círculos escuros com anel dourado. Botões: pedra = desativado, madeira = normal, madeira clara = sob o mouse.
- O "contorno preto de 1 px" dos ícones antigos é do vanilla. **O idioma da GM nos ícones é o dos itens:** sem contorno, pintado.

## Partículas (tiradas das `gm_*` já aprovadas; 03/12)
- **Brancas, com sombra cinza puro:** #FFFFFF / #E8E8E8 / #D2D2D2. O jogo pinta por cima quando a partícula tem cor própria (poção, pó, fogos, nota).
- Cor própria só quando o jogo não pinta e a cor conta a história (água #93BDDC–#B8D5FF, bravo #892222–#C64343).
- Pixel da mesma escala das vanilla: 8x8 nas pequenas; grandes no tamanho vanilla (grito 13, rajada 32). Nunca o dobro (16x16 com desenho miúdo).
- Formas simples, poucos quadros, sem contorno escuro.

## Setas (07/12, Gabriel)
- **Setas GM de verdade na GM original são só 3:** a 4 (seta curva da bancada, marca d'água de nanquim, ponta aberta), a 5 (">" de nanquim da bigorna) e a 14 (setas de página do livro). Também são GM, mas não são setas: 6 (X de erro da bigorna), 20 (barra de XP), 21 (seletor da hotbar) e 22 (rolagem do criativo). Recortes em `docs/referencias/setas-gm/`.
- Todo o resto da GM original em matéria de seta é **vanilla recolorido** (só a cor mudou, forma idêntica): fornalha, alto-forno, poções, aldeão, pacotes, estatísticas, sinalizador, sinal. Não usar como base.
- Toda seta nova **deriva da 4 e da 5** (principalmente): girada, cortada, reduzida, aumentada, ajustada, mas com o desenho delas (ponta idêntica, traço e cor de nanquim delas).
