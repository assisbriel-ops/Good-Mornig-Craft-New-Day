"""Livros encantados (1.21.5+): capa lisa do livro GM na cor de uma la GM, com um desenho por encantamento.

Uso: python3 tools/livros_encantados/livros.py     grava texturas, modelos e a definicao em proximas/1.21.5
Livro novo: somar uma linha em LIVROS. So entra aqui o que foi aprovado.
"""
import json, os, sys
import numpy as np
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(RAIZ, 'tools'))
from gm_tools import abrir, caminho, de_hex, lch, oklab, opaco, rampa, rgb, salvar

DESTINO = os.path.join(RAIZ, 'proximas/1.21.5/assets/minecraft')
ALTERNATIVOS = os.path.join(RAIZ, 'alternativos/proximas/1.21.5/assets/minecraft/textures/item/enchanted_book')

CORES = {
    'w': '#F4F4F4', 'v': '#DEDEDE', 'k': '#535353',                                  # espada e lingote de ferro
    's': '#B8B8B8', 'd': '#9A9A9A',
    'y': '#EBBF3A', 'Y': '#EAD182', 'o': '#BE8300',                                  # lingote de ouro
    'r': '#A12525', 'R': '#C13C3C', 'm': '#691616',                                  # la vermelha
    'F': '#FEA010', 'g': '#FFE295',                                                  # fogueira
    'c': '#EBFCFE', 'i': '#C2F3FC',                                                  # gelo e diamante
    'p': '#FDF8F5', 'P': '#E4DFDC', 'q': '#C7BEBA',                                  # linha e pena
    'E': '#51D190', 'e': '#5ED29E', 'u': '#5096D1', 'l': '#CFFDAE',                  # frasco de experiencia
    'n': '#6C3D0F', 'N': '#A0672E', 'h': '#483326',                                  # la marrom e tocha
    '1': '#407113', '2': '#669735', '3': '#284709',                                  # la verde
    '4': '#93BDDC', '5': '#A8DBFE', '6': '#346EBB', 'b': '#6CA0E0',                  # bolha e la azul-clara
    '7': '#63C1D6', '8': '#93DBEC', '9': '#DFFFFF',                                  # diamante
    'T': '#3F3F3F', 'a': '#B79ECF',                                                  # la cinza e fogo das almas
    't': '#5D5D5D', 'K': '#1B1B1B',                                                  # la cinza e la preta
    'C': '#D57A36', 'O': '#99521E',                                                  # la laranja
    'J': '#C27745', 'j': '#E3C2AD',                                                  # cachorro caramelo
}

# id: (nivel maximo, la da capa, claridade, croma, desenho, canto do desenho)
LIVROS = {
    'sharpness': (5, 'gray', -.03, .85, ["......ww", ".....wwv", "....wwv.", "o..wwv..", "yowwv...", ".yov....", ".nyo....", "n..y...."], (3, 3)),
    'protection': (4, 'light_blue', -.03, .85, ["........", ".pprrpp.", ".pprrpp.", ".rrrrrr.", ".pprrpP.", ".pprrPP.", "..prrP..", "...rr..."], (3, 3)),
    'fire_aspect': (2, 'red', -.03, .85, ["...F....", "...FF...", "..FFF.F.", ".FFgFFF.", ".FggggF.", ".FggggF.", "..FggF..", "........"], (3, 3)),
    'frost_walker': (2, 'blue', -.03, .85, ["...c....", ".c.c.c..", "..ccc...", "ccciccc.", "..ccc...", ".c.c.c..", "...c....", "........"], (3, 3)),
    'silk_touch': (1, 'magenta', -.03, .85, ["..pppp..", ".p....p.", "p..pp..p", "p.p..p.p", "p.p.pp.p", "p..p..p.", ".p....q.", "..ppqq.."], (3, 3)),
    'mending': (1, 'lime', -.03, .85, ["......ww", "..EEE.wv", ".ElllEv.", "EllleEE.", "EllEEeE.", "EleEEuE.", ".EEeuE..", "p.EEE..."], (3, 3)),
    'smite': (5, 'yellow', -.04, .85, [".ppppp.", "ppppppp", "phhphhp", "phhphhP", "pppkppP", ".pPPPP.", ".PkPkP."], (3, 3)),
    'bane_of_arthropods': (5, 'orange', -.04, .8, ["n......n", ".n.nn.n.", "..nnnn..", "nnnNNnnn", "..nNNn..", ".nnnnnn.", "n.RnnR.n", "n......n"], (3, 3)),
    'knockback': (2, 'cyan', -.05, .8, ["..pp...", "...pp..", "....pp.", "ppppppp", "....PP.", "...PP..", "..PP..."], (3, 4)),
    'looting': (3, 'green', -.00, .85, ["..n..n.", "...oo..", "..NNNN.", ".NNyyNN", "nNyYyNN", "nNNyyNN", "nnNNNNn", ".nnnnn."], (3, 3)),
    'sweeping_edge': (3, 'purple', -.03, .85, ["pppp....", "..pppp..", "....ppp.", ".....ppp", ".....ppp", ".....PPp", "....PPP.", "..PPPP..", "PPPP...."], (3, 3)),
    'unbreaking': (3, 'white', -.07, 1, ["ddddddd.", "kkkkkkdd", ".kkkkkk.", "..kkkk..", "...kk...", "..kkkk..", ".kdddkk.", ".kkkkkk."], (3, 3)),
    'fire_protection': (4, 'orange', -.05, .85, ["ppppppp", "pppFppp", "ppFFppP", "ppFgFpP", "pFgggFP", "pFgggFP", ".pFgFP.", "..PPP.."], (3, 3)),
    'blast_protection': (4, 'gray', -.03, .85, ["2222222", "2222222", "2332332", "2332331", "2223221", "2233311", ".23131.", "..111.."], (3, 3)),
    'projectile_protection': (4, 'red', -.05, .85, ["pppppnn", "ppppNnn", "pppNppP", "ppNpppP", "vNppppP", "kvpppPP", ".pppPP.", "..PPP.."], (3, 3)),
    'thorns': (3, 'pink', -.04, .80, ["...p....", "..222.p.", ".p221.2.", ".2.22p2p", "p2p2222.", ".2221p..", "..p22...", "...221p.", "..p21..."], (3, 3)),
    'feather_falling': (4, 'light_blue', -.04, .85, [".....ppp", "...pppPp", "..ppPPp.", ".ppPpP..", ".pPpPq..", ".PpPq...", ".qPq....", "q......."], (3, 3)),
    'respiration': (3, 'blue', -.03, .85, ["....cc.", "...c..c", "...c..c", "....cc.", ".ccc...", "cpcci..", "cccci.c", ".cii..."], (3, 3)),
    'aqua_affinity': (1, 'cyan', -.05, .80, ["...9...", "...5...", "..555..", "..555..", ".9555b.", ".9555b.", ".5555b.", "..5bb.."], (3, 3)),
    'depth_strider': (3, 'blue', -.03, .85, ["..nNNn.", "..nNN..", "..nNN..", "..nNNN.", "..nNNNN", "..nnnnn", "4.44.44", "644644."], (3, 3)),
    'soul_speed': (3, 'brown', -.03, .80, ["..aaa..", ".apppa.", "apppppa", "aTpTppa", "aTpTppa", "apppppa", "appTppa", "a.aa.aa"], (3, 3)),
    'swift_sneak': (3, 'white', -.07, 1.00, [".TTTTT.", "TTTTTTT", "TqqqqqT", "ThpqhpT", "TqqqqqT", "TTTTTTT", ".TTTTT.", "..tTt.."], (3, 3)),
    'efficiency': (5, 'yellow', -.04, .85, [".wwwv..", "...kvv.", "...nkvv", "..nN.kv", ".nN...v", "nN....v", "N......"], (3, 4)),
    'fortune': (3, 'black', .02, 1.00, ["..999..", ".98889.", "9888887", "7988877", ".78877.", "..787..", "...7..."], (3, 4)),
    'power': (5, 'green', 0, .85, [".nN....", ".p.NN..", ".p...N.", "PvvvvNw", ".p...N.", ".p.NN..", ".nN...."], (3, 4)),
    'punch': (2, 'blue', -.03, .85, ["F..F..F", "FF.F.FF", ".FgggF.", "FFgwgFF", ".FgggF.", "FF.F.FF", "F..F..F"], (3, 4)),
    'flame': (1, 'black', .02, 1.00, ["...F..F", ".F..FFF", "...FFgF", "..FFgwF", "...NgFF", "..N.FF.", "pN.....", "Pp....."], (3, 3)),
    'infinity': (1, 'purple', -.03, .85, [".YY.YY.", "Y..Y..Y", "y..y..y", ".yy.yy."], (3, 5)),
    'multishot': (1, 'cyan', -.05, .80, ["...w...", "..vwv..", "w..N..w", "wv.N.vw", "N..N..N", "N..N..N", "N..N..N", "p.pNp.p", "p..p..p"], (3, 3)),
    'piercing': (4, 'light_blue', -.04, .85, ["...n22.", "...n2..", ".RRnRR.", ".wRRRr.", "pNNNNNk", ".RRRRr.", ".RRRrr.", "..R.r.."], (3, 3)),
    'quick_charge': (3, 'red', -.05, .85, ["..ooo..", "...o..o", ".yyyyy.", "yppkppy", "yppkppy", "yppkkky", "ypppppy", ".yyyyy."], (3, 3)),
    'impaling': (5, 'cyan', -.05, .80, ["w..w..w", "w..w..w", "v..v..v", ".vvvvv.", "...N...", ".CCNC.C", "CTCCCCC", ".CCNC.C", "...N..."], (3, 3)),
    'loyalty': (3, 'green', -.03, .85, ["O.....O", "OJJJJJO", "OJJJJJO", "OhJJJhO", ".JjjjJ.", ".jjhjj.", ".jjjjj.", "..jRj.."], (3, 3)),
    'riptide': (3, 'blue', -.03, .85, ["..ppp...", ".p555p..", "p55..5p.", "p5.p..p.", "p5..pp..", "555.....", "55555.55", "44555554"], (3, 3)),
    'channeling': (1, 'gray', -.03, .85, ["...YYY.", "..YYY..", ".YYY...", ".yyyyy.", "...yy..", "..yy...", "..y....", ".y....."], (3, 3)),
    'luck_of_the_sea': (3, 'light_blue', -.04, .85, [".22.22.", "2221222", "2221222", ".11311.", "2221222", "2221222", ".22322.", "....33."], (3, 3)),
    'lure': (3, 'lime', -.05, .85, ["...h...", "..RRR..", ".RwRRR.", "RRRRRRr", "kkkkkkk", "pppppPP", ".pppPP.", "..pPP..", "...v...", "..vv..."], (3, 3)),
    'density': (5, 'cyan', -.05, .80, ["...d.d.d", "....sss.", "...swwsd", "...swssd", "...dssd.", "..Nd.d.d", ".nN.....", "nN......"], (3, 3)),
    'breach': (4, 'brown', -.02, .80, ["pppr....", "ppp.rpPP", "ppprrpPP", "rrr.rrrr", "ppprrrrr", "ppp.rpPP", ".pprrpPP", "..p.rPP.", "....rP.."], (3, 3)),
    'wind_burst': (3, 'light_blue', -.05, .85, ["...pp..", "..p..p.", ".....p.", "pppppP.", ".......", "PPPPPPp", "......p", "....pP."], (3, 3)),
    'lunge': (3, 'yellow', -.05, .85, ["p....www", "..p..wwv", "p...Nwwv", "...N.vv.", "..N.....", ".N...p..", "N...p...", "...p...."], (3, 3)),
    'binding_curse': (1, 'red', -.10, .85, ["..vvv..", ".v...d.", ".v...d.", "yyyyyyy", "yYykyyo", "yyykyyo", "yyyyyyo", "ooooooo"], (3, 3)),
    'vanishing_curse': (1, 'red', -.10, .85, ["p..p..p", "...Y...", ".Y...Y.", "KKKKKKK", ".KTKKK.", ".RRRRR.", ".KTKKK.", ".KTKKK."], (3, 3)),
}
# outras versoes guardadas (vao para alternativos/)
GUARDADOS = {
    'smite_caveira_1': (5, 'yellow', -.04, .85, ["..pppp..", ".pppppp.", ".hhpphh.", ".hhpphP.", ".ppkkPP.", "..PPPP..", "..PkPk..", "........"], (3, 3)),
}

LIVRO = abrir(caminho('item/book'))
for y, fonte in ((5, 3), (7, 4), (9, 10)):                                           # tira as linhas de texto da capa
    LIVRO[y, 4:8] = LIVRO[fonte, 5:9]
    LIVRO[y, 8] = LIVRO[fonte, 3]
COURO = (lch(LIVRO)[1] > .03) & opaco(LIVRO)
TINTAS = {k: de_hex([v])[0] for k, v in CORES.items()}


def capa(la, claridade, croma):
    """Couro do livro GM na cor da la, com o relevo do proprio livro."""
    tom = oklab(rampa(abrir(caminho(f'block/{la}_wool')), 6))[3]
    luz = oklab(LIVRO[..., :3])[..., 0]
    alvo = tom[0] + claridade
    novo = np.zeros(luz.shape + (3,))
    novo[..., 0] = np.clip(alvo + (luz - np.median(luz[3:11, 3:10])) * .85, .30, .97)
    novo[..., 1:] = tom[1:] * (np.clip(novo[..., 0] / alvo, .6, 1.05) * croma)[..., None]
    out = LIVRO.copy()
    out[..., :3] = np.where(COURO[..., None], rgb(novo), LIVRO[..., :3])
    return out


def livro(ficha):
    _, la, claridade, croma, desenho, (x0, y0) = ficha
    a = capa(la, claridade, croma)
    for y, linha in enumerate(desenho):
        for x, c in enumerate(linha):
            if c != '.':
                a[y0 + y, x0 + x, :3] = TINTAS[c]
    return a


def modelo(nome):
    return {'type': 'minecraft:model', 'model': f'minecraft:item/{nome}'}


def gravar_json(obj, *partes):
    p = os.path.join(DESTINO, *partes)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f:
        json.dump(obj, f, indent=2)
        f.write('\n')


def gravar():
    tex = os.path.join(DESTINO, 'textures/item/enchanted_book')
    os.makedirs(tex, exist_ok=True)
    os.makedirs(ALTERNATIVOS, exist_ok=True)
    for nome, ficha in LIVROS.items():
        salvar(livro(ficha), os.path.join(tex, nome + '.png'))
        gravar_json({'parent': 'minecraft:item/generated', 'textures': {'layer0': f'minecraft:item/enchanted_book/{nome}'}},
                    'models/item/enchanted_book', nome + '.json')
    for nome, ficha in GUARDADOS.items():
        salvar(livro(ficha), os.path.join(ALTERNATIVOS, nome + '.png'))
    # livro com um encantamento so -> o seu desenho; com varios, ou ainda sem desenho -> o livro GM de sempre
    casos = [{'when': [{f'minecraft:{n}': nivel} for nivel in range(1, f[0] + 1)], 'model': modelo(f'enchanted_book/{n}')}
             for n, f in LIVROS.items()]
    gravar_json({'model': {'type': 'minecraft:select', 'property': 'minecraft:component', 'component': 'minecraft:stored_enchantments',
                           'cases': casos, 'fallback': modelo('enchanted_book')}}, 'items', 'enchanted_book.json')


if __name__ == '__main__':
    gravar()
    print(len(LIVROS), 'livros gravados')
