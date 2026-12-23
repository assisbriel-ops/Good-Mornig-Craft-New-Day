# Bancada de Texturas (o editor)

O Gabriel ajusta pixels à mão na Bancada, a página que ele criou para a GM. Ele diz "abre no editor", edita, clica em **OK, enviar** e diz "pronto". Ninguém baixa nem reenvia arquivo.

- **Link:** https://claude.ai/artifact/7HTeLxrUXsvaRZJwFXSw7K (particular, só ele abre)
- **Slug:** `32e326f2-ff73-4a37-ba06-df5e156eeb8e`
- **Celular:** o mesmo link com `#celular` no fim abre a versão simples, de toque, com barras verde-azuladas. A fila é a mesma do computador. Em telefone ela liga sozinha.
- **Fila:** coleção `fila` do banco. Cada documento é uma aba. Vários chats usam ao mesmo tempo.
- **Histórico das sessões:** `/mnt/project-files/editor/<sessao>/` guarda a base, a editada e o antes e depois.
- **Código da página:** `docs/bancada/pagina.html`. **Ferramenta:** `tools/editor.py`.
- Não usar: "Editor de texturas GM" (cópia aposentada em 22/12) e "Editor de pixel art" (atende outro projeto).

Ferramentas do conector `claude-artifacts`: `db_list`, `db_write_files`, `db_write`.

## Quando ele diz "abre no editor"

Abrir é sempre **somar** na fila. Nunca tirar nem trocar o que outro chat colocou.

1. Ver a fila com `db_list` da coleção `fila`. Se a mesma textura já estiver lá, não abrir de novo: avisar o Gabriel.
2. Preparar só as imagens que ele pediu, na nativa:
   `python3 tools/editor.py abrir --chat ajustes-1 --saida <pasta de trabalho> assets/minecraft/textures/block/x.png`
   Se ele disser que está no celular, juntar `--onde celular`. Se não disser onde está, vale computador, sem perguntar.
   Imagem de prancha ampliada 8 vezes: juntar `--escala 8`. A pasta de trabalho fica fora do repositório, para os json não entrarem no commit.
3. Gravar os json nos caminhos `fila/...` que o comando indicar: `db_write_files`, op `set`, sem `ifVersion`, porque são documentos novos.
4. Mandar o link que o comando mostrar (o do celular já sai com `#celular`) e dizer o que entrou na fila.

## Quando ele diz "pronto"

1. Buscar os envios: `db_list` da coleção `resultados`, com `as_file: true`.
2. `python3 tools/editor.py aplicar <sessao> <arquivo salvo>`. A ferramenta confere o tamanho e aplica o diff sobre a mesma base que foi enviada.
3. Se ela avisar de cor neon: é marcação dele, não arte. Trocar conforme ele explicar, e perguntar se ele não explicou.
4. Se ela avisar que a origem mudou depois da abertura: juntar as duas mudanças antes de salvar.
5. Mostrar o `antes-depois.png`. Salvar a nativa seguindo o `CLAUDE.md`. Ampliar só depois, por vizinho mais próximo e fator inteiro.
6. Depois de salvar, tirar da fila só o que foi aplicado: a ferramenta lista os caminhos. Usar `db_write`, op `delete`, com o `ifVersion` lido na fila. O que ele não enviou continua lá, esperando.

O **OK, enviar** manda tudo que ele mexeu, de todos os chats. Cada chat aplica só os envios da própria sessão e deixa os outros para os seus donos.

## Regras

- Não escrever mais em `editor/sessao`: era o jeito antigo, de uma sessão só, que tirava uma imagem para pôr outra. Se um chat escrever lá, a página passa as imagens para a fila.
- Só o dono tira da fila: o chat que abriu, depois de aplicar, ou o Gabriel, no × da aba.
- Se um chat desistir de uma imagem ou abrir uma versão nova dela, tira a antiga, mas só se ela não tiver envio.
- O que ele mexe e não envia fica guardado no navegador dele, e volta quando ele reabre a página.
- Para recolocar algo na fila: gravar de novo o `....fila.json` da pasta da sessão.
- Atualizar a página sempre no mesmo slug, partindo de `docs/bancada/pagina.html`, sem mexer na `fila`. Atualizar recarrega a página aberta, mas o que ele não enviou volta sozinho.
- Cada imagem abre numa aba própria. A aba "Minha mesa" é dele: não passa pelo banco e não se mexe nela.
- O modo sai sozinho da ferramenta: animação (16 de largura com `.mcmeta`), mob (64x64 ou 64x32 em `entity/`) ou bloco (qualquer outro tamanho). Tamanho e número de quadros são fixos na aba.
- Volta só o que está dentro do contorno da imagem, com as camadas visíveis juntas. O que ele deixar em volta, como blocos vizinhos, não volta.
- Celular e computador podem ficar abertos juntos: o envio de um aparece no outro e soma com o que estiver sendo feito. O que ainda não foi enviado fica só no aparelho onde ele mexeu.

## Formato no banco

- `fila/<sessao>__<item>`: `{sessao, chat, criadoEm, ordem, onde, id, nome, arquivo, modo, ticks, molde, png}`, com `png` em base64 e limite de 256 KiB. `ticks` só em animação, `molde` (`humano` ou `aldeao`) só em mob.
- `resultados/<sessao>__<item>`: `{sessao, item, w, h, alterados, diff: [[x, y, "rrggbbaa"], ...], png, enviadoEm}`. Acima de 3.000 pixels, `diff` é nulo e `png` traz a imagem inteira.
- `editor/retorno`: aviso do último envio, `{itens: [{sessao, item}], enviadoEm}`.
