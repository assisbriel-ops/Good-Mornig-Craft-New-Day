#!/usr/bin/env python3
"""Bancada de Texturas: prepara as imagens para a bancada e aplica o que voltou.
Protocolo completo em docs/editor.md.

  python3 tools/editor.py abrir --chat ajustes-1 caminho/a.png [caminho/b.png ...]
  python3 tools/editor.py aplicar <sessao> resultado.json [resultado2.json ...]
"""
import argparse, base64, datetime, io, json, re, sys
from pathlib import Path
import numpy as np
from PIL import Image

PASTA = Path('/mnt/project-files/editor')
REPO = Path(__file__).resolve().parent.parent
NEON = {'ff0000', 'ffff00', '0000ff', '00ff00', 'ff8000', 'ff00ff'}  # marcadores da bancada
LINK = 'https://claude.ai/artifact/7HTeLxrUXsvaRZJwFXSw7K'
LIMITE = 250_000  # o banco aceita até 256 KiB por documento


def ler(p):
    return np.array(Image.open(p).convert('RGBA'))


def png(a):
    b = io.BytesIO()
    Image.fromarray(a, 'RGBA').save(b, 'PNG')  # sai limpo, sem metadados
    return b.getvalue()


def limpo(t):
    return re.sub(r'[^\w-]', '_', t)


def como_abrir(p, w, h):
    """Diz à Bancada em que modo a imagem entra: bloco, animacao ou mob."""
    m = p.with_name(p.name + '.mcmeta')
    if w == 16 and h % 16 == 0 and h > 16 and m.exists():
        an = json.loads(m.read_text()).get('animation')
        if an is not None and an.get('width', 16) == 16 and an.get('height', 16) == 16:
            return {'modo': 'animacao', 'ticks': int(an.get('frametime', 1))}
    if 'entity' in p.parts and (w, h) in ((64, 64), (64, 32)):
        c = '/'.join(p.parts[p.parts.index('entity') + 1:])
        if re.match(r'(villager/|illager/|zombie/zombie_villager|zombie_villager/|wandering_trader)', c) and h == 64:
            return {'modo': 'mob', 'molde': 'aldeao'}
        if re.match(r'(player/|zombie/|skeleton/)', c):
            return {'modo': 'mob', 'molde': 'humano'}
        return {'modo': 'mob'}
    return {'modo': 'bloco'}


def abrir(a):
    agora = datetime.datetime.now(datetime.timezone.utc)
    sessao = limpo(a.chat) + '-' + agora.strftime('%Y%m%d-%H%M%S')
    itens, guia, vistos = [], [], set()
    for c in a.imagens:
        p = Path(c).resolve()
        arr = ler(p)
        if a.escala > 1:
            k = a.escala
            peq = arr[::k, ::k]
            if arr.shape[0] % k or arr.shape[1] % k or not np.array_equal(peq.repeat(k, 0).repeat(k, 1), arr):
                sys.exit(f'{p.name}: não é uma ampliação exata de {k}x. Use a nativa.')
            arr = peq.copy()
        i = base = limpo(p.stem)
        n = 2
        while i in vistos:
            i, n = f'{base}-{n}', n + 1
        vistos.add(i)
        dados = png(arr)
        origem = str(p.relative_to(REPO)) if p.is_relative_to(REPO) else str(p)
        itens.append({'id': i, 'nome': i, 'arquivo': p.stem, **como_abrir(p, arr.shape[1], arr.shape[0]),
                      'png': base64.b64encode(dados).decode()})
        guia.append({'id': i, 'origem': origem, 'escala': a.escala, 'dados': dados})
    docs = [(limpo(f"{sessao}__{x['id']}"), json.dumps(
        {'sessao': sessao, 'chat': a.chat, 'criadoEm': agora.isoformat(), 'ordem': n, 'onde': a.onde, **x}, ensure_ascii=False))
        for n, x in enumerate(itens)]
    for (_, doc), x in zip(docs, itens):
        if len(doc.encode()) > LIMITE:
            sys.exit(f"{x['id']}: imagem grande demais para o banco.")
    d = PASTA / sessao
    envio = Path(a.saida or '.').resolve() / sessao
    for q in (d, envio):
        q.mkdir(parents=True)
    for g in guia:
        (d / f"{g['id']}.base.png").write_bytes(g.pop('dados'))
    (d / 'itens.json').write_text(json.dumps(guia, ensure_ascii=False, indent=1))
    print('sessao:', sessao)
    print('somar na fila (op set, documento novo, sem ifVersion):')
    for nome, doc in docs:
        (d / f'{nome}.fila.json').write_text(doc)  # para recolocar na fila depois, se precisar
        (envio / f'{nome}.json').write_text(doc)
        print(f'  fila/{nome}  <-  {envio / nome}.json')
    print('link para mandar:', LINK + ('#celular' if a.onde == 'celular' else ''))


def documentos(p):
    """Aceita o doc puro ou a resposta salva de db_get / db_list."""
    txt = Path(p).read_text()
    try:
        blocos = [json.loads(txt)]
    except ValueError:
        blocos = []
        for l in txt.splitlines():
            try:
                blocos.append(json.loads(l))
            except ValueError:
                pass
    for b in blocos:
        if isinstance(b, dict):
            b = b.get('data', b)
            if isinstance(b, dict) and 'item' in b and 'w' in b:
                yield b


def aplicar(a):
    d = PASTA / a.sessao
    guia = {g['id']: g for g in json.loads((d / 'itens.json').read_text())}
    feitos = set()
    for f in a.resultados:
        for r in documentos(f):
            if r.get('sessao') != a.sessao:
                continue
            i = r['item']
            if i not in guia:
                print(f'{i}: não faz parte da sessão. Pulei.')
                continue
            base = ler(d / f'{i}.base.png')
            h, w = base.shape[:2]
            if (r['w'], r['h']) != (w, h):
                sys.exit(f"{i}: tamanho não bate, base {w}x{h} e resultado {r['w']}x{r['h']}. Nada aplicado.")
            novo = base.copy()
            if r.get('diff') is not None:
                for x, y, c in r['diff']:
                    if not (0 <= x < w and 0 <= y < h):
                        sys.exit(f'{i}: pixel fora da imagem ({x}, {y}). Nada aplicado.')
                    novo[y, x] = list(bytes.fromhex(c))
            else:
                novo = ler(io.BytesIO(base64.b64decode(r['png'])))
                if novo.shape != base.shape:
                    sys.exit(f'{i}: PNG com tamanho diferente da base. Nada aplicado.')
                # o navegador arredonda a cor de pixels translúcidos: se a diferença
                # cabe no arredondamento, vale o pixel da base
                al = base[..., 3].astype(int)
                folga = np.where(al > 0, np.where(al < 255, 255 // np.maximum(al, 1) + 1, 0), 255)
                dif = np.abs(novo[..., :3].astype(int) - base[..., :3]).max(-1)
                igual = (novo[..., 3] == base[..., 3]) & (dif <= folga)
                novo[igual] = base[igual]
            mud = (novo != base).any(-1)
            neon = [(int(x), int(y), bytes(novo[y, x, :3]).hex()) for y, x in zip(*np.nonzero(mud))
                    if novo[y, x, 3] and bytes(novo[y, x, :3]).hex() in NEON]
            (d / f'{i}.editada.png').write_bytes(png(novo))
            k = max(1, min(24, 512 // max(w, h)))
            vao = 24
            pr = Image.new('RGBA', (w * k * 2 + vao * 3, h * k + vao * 2), (120, 120, 120, 255))
            for n, m in enumerate((base, novo)):
                g = Image.fromarray(m, 'RGBA').resize((w * k, h * k), Image.NEAREST)
                pr.alpha_composite(g, (vao + n * (w * k + vao), vao))
            pr.save(d / f'{i}.antes-depois.png')
            print(f'{i}: {int(mud.sum())} pixels mudaram. Origem: {guia[i]["origem"]}')
            print('  nativa editada:', d / f'{i}.editada.png')
            print('  antes e depois:', d / f'{i}.antes-depois.png')
            if neon:
                print(f'  ATENÇÃO: {len(neon)} pixels em cor neon são marcação, não arte. Não salvar assim:', neon[:12])
            o = REPO / guia[i]['origem']
            if guia[i]['escala'] == 1 and o.exists() and not np.array_equal(ler(o), base):
                print('  ATENÇÃO: a origem mudou depois que a sessão abriu. Conferir antes de salvar por cima.')
            feitos.add(i)
    if not feitos:
        sys.exit('Nenhum resultado desta sessão nos arquivos.')
    print('tirar da fila (delete), só depois de salvar:')
    for i in sorted(feitos):
        print('  fila/' + limpo(f'{a.sessao}__{i}'))
    resto = [i for i in guia if i not in feitos]
    if resto:
        print('sem envio, continuam na fila:', ', '.join(resto))


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sp = ap.add_subparsers(required=True)
p = sp.add_parser('abrir')
p.add_argument('--chat', required=True)
p.add_argument('--escala', type=int, default=1, help='se a imagem está ampliada N vezes, volta para a nativa')
p.add_argument('--onde', choices=['computador', 'celular'], default='computador', help='onde o Gabriel está')
p.add_argument('--saida', help='pasta do json de envio (padrão: pasta atual)')
p.add_argument('imagens', nargs='+')
p.set_defaults(f=abrir)
p = sp.add_parser('aplicar')
p.add_argument('sessao')
p.add_argument('resultados', nargs='+')
p.set_defaults(f=aplicar)
if __name__ == '__main__':
    a = ap.parse_args()
    a.f(a)
