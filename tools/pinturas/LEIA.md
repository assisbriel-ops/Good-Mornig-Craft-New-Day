# Receita dos quadros (pinturas)

- `kit.py`: a base. `Tela(larg, alt)` desenha em OKLab: formas (`elip`, `poly`, `linha`), `rampa_campo` (degradê entre cores hex da GM), `brilho`, `suave`, `grao` (granulado em traços de 2 px, ±1%) e `moldura` (1 px de madeira tirada dos quadros GM + sombra interna). Termina com `t.img()`.
- `referencia_quadros_gm.png`: quadros originais da GM; de onde saem a moldura e as primeiras paletas.
- Um script por rodada (cada função = um quadro): `op1..op3` (3x3), `r2_4x3`, `r3_3x4`, `r4_4x4`, `r5_2x2`, `r6_pirata` (2x2), `r7_3x2`, `r8_4x2`, `r9_2x2` (jovem adulto), `r11_4x4` (alquimista, cartaz), `r12_grandes` (vista de cima, perspectiva, de costas), `r13_2x4` (só datapack), `r14_3x4` (os do r13 no 3x4), `r15_presente` (caixa 3D projetada de verdade + versões frontais 2x1 e em pé).
- Rodar da pasta `tools/pinturas/`: `python3 r5_2x2.py` → salva os PNGs na pasta atual.
- Escala: 32 px por bloco (2x2 = 64x64). Cores sempre de texturas da GM (rampas via `gm_tools.rampa`).
- Prancha: `gm_tools.prancha_revisao(ref, [opções], nomes=[...], escala=4..6)`.
