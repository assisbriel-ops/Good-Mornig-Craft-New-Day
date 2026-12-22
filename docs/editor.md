# Editor de texturas

O Gabriel ajusta pixels à mão numa página. Ele diz "abre no editor", edita, clica em **OK, enviar** e diz "pronto". Ninguém baixa nem reenvia arquivo.

- **Link:** https://claude.ai/artifact/9gPDHDT2SuHao9mqqcjWvQ (particular, só ele abre)
- **Slug:** `4648ce05-2f67-4c27-9081-70da2d617ced`
- **Sessão atual:** está sempre no próprio banco, em `editor/sessao` (campos `id`, `chat`, `criadoEm`). Não copiar para cá, porque ela muda a cada envio.
- **Histórico das sessões:** `/mnt/project-files/editor/<sessao>/` guarda a base, a editada e o antes e depois.
- **Código da página:** `docs/editor/pagina.html`. **Ferramenta:** `tools/editor.py`.
- O artefato "Editor de pixel art" atende outro projeto. Não gravar nada lá.

Ferramentas do conector `claude-artifacts`: `db_get`, `db_list`, `db_write_files`.

## Quando ele diz "abre no editor"

1. Ler `editor/sessao` e guardar a `version`. Se for de outra sessão, listar `resultados` com `db_list` (`as_file: true`). Se houver envio dessa sessão sem `<item>.editada.png` na pasta dela, ou mais novo que esse arquivo, aplicar antes com `tools/editor.py aplicar`. Não salvar no pacote uma edição de outro chat: avisar o Gabriel, na resposta, que ela está guardada e de qual chat é.
2. Preparar só as imagens que ele pediu, na nativa:
   `python3 tools/editor.py abrir --chat ajustes-1 assets/minecraft/textures/block/x.png`
   Imagem de prancha ampliada 8 vezes: juntar `--escala 8`. Rodar numa pasta de trabalho fora do repositório, ou usar `--saida`, para o json não entrar no commit.
3. Gravar o json que o comando indicar em `editor/sessao`: `db_write_files`, op `set`, com `ifVersion` igual à `version` lida. Se recusar por versão, outro chat abriu algo no meio: voltar ao passo 1.
4. Mandar o link e dizer o que está aberto.

## Quando ele diz "pronto"

1. Buscar os envios: `db_list` da coleção `resultados`, com `as_file: true`.
2. `python3 tools/editor.py aplicar <sessao> <arquivo salvo>`. A ferramenta confere o tamanho e aplica o diff sobre a mesma base que foi enviada.
3. Se ela avisar de cor neon: é marcação dele, não arte. Trocar conforme ele explicar, e perguntar se ele não explicou.
4. Se ela avisar que a origem mudou depois da abertura: juntar as duas mudanças antes de salvar.
5. Mostrar o `antes-depois.png`. Salvar a nativa seguindo o `CLAUDE.md`. Ampliar só depois, por vizinho mais próximo e fator inteiro.

## Regras

- Uma sessão por vez, e cada envio usa um `id` novo. Os envios antigos ficam guardados por sessão, então trocar não apaga nada.
- Se ele tiver edição não enviada, a página avisa antes de trocar e espera ele escolher.
- Para voltar a uma sessão antiga: gravar de novo o `sessao.json` da pasta dela em `editor/sessao`. A página retoma o que ele já tinha enviado.
- Atualizar a página sempre no mesmo slug, partindo de `docs/editor/pagina.html`, sem mexer em `editor/sessao`. Atualizar recarrega a página aberta, então só com ele avisado.
- `escala: 1` vai sempre no item. Sem isso a página pode achar que uma textura de blocos regulares está ampliada e encolher.
- Imagem que ele abriu do computador volta em `resultados` como PNG inteiro, com item `local-...`. A ferramenta pula essas: perguntar onde ela entra.

## Formato no banco

- `editor/sessao`: `{id, chat, criadoEm, itens: [{id, nome, escala, png}]}`, com `png` em base64. Limite de 256 KiB por envio.
- `resultados/<sessao>__<item>`: `{sessao, item, w, h, alterados, diff: [[x, y, "rrggbbaa"], ...], png, enviadoEm}`. Acima de 3.000 pixels, `diff` é nulo e `png` traz a imagem inteira.
- `editor/retorno`: aviso do último envio, `{sessao, itens, enviadoEm}`.
