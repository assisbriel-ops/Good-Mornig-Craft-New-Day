from kit import *
# rodada 20 (2x1 deitado, 32x16): grade 15x7 de celulas 2x2, como o 1x1. Forma e leitura antes do tema.
# Fontes: ceu do por do sol = pink_wool + 2x2 patinhos (r8); sol = sunflower/patinhos; mar = agua GM (r8);
# areia = block/sand; trem = red_wool + black_wool + gray_wool; trilho = block/rail + spruce_planks;
# varal: postes = oak_planks, roupas = red/blue/yellow_wool, corda = white_wool; ceu = agua GM clara; grama = r19.


def grade(mapa, pal, fundo='', seed=3, cols=15, rows=7, grao_fundo=.012, grao_motivo=.004):
    g = [r.replace(' ', '') for r in mapa]
    assert len(g) == rows and all(len(r) == cols for r in g), [len(r) for r in g]
    W, Hh = cols * 2 + 2, rows * 2 + 2
    t = Tela(W, Hh, seed); bg = np.zeros((Hh, W), bool)
    for y, row in enumerate(g):
        for x, ch in enumerate(row):
            t.lab[1+2*y:3+2*y, 1+2*x:3+2*x] = H(pal[ch])
            if ch in fundo: bg[1+2*y:3+2*y, 1+2*x:3+2*x] = True
    # borda externa (fica sob a moldura)
    t.lab[0, :] = t.lab[1, :]; t.lab[-1, :] = t.lab[-2, :]; t.lab[:, 0] = t.lab[:, 1]; t.lab[:, -1] = t.lab[:, -2]
    t.grao(grao_fundo, bg.astype(float)); t.grao(grao_motivo, (~bg).astype(float))
    t.moldura(); return t.img()


def por_do_sol():
    pal = {'A': '#EE9696', 'B': '#F5B6B6', 'C': '#F5D8C9', 'D': '#FFEED8',
           'S': '#FED05E', 'T': '#E4B937',
           'w': '#6CA0E0', 'W': '#4D79AC', 'r': '#FFD6A7',
           'm': '#3B2916', 'v': '#F0F0F0', 'a': '#E6D6A8', 'b': '#E4D4A4'}
    M = ["AAAAAAAAAAAAAAA",
         "BBBBBBBBBBBBvBB",
         "CCCCSSSCCCCmvvC",
         "DDDSTTTSDDmmmmD",
         "wwwwrrrwwwwwwww",
         "WWWWWrWWWWWWWWW",
         "aaabaaaaaabaaaa"]
    return grade(M, pal, fundo='ABCDwWab', seed=21)


def trenzinho():
    pal = {'k': '#78ABE9', 'P': '#F0F0F0', 'p': '#D8D8D8',
           'R': '#8D1F1F', 'B': '#AC2929', 'C': '#333333', 'w': '#E4B937',
           'Y': '#3E64B5', 'n': '#444444', 'O': '#262626',
           'g': '#8AA034', 't': '#624520'}
    M = ["kkPPpkkkkkkkkkk",
         "kkkkPPkkkkkkkkk",
         "kRRRkkCkkkkkkkk",
         "kRwRBBBBkYYYYkk",
         "kRRRBBBBnYYYYkk",
         "ggOggOgOggOgOgg",
         "ttttttttttttttt"]
    return grade(M, pal, fundo='kgt', seed=22)


def varal():
    pal = {'s': '#8BC6E8', 'P': '#715431', 'l': '#B8B8B8',
           'T': '#BE3A3A', 'R': '#3E64B5', 'Y': '#E4B937',
           'g': '#A6BF44', 'G': '#8AA034'}
    M = ["sssssssssssssss",
         "PllsssssssssllP",
         "PsslllllllllssP",
         "PssTTTTTsRRRYsP",
         "PsssTTTssRsRYsP",
         "PgggTTTggRgRYYP",
         "PGGGGGGGGGGGGGP"]
    return grade(M, pal, fundo='sgG', seed=23)


if __name__ == '__main__':
    for f in (por_do_sol, trenzinho, varal):
        Image.fromarray(f().astype(np.uint8)).save(f'/tmp/2x1_{f.__name__}.png')
