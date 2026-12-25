"""Prancha dos extras: python3 tools/extras_mods/prancha.py saida.png"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar import *
T = lambda n: abrir(caminho('block/' + n))
def sobre(a, b):
    k = b[..., 3:] / 255; o = a.copy(); o[..., :3] = a[..., :3] * (1 - k) + b[..., :3] * k; o[..., 3] = np.maximum(a[..., 3], b[..., 3]); return o
CEU = np.zeros((16, 16, 4)); CEU[:] = (150, 190, 230, 255)
def bioma(g, f, w, folhas, tronco, chao='dirt', larg=6):
    """Vista de lado: arvore, mato e um laguinho."""
    te = lambda n, c: tintar(T(n), c)
    fo = sobre(CEU, T(folhas) if folhas == 'cherry_leaves' else te(folhas, f)); tr = sobre(CEU, T(tronco)); ma = sobre(CEU, te('short_grass', g))
    gr = sobre(T('grass_block_side'), te('grass_block_side_overlay', g)); fu = T('sand'); fu[..., :3] *= .5; ag = sobre(fu, te('water_still', w)); ba = T(chao)
    lin = [[fo, fo, fo, CEU, CEU, CEU], [fo, tr, fo, CEU, CEU, CEU], [ma, tr, ma, ma, CEU, CEU], [gr, gr, gr, gr, ag, ag], [ba, ba, ba, ba, ag, ag]]
    return np.vstack([np.hstack(l[:larg]) for l in lin])
def colar(im, a, x, y, e): t = _img(a); im.paste(t.resize((t.width*e, t.height*e), Image.NEAREST), (x, y)); return x + t.width*e
from gm_tools import _img, _f
FUNDO_MAR = T('sand'); FUNDO_MAR[..., :3] *= .5   # areia vista no fundo, com menos luz
if __name__ == '__main__':
    im = Image.new('RGB', (1580, 1880), (74, 92, 70)); d = ImageDraw.Draw(im)
    def t(x, y, s, n=22, c='white'): d.text((x, y), s, fill=c, font=_f(n))
    V = lambda n: cor(BIOMAS[n]['agua'])
    # 1. agua
    t(20, 12, 'Água: escolha 1, 2 ou 3', 34)
    lugares = [('ocean', 'mar'), ('warm_ocean', 'mar quente'), ('frozen_ocean', 'mar gelado'), ('meadow', 'prado'), ('cherry_grove', 'cerejeiral'), ('swamp', 'pântano'), ('mangrove_swamp', 'mangue')]
    for i, (_, n) in enumerate(lugares): t(250 + i * 188, 62, n, 20)
    for j, (nome, sub, cs) in enumerate([('atual', 'sem mod', {n: V(n) for n, _ in lugares}), ('1', 'GM original', agua('gm')), ('2', 'meio-termo', agua('meio')), ('3', 'gelo azul GM', agua('gelo'))]):
        y = 92 + j * 138; t(20, y + 20, nome, 38); t(20, y + 72, sub, 20, (235, 235, 210))
        for i, (n, _) in enumerate(lugares):
            chao = sobre(FUNDO_MAR, tintar(T('water_still'), cs[n])); colar(im, np.hstack([chao] * 3)[:, :44], 250 + i * 188, y, 4); colar(im, np.hstack([chao] * 3)[:, :44], 250 + i * 188, y + 64, 4)
    # 2. biomas
    y0 = 670; t(20, y0, 'Biomas com a cor travada pelo jogo', 34); A = agua('gm')
    cx = [('cherry_grove', 'cerejeiral', 'cherry_leaves', 'cherry_log', 'B6DB61', 'B6DB61'), ('swamp', 'pântano', 'oak_leaves', 'oak_log', '6A7039', '6A7039'),
          ('mangrove_swamp', 'mangue', 'mangrove_leaves', 'mangrove_log', '6A7039', '8DB127'), ('wooded_badlands', 'terras áridas', 'oak_leaves', 'oak_log', '90814D', '9E814D')]
    for j, lab in enumerate(('atual', 'novo')): t(20, y0 + 180 + j * 250, lab, 34)
    for i, (n, nome, fl, tr, g0, f0) in enumerate(cx):
        x = 170 + i * 350; t(x, y0 + 52, nome, 22)
        colar(im, bioma(cor(g0), cor(f0), V(n), fl, tr), x, y0 + 84, 3)
        colar(im, bioma(grama(n), folha(n), A[n], fl, tr), x, y0 + 334, 3)
    # 3. ovelhas e toquinha
    y1 = 1290; t(20, y1, 'Ovelhas na cor das nossas lãs (cima: a lã; meio: ovelha atual; baixo: nova)', 28)
    van = dict(orange='BA6015', magenta='953A8D', light_blue='2B86A3', yellow='BEA22D', lime='609517', pink='B6687F', gray='353B3D', light_gray='757571', cyan='107575', purple='66258A', blue='2D337F', brown='623F25', green='465D10', red='84221C', black='151518')
    pelo = abrir(caminho('entity/sheep/sheep_fur'), quadro=False)
    m = opaco(pelo); ys, xs = np.where(m)
    rec = None
    for yy in range(0, pelo.shape[0] - 15):
        for xx in range(0, pelo.shape[1] - 15):
            if m[yy:yy+16, xx:xx+16].all(): rec = pelo[yy:yy+16, xx:xx+16]; break
        if rec is not None: break
    if rec is None: rec = np.tile(np.r_[media(caminho('entity/sheep/sheep_fur')), 255], (16, 16, 1))
    for i, c in enumerate(CORES):
        x = 20 + i * 102; colar(im, T(c + '_wool'), x, y1 + 46, 6); colar(im, tintar(rec, cor(van[c])), x, y1 + 146, 6); colar(im, tintar(rec, ovelha(c)), x, y1 + 246, 6)
    # 4. miudezas
    y2 = 1665; t(20, y2, 'Miudezas (esquerda: atual; direita: nova)', 28)
    ag = sobre(FUNDO_MAR, tintar(T('water_still'), A['plains'])); ag0 = sobre(FUNDO_MAR, tintar(T('water_still'), V('plains')))
    P = lambda n: abrir(caminho('particle/' + n))
    def part(n, c, fundo):
        p = tintar(P(n), c); k = 16 // p.shape[0]; return sobre(fundo, np.kron(p, np.ones((max(k, 1), max(k, 1), 1)))[:16, :16])
    ESC = np.zeros((16, 16, 4)); ESC[:] = (60, 60, 66, 255)
    itens = [('vitória-régia', sobre(ag0, tintar(T('lily_pad'), cor('208030'))), sobre(ag, tintar(T('lily_pad'), vitoria()))),
             ('caule novinho', sobre(CEU, tintar(T('pumpkin_stem'), cor('00FF00'))), sobre(CEU, tintar(T('pumpkin_stem'), CAULE))),
             ('gota', part('drip_fall', cor('334CFF'), ESC), part('drip_fall', A['plains'], ESC)),
             ('portal', part('generic_5', cor('FF4CE5'), ESC), part('generic_5', portal(), ESC)),
             ('micélio', part('generic_5', cor('9E9BA8'), ESC), part('generic_5', micelio(), ESC)),
             ('toquinha', None, None)]
    tq = abrir(caminho('entity/wolf/wolf_collar'), quadro=False); mm = opaco(tq); ys, xs = np.where(mm); tq = tq[ys.min():ys.max()+1, xs.min():xs.max()+1][:16, :16]
    q = np.zeros((16, 16, 4)); q[:tq.shape[0], :tq.shape[1]] = tq
    itens[-1] = ('toquinha', sobre(ESC, tintar(q, cor('B02E26'))), sobre(ESC, tintar(q, toquinha('red'))))
    for i, (n, a, b) in enumerate(itens):
        x = 20 + i * 258; t(x, y2 + 44, n, 22); colar(im, a, x, y2 + 76, 7); colar(im, b, x + 122, y2 + 76, 7)
    im.save(sys.argv[1])
