# Receita dos quadros (pinturas)

- `kit.py`: a base. `Tela(larg, alt)` desenha em OKLab: formas (`elip`, `poly`, `linha`), `rampa_campo` (degradê entre cores hex da GM), `brilho`, `suave`, `grao` (granulado em traços de 2 px, ±1%) e `moldura` (1 px de madeira tirada dos quadros GM + sombra interna). Termina com `t.img()`.
- `referencia_quadros_gm.png`: quadros originais da GM; de onde saem a moldura e as primeiras paletas.
- Um script por rodada (cada função = um quadro): `op1..op3` (3x3), `r2_4x3`, `r3_3x4`, `r4_4x4`, `r5_2x2`, `r6_pirata` (2x2), `r7_3x2`, `r8_4x2`, `r9_2x2` (jovem adulto), `r11_4x4` (alquimista, cartaz), `r12_grandes` (vista de cima, perspectiva, de costas), `r13_2x4` (só datapack), `r14_3x4` (os do r13 no 3x4), `r15_presente` (caixa 3D projetada de verdade + versões frontais 2x1 e em pé), `r16_bolo_1x1` (bolo de cenoura brasileiro, 1x1), `r17_carrot_cake_uk` (carrot cake britânico, 1x1), `r18_astronauta_1x1` (astronauta em busto com flor laranja), `r19_jardim_1x1` (regador, margarida e abelha), `r20_natureza_2blocos` (lago, árvore no campo, cachoeira), `r21_arvores_1x2` (pinheiro na neve, casa-cogumelo).
- Rodar da pasta `tools/pinturas/`: `python3 r5_2x2.py` → salva os PNGs na pasta atual.
- Escala: 32 px por bloco (2x2 = 64x64). Cores sempre de texturas da GM (rampas via `gm_tools.rampa`).
- Prancha: `gm_tools.prancha_revisao(ref, [opções], nomes=[...], escala=4..6)`.
- **1x1**: `grade15(mapa, pal, fundo)` no kit. Quadro 32x32 com moldura; o desenho é uma grade de 15x15 células de 2x2 px, escrita à mão (uma letra por célula, cada letra = cor GM). Silhueta e contraste de valor primeiro, sem pixel solto, um só destaque, grão só no fundo.
- **2 blocos**: `grade(mapa, pal, fundo)` no kit, mesma lógica do 1x1: 2x1 = 31x15 células, 1x2 = 15x31.
