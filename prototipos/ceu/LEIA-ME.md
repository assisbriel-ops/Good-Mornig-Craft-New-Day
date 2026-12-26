# Céu (protótipo, fora do download)

🎄 Produção de natal ([resumo](../../PRODUCAO-DE-NATAL.md)).

Aprovado em 26/12: **Aquarela**. Só funciona com OptiFine ou outro mod de céu compatível.

- `aquarela/amanhecer`, `dia`, `tarde`, `noite`: o céu parado, 768x512 (6 faces no formato do OptiFine).
- `aquarela/estrelas`: camada transparente que gira com a lua (Via Láctea e estrelas em espiral do `entity/end_portal`).
- `aquarela/amostra`: simulação, não é foto do jogo.
- `gerar_ceu.py` desenha tudo (estilo 1) em `/tmp/ceu`; `simular_cena.py` monta a prancha.
- Cores: quadros `lowmist`, `passage` e `endboss`, lãs, `blue_ice` e `crying_obsidian`.

Para entrar no pacote: `assets/minecraft/optifine/sky/world0/sky1..5.png` + `.properties`, `blend=alpha`. Céus com `rotate=false`; estrelas com `rotate=true`. Horários: amanhecer 4:00/5:10/7:30, dia 5:40/7:00/18:40, tarde 16:50/18:00/20:00, noite e estrelas 18:50/20:00/5:10 (começa a aparecer / cheio / sumiu).
Falta: ver no jogo e a aurora dos lugares de neve.
