# Próximas versões (fora do pacote 1.21.1)

Peças prontas para versões depois da 1.21.1. Não entram no download. Quando o pacote mudar de versão, copiar a pasta `assets/` da versão para a raiz.

## 1.21.2
- Sacos coloridos (`item/<cor>_bundle`, 16): saco GM tingido inteiro com a lã média da cor (dose 0,5).
- Saco aberto (`item/bundle_open_back` / `_front` + as 16 cores): saco GM esticado para 16 px, boca reta na linha 8, dentro 16% mais escuro. O item escolhido aparece entre o fundo e a frente.
- Caixinha de descrição de todos os itens (`gui/sprites/tooltip/background`, `frame`): fundo dos efeitos GM sem o baixo relevo, esticando com a gradação; sem moldura roxa.
- Contêiner do saco (`gui/sprites/container/bundle/*`): barra no padrão da barra de chefe GM, 5 px na base, vazada (azul enchendo, vermelho cheio); slots = slot genérico GM. Falta ver no jogo.

## 1.21.5
- Galinhas (`entity/chicken/*`): temperada = pata branca (creme da lã da ovelha GM, olhos nos lados, sem a barbela vermelha, bico e pés do pato-real); quente = pato-real (o `entity/chicken` atual); fria = pato-de-cauda-longa (branco, faixa escura no peito, risca no dorso, escapulares brancas em diagonal nas asas, bochecha castanha, bico cinza com faixa rosa, rabo fino). Topete da fria transparente. Falta ver no jogo.
- Ovos (`item/blue_egg`, `item/brown_egg`): ovo GM com a cor mudada. Azul = matiz da lã azul-clara GM, saturação −55%, claridade −1%. Marrom = ovo tingido com a lã marrom GM (dose 0,25): claridade −14%, saturação +42%.
- Arbusto de vaga-lumes (`block/firefly_bush`, `item/firefly_bush`): taboa do brejo (3 juncos com cabeça marrom; a da direita presa pelo outro lado do caule). Verdes da azaleia GM (base no verde do mirtilo), marrom do arbusto seco GM. `firefly_bush_emissive`: 6 vaga-lumes piscando em 10 quadros (frametime 3), em 3 níveis da pedra luminosa GM (#AF8041, #FEC249, #FEE98A).
- Porcos (`entity/pig/*`, 64x64, desenho na metade de cima): temperado = porco rosa GM; quente = javali (revisado: faces com a mesma pelagem, luz de cima, barriga marrom-escura); frio = porco cinza.
- **Ajustar depois, com calma, na prancha:** os porcos foram salvos no molde antigo, só passados para 64x64. Falta conferir o encaixe no 1.21.5 (o porco frio ganhou uma camada de pelo, que ficou vazia). As vacas mudaram de modelo no 1.21.5 e estão em `a-adaptar/entity/cow/` no molde antigo (temperada = holandesa, quente = caramelo, fria = marrom malhada): precisam ser redesenhadas no molde novo.

## 1.21.6
- Ghast feliz (`entity/ghast/happy_ghast`, 128x128): pele e tentáculos do ghast GM no molde novo (pixel dobrado, mesma densidade do ghast). Rosto no jeito da lua GM: pálpebra 4 px + pupila 2x2 centrada, olheira leve (35% da antiga), sorriso 1 px mais baixo, sombra da boca mantida.
- Ghast feliz bebê (`happy_ghast_baby`, 64x64): rosto do adulto com boca 2 px menor, bochechas 2x2 na frente (lã rosa GM #ED9494, 45%); pontas das patas rosadas em 4 degraus de pixel com grão (até 40%). Corpo de dentro (metade de baixo) = mesma pele, fica escondido.
- Ghast seco (`block/dried_ghast_hydration_0-3_*`): corpo 10x10 por face (canto do arquivo 16x16), pele do ghast GM mais escura embaixo, clareando por estágio. Rosto: 0 olhos em X + boca reta; 1 olhos retos + biquinho 2x2; 2 olhos fechados + sorriso; 3 olhos da lua + sorriso (cara do bebê, sem bochecha). Patinhas = pele no escuro da base.
- Arreios (`entity/equipment/happy_ghast_body/*_harness`, 128x128, resolução do jogo): **cada cor é um chapéu diferente**, cada um com seus óculos. Chapéu de aba larga não funciona (o arreio é uma caixa só; aba pintada vira tapete): só chapéus sem aba ou variações do aviador. Pode ser maior atrás. Feitos: marrom = aviador; verde = soldado; amarelo = capacete de obra (lã amarela GM, nervura, visor claro); ciano = touca de natação listrada (lã ciano GM, óculos azuis); laranja = capacete de resgate de montanha (lã laranja GM, faixa refletiva, respiros, jugular, máscara clara); vermelho = gorro de Natal (lã vermelha GM, pelo da lã da ovelha GM, ponta cai pela lateral direita até o pompom, aro dourado sem lente); cinza = detetive (lã cinza GM puxada para a preta, orelheiras no recorte do aviador, monóculo dourado); cinza-claro = boina (lã cinza-clara GM clara, óculos quadrados pretos); roxo = fez (lã roxa GM, cordão e borla pretos na lateral esquerda, meia-lua dourada). Óculos guardados para depois em `inbox/` (rosa aro dourado, escuros de praia). Rosa (laço) em aberto. Faltam 7. Código e prévia em cubo: `tools/arreios_ghast/`.
- Cordas (`happy_ghast_ropes`): combinado = corda do laço GM + argolas no ouro da barrinha GM. Ainda não feitas.
- **Revisar depois:** topo do ghast (e do feliz) e do ghast seco, para emendar melhor com as laterais.
