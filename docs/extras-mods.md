# Extras para OptiFine e Polytone (produção de natal, 25/12)

Um pacote só: o jogo sem mod ignora `assets/minecraft/optifine/` e `assets/minecraft/polytone/`. Quem tem um dos dois mods ganha as cores abaixo. Usar **um ou outro**, não os dois juntos (o próprio Polytone avisa que dá conflito).

| mod | na 1.21.1 | o que lê aqui |
|---|---|---|
| OptiFine HD U J1 (final) | sim | pasta `optifine/` |
| Polytone (Fabric, Forge, NeoForge) | sim | pasta `polytone/`; de `optifine/` só o `color.properties` (os mapas têm `polytone_ignore`) |
| Colormatic | não (parou na 1.20.1) | |

**Gerar:** `python3 tools/extras_mods/gerar.py [gm|meio|gelo] [destino]`. **Prancha:** `tools/extras_mods/prancha.py saida.png`. Não editar os arquivos à mão.

## Limitações rastreadas
| limitação | de onde veio | com o mod |
|---|---|---|
| cor da água | 07-12, "cor continua do jogo" | turquesa da GM original, com variação por bioma |
| grama do cerejeiral | 27-11 e 06-12 | verde do nosso colormap |
| grama do pântano e do mangue | 27-11 | musgo GM |
| grama e folha das terras áridas | mesma trava | cores do nosso colormap |
| vitória-régia verde-escura | cor fixa do jogo | verde da GM original |
| ovelhas | cor fixa do jogo | cor das lãs GM (a branca não muda) |
| toquinha dos cães e coleira dos gatos | cor fixa do jogo | cor das lãs GM, **só OptiFine** (no Polytone mexeria no tingimento de couro) |
| gota, portal, micélio, caule novo | cor fixa do jogo | água, portal do Nether, micélio e caule maduro |

**Continuam sem solução aqui:** respingo diferente da chuva na água (02-12); sorteio nos fogos de artifício (03-12). O respingo segue azul, porque é pintado de azul na textura.
**Possível depois, com arte nova:** brilho diferente por encantamento (27-11), partes que brilham no escuro, grama de colheita no bioma de outono da 26.3 (18-12).

Folha do mangue: fica #8DB127, a textura já conta com essa cor.
Falta ver no jogo. A ordem das colunas da grade do OptiFine veio da tabela do código do Polytone; se um bioma sair com a cor de outro, é ali (`ORDEM` no gerador).
