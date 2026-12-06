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
