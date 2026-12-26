"""Livros encantados com nivel (prototipo): a capa amadurece e as fitinhas contam a partir do nivel II.

Uso: python3 tools/livros_encantados/niveis.py     grava em prototipos/livros-encantados
Os desenhos vem de LIVROS (livros.py): mudou la, rodar os dois.
"""
import json, os, shutil
import livros as L

DESTINO = os.path.join(L.RAIZ, 'prototipos/livros-encantados/assets/minecraft')
FITINHAS = 'RFy2'                                              # vermelha, laranja, ouro e verde (CORES do livros.py)


def livro_nivel(nome, nivel):
    maximo, la, claridade, croma, desenho, canto = L.LIVROS[nome]
    t = 1 if maximo == 1 else (nivel - 1) / (maximo - 1)       # 0 no nivel I, 1 no nivel maximo
    a = L.livro((maximo, la, claridade + .10 - .16 * t, croma * (.45 + .80 * t), desenho, canto))
    for i, cor in enumerate(FITINHAS[:nivel - 1]):
        a[3 + 2 * i, 12:14, :3] = L.TINTAS[cor]
        a[3 + 2 * i, 12:14, 3] = 255
    return a


def gravar_json(obj, *partes):
    p = os.path.join(DESTINO, *partes)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f:
        json.dump(obj, f, indent=2)
        f.write('\n')


def gravar():
    shutil.rmtree(DESTINO, ignore_errors=True)
    tex = os.path.join(DESTINO, 'textures/item/enchanted_book')
    os.makedirs(tex)
    casos = []
    for nome, ficha in L.LIVROS.items():
        for nivel in range(1, ficha[0] + 1):
            item = f'{nome}_{nivel}'
            L.salvar(livro_nivel(nome, nivel), os.path.join(tex, item + '.png'))
            gravar_json({'parent': 'minecraft:item/generated', 'textures': {'layer0': f'minecraft:item/enchanted_book/{item}'}},
                        'models/item/enchanted_book', item + '.json')
            casos.append({'when': {f'minecraft:{nome}': nivel}, 'model': L.modelo(f'enchanted_book/{item}')})
    gravar_json({'model': {'type': 'minecraft:select', 'property': 'minecraft:component', 'component': 'minecraft:stored_enchantments',
                           'cases': casos, 'fallback': L.modelo('enchanted_book')}}, 'items', 'enchanted_book.json')
    return len(casos)


if __name__ == '__main__':
    print(gravar(), 'livros gravados')
