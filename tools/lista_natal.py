"""Refaz docs/producao-de-natal-arquivos.md: tudo o que entrou ou mudou desde o inicio da producao de natal.
Uso, na raiz do repo: python3 tools/lista_natal.py [commit final]   (padrao: HEAD)
Commit final serve para fechar a lista quando a producao de natal acabar."""
import collections, os, subprocess, sys
INICIO = 'dd77e90f^'   # primeira parte da criacao de natal, 25/12/2026
FIM = sys.argv[1] if len(sys.argv) > 1 else 'HEAD'
PARTES = [('No download do computador (1.21.1)', ['assets/']),
          ('Das versões seguintes do Java, em `proximas/`', ['proximas/']),
          ('No telefone (Bedrock)', ['bedrock/pacote/']),
          ('GM Animada (variação à parte)', ['animada/']),
          ('Protótipos', ['prototipos/']),
          ('Guardados para o Ilan ver', ['pendentes/'])]
TIPOS = ('.png', '.tga', '.gif', '.json', '.properties', '.mcmeta')

def mudou(pasta):
    r = subprocess.run(['git', '-c', 'core.quotepath=off', 'diff', '--no-renames', '--name-status', INICIO, FIM, '--', pasta],
                       capture_output=True, text=True, check=True).stdout
    return [l.split('\t') for l in r.splitlines()]

txt = ['# Produção de natal: lista de arquivos', '',
       'Gerada por `tools/lista_natal.py`: tudo o que entrou ou mudou no repositório desde 25/12/2026. O resumo está em [`PRODUCAO-DE-NATAL.md`](../PRODUCAO-DE-NATAL.md).', '']
for titulo, pastas in PARTES:
    novos = collections.defaultdict(list); n = 0
    for pasta in pastas:
        for tipo, nome in mudou(pasta):
            if tipo == 'D' or not nome.endswith(TIPOS) or '/alternativos/' in nome: continue
            novos[os.path.dirname(nome)].append(os.path.basename(nome) + ('' if tipo == 'A' else ' (refeito)')); n += 1
    txt += [f'## {titulo}: {n} arquivos', '']
    for d in sorted(novos): txt += [f'<details><summary><code>{d}</code> ({len(novos[d])})</summary>', '', ', '.join(f'`{x}`' if '(' not in x else '`' + x.replace(' (refeito)', '` (refeito)') for x in sorted(novos[d])), '', '</details>', '']
    print(titulo, n)
open('docs/producao-de-natal-arquivos.md', 'w', encoding='utf-8').write('\n'.join(txt).rstrip() + '\n')
