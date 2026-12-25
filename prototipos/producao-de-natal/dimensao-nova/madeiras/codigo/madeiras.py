"""Duas madeiras para a dimensao nova: salgueiro branco e samambaia gigante."""
from base import *
T = {}
yy, xx = np.mgrid[0:16, 0:16]
cor = lambda h: de_hex([h])[0]
CIANO, VINHO, BEACON = cor('#3D9C71'), cor('#33262F'), cor('#54989E')      # la ciano, enderman, farol
menta = lambda a: tingir(a, CIANO, .30)
ameixa = lambda a: ajustar(tingir(a, VINHO, .25), dL=-.13, kC=.85)

# ---- tabua, descascado e topos: desenho da familia GM, cor nova ----
T['salgueiro_planks'] = menta(gm('block/pale_oak_planks'))
T['salgueiro_stripped_log'] = menta(gm('block/stripped_pale_oak_log'))
T['salgueiro_stripped_log_top'] = menta(gm('block/stripped_pale_oak_log_top'))
T['salgueiro_log_top'] = tingir(gm('block/pale_oak_log_top'), CIANO, .18)
T['samambaia_planks'] = ameixa(gm('block/cherry_planks'))
T['samambaia_stripped_log'] = ameixa(gm('block/stripped_cherry_log'))
T['samambaia_stripped_log_top'] = ameixa(gm('block/stripped_cherry_log_top'))
T['samambaia_log_top'] = tingir(gm('block/cherry_log_top'), VINHO, .25)

R_menta, R_ameixa = rampa(T['salgueiro_planks'], 9), rampa(T['samambaia_planks'], 9)
R_casca = rampa(ajustar(tingir(gm('block/pale_oak_log'), BEACON, .2), dL=-.15), 9)
R_fibra = rampa(ajustar(T['samambaia_planks'], dL=-.08), 9)
R_folha = np.vstack([tingir(np.array([[[*cor(h), 255]]]), BEACON, .1)[0, 0, :3] for h in ('#BABABA', '#D5D5D5', '#EEEEEE')])
R_caracol = de_hex(['#246A4A', '#3D9C71', '#56BF8F'])
R_luz = de_hex(['#E5B132', '#FAD05C', '#FFE295', '#FCF4D8'])
lim = lambda r: (oklab(r)[:, 0].min(), oklab(r)[:, 0].max())
def nivel(r, t): a, b = lim(r); return a + (b - a) * np.asarray(t, float)      # t 0..1 dentro da rampa

# ---- casca do salgueiro: fendas que se trancam em losangos compridos ----
L = np.full((16, 16), .62) + .08 * np.cos(2 * np.pi * (xx - 8) / 16)
for cx, f in ((4, 0), (12, 8)):
    for s_ in (1, -1):
        for y in range(16):
            v = abs(((y + f) % 16) - 7.5) / 7.5                    # 0 no meio do losango, 1 no encontro
            x = int(np.floor(cx + s_ * (3.6 * (1 - v ** 2)) + (0 if s_ > 0 else -.5)))
            L[y, x % 16] = .2; L[y, (x + 1) % 16] = max(L[y, (x + 1) % 16], .82) if L[y, (x + 1) % 16] > .3 else .2
T['salgueiro_log'] = pinta(nivel(R_casca, L + grao(3, .045)), R_casca)

# ---- casca da samambaia: marcas em meia-lua de folhas que cairam ----
L = np.full((16, 16), .55) + .08 * np.cos(2 * np.pi * (xx - 5) / 16)
for x0, y0 in ((3, 2), (11, 2), (7, 7), (15, 7), (3, 12), (11, 12)):
    for dx, dy, v in ((-2, 0, -.3), (-1, 1, -.42), (0, 1, -.42), (1, 1, -.42), (2, 0, -.3), (-1, 0, .28), (0, 0, .34), (1, 0, .28), (0, -1, .15), (-1, -1, .1)):
        L[(y0 + dy) % 16, (x0 + dx) % 16] = .55 + v
T['samambaia_log'] = pinta(nivel(R_fibra, L + grao(8, .06)), R_fibra)

# ---- folhas brancas do salgueiro: gotas compridas penduradas ----
L = np.zeros((16, 16)); m = np.zeros((16, 16), bool)
for x0, y0, h, w in ((0, 1, 8, 3), (4, 5, 7, 2), (7, 0, 9, 3), (11, 4, 8, 3), (14, 10, 6, 2), (2, 11, 6, 3), (6, 11, 5, 2), (9, 13, 6, 2), (12, 14, 5, 2), (4, 0, 4, 2), (3, 8, 4, 1), (8, 10, 6, 1), (11, 0, 3, 2), (13, 7, 5, 2), (0, 11, 5, 1)):
    for y in range(h):
        larg = w if 0 < y < h - 2 else max(1, w - 1)
        for x in range(larg):
            p = ((y0 + y) % 16, (x0 + x + (w - larg) // 2) % 16)
            m[p] = True; L[p] = 1 - .75 * y / h - (.18 if x == larg - 1 and larg > 1 else 0)
for x0, y0, h in ((3, 1, 6), (6, 5, 8), (10, 1, 9), (14, 3, 7), (1, 9, 4), (5, 11, 6), (8, 9, 5), (11, 11, 6), (14, 15, 4), (9, 14, 4)):   # segunda camada, na sombra
    for y in range(h):
        for x in (0, 1):
            q = ((y0 + y) % 16, (x0 + x) % 16)
            if not m[q]: m[q] = True; L[q] = .12
T['salgueiro_leaves'] = pinta(nivel(R_folha, L + grao(5, .05)), R_folha, m)

# ---- caracois ----
def espiral(cx, cy, r0, r1, voltas, a0=0, s=1, n=16, tile=False):
    """Mapa de posicao 0..1 ao longo da espiral (nan fora)."""
    o = np.full((n, n), np.nan)
    for t in np.linspace(0, 1, 400):
        r = r0 + (r1 - r0) * t; a = a0 + s * 2 * np.pi * voltas * t
        x, y = int(np.floor(cx + r * np.cos(a))), int(np.floor(cy + r * np.sin(a)))
        if tile: x %= n; y %= n
        if 0 <= x < n and 0 <= y < n: o[y, x] = t
    return o
def broto(cx, cy, r, a0, s, L, m, tile=True):
    """Folha enrolada: disco cheio com o sulco do caracol."""
    n = 16; dx, dy = xx + .5 - cx, yy + .5 - cy
    if tile: dx, dy = (dx + 8) % 16 - 8, (dy + 8) % 16 - 8
    k = np.hypot(dx, dy) <= r; m |= k
    L[k] = (.72 - .11 * dy)[k]
    e = ~np.isnan(espiral(cx, cy, r - .9, .2, 1.05, a0, s, tile=tile)) & k
    L[e] = (.2 - .03 * dy)[e]
L = np.zeros((16, 16)); m = np.zeros((16, 16), bool)
for c in ((4, 4, 3.9, .5, 1), (12, 5.5, 3.3, 3.4, -1), (7.5, 12, 3.5, 5, 1), (14.5, 13, 2.6, 2, -1)): broto(*c, L, m)
for x, y, v in ((8, 0, .8), (9, 0, .6), (9, 1, .4), (1, 10, .8), (2, 10, .6), (2, 11, .4), (11, 10, .7), (12, 10, .5), (3, 15, .6), (15, 0, .5), (8, 7, .7), (8, 8, .4)):
    m[y, x] = True; L[y, x] = v
T['samambaia_leaves'] = pinta(nivel(R_caracol, L + grao(2, .06)), R_caracol, m)

# ---- fios pendurados (planta que cresce para baixo) ----
def fios(fim):
    L = np.zeros((16, 16)); m = np.zeros((16, 16), bool)
    for i, (x, f) in enumerate(((1, 0), (5, 3), (9, 1), (13, 2))):
        ate = 16 if not fim else (10, 14, 8, 13)[i]
        for y in range(ate):
            m[y, x] = True; L[y, x] = .55 - (.35 * y / ate if fim else 0)
            q = (y + f * 2) % 8
            for lado, qq in ((-1, 1), (1, 5)):
                if q in (qq, qq + 1) and y < ate - 1: m[y, x + lado] = True; L[y, x + lado] = .95 if q == qq else .7
    return pinta(nivel(R_folha, L), R_folha, m)
T['salgueiro_fios'], T['salgueiro_fios_ponta'] = fios(False), fios(True)

# ---- desenho por letras ----
def letras(txt, seed=1, amp=.035):
    g = grade(txt); out = np.zeros(g.shape + (4,)); gr = grao(seed, amp)
    P = {'F': (R_casca, .75), 'f': (R_casca, .5), 'd': (R_casca, .15), 'M': (R_menta, .62), 'L': (R_menta, .95), 's': (R_menta, .3), 'S': (R_menta, .02),
         'W': (R_folha, 1), 'w': (R_folha, .6), 'v': (R_folha, .15), 'P': (R_ameixa, .6), 'p': (R_ameixa, .25), 'q': (R_fibra, .3), 'Q': (R_ameixa, .98), 'k': (R_fibra, .08),
         'C': (R_caracol, 1), 'c': (R_caracol, .6), 'z': (R_caracol, .2), 'Y': (R_luz, 1), 'y': (R_luz, .75), 'o': (R_luz, .35)}
    for k, (r, t) in P.items():
        m = g == k
        if m.any(): out = sobre(out, pinta(nivel(r, np.clip(t + gr, 0, 1)), r, m))
    return out

T['salgueiro_door_top'] = letras("""
FFFFFFFFFFFFFFFF
FMMMMMssssMMMMMF
FMMLsw.ww.wsLMMF
FMLsW.WwW.WWsLMF
FMsW.WW.W.W.WsMF
FMsW.W.WW.W.WsMF
FMsw.W.W.WW.WsMF
FMsW.w.W.W.WwsMF
FMsW.W.w.W.W.sMF
FMsW.W.W.w.W.sMF
FMsw.v.W.W.w.sMF
FMsW...W.v.W.sMF
FMsW...v...W.sMF
FMsv.......v.sMF
FMsssssssssssMMF
FMLLLLLLLLLLLLMF""", 4)
T['salgueiro_door_bottom'] = letras("""
FMMMMMMMMMMMMMMF
FMSSSSSSSSSSSSMF
FMSLMMsLMMsLMSMF
FMSMMMsMMMsMMSMF
FMSMMMsMMMsMMSMF
FMSMLMsMMMsMMSMF
FMSMMMsMLMsMMSMF
FMSMMMsMMMsLMSMF
FMSMMMsMMMsMMSMF
FMSLMMsMMMsMMSMF
FMSMMMsLMMsMMSMF
FMSMMMsMMMsMMSMF
FMSMMMsMMMsMMSMF
FMSSSSSSSSSSSSMF
FMMMMMMMMMMMMMMF
FfffffffffffffFF""", 6)
T['salgueiro_trapdoor'] = letras("""
FFFFFFFFFFFFFFFF
FMMMMMMMMMMMMMMF
FMsssssssssssLMF
FMsW.WwW.WwW.LMF
FMsW.W.W.W.W.LMF
FMsw.W.W.W.W.LMF
FMsW.W.w.W.w.LMF
FMsW.w.W.W.W.LMF
FMsW.W.W.w.W.LMF
FMsw.W.v.W.W.LMF
FMsW.v...W.w.LMF
FMsW.....W.W.LMF
FMsv.....v.W.LMF
FMLLLLLLLLLLLLMF
FMMMMMMMMMMMMMMF
FffffffffffffffF""", 7)

def painel(txt, seed): return letras(txt, seed)
def com_caracol(base, esp, r, claro=.95):
    m = ~np.isnan(esp); return sobre(base, pinta(nivel(r, np.where(m, claro - .45 * np.nan_to_num(esp), 0)), r, m))
b = letras("""
qqqqqqqqqqqqqqqq
qPPPPPPPPPPPPPPq
qPPPpkkkkkkpPPPq
qPPp........pPPq
qPp..........pPq
qPk..........kPq
qPk..........kPq
qPk..........kPq
qPk..........kPq
qPk..........kPq
qPk..........kPq
qPp..........pPq
qPPp........pPPq
qPPPQ......QPPPq
qPPPPQQQQQQPPPPq
qPPPPPPPPPPPPPPq""", 9)
haste = np.full((16, 16), np.nan)
T['samambaia_door_top'] = com_caracol(b, espiral(8, 8, 5, .4, 1.75, np.pi / 2, -1), R_caracol)
T['samambaia_door_bottom'] = letras("""
qPPPPPPPPPPPPPPq
qPkkkkkkkkkkkkPq
qPkPPPPpcPPPPkPq
qPkPCcPpcPcCPkPq
qPkPPccpcccPPkPq
qPkPPPpccpPPPkPq
qPkCCcPpcPcCCkPq
qPkPPccpcccPPkPq
qPkPPPpzcpPPPkPq
qPkCccPpcPccCkPq
qPkPPzcpcczPPkPq
qPkPPPpzcpPPPkPq
qPkPPPPpzpPPPkPq
qPkkkkkkkkkkkkPq
qPPPPPPPPPPPPPPq
qqqqqqqqqqqqqqqq""", 11)
b = letras('\n'.join(['q' * 16, 'q' + 'P' * 14 + 'q', 'qP' + 'k' * 12 + 'Pq'] + ['qPk' + '.' * 11 + 'Pq'] * 11 + ['q' + 'Q' * 14 + 'q', 'q' * 16]), 12)
b = com_caracol(b, espiral(9, 7.5, 4.6, .4, 1.6, np.pi * .75, 1), R_caracol)
for i, (x, y) in enumerate(((5, 11), (4, 12), (3, 13), (4, 13), (5, 12), (6, 11))): b[y, x] = pinta(nivel(R_caracol, np.full((1, 1), (.9, .8, .7, .3, .3, .4)[i])), R_caracol)[0, 0]
T['samambaia_trapdoor'] = b
for f in ('salgueiro', 'samambaia'):
    for p in ('top', 'bottom'): T[f'{f}_door_{p}'] = sobre(T[f'{f}_door_{p}'], metal(f'block/dark_oak_door_{p}'))

# ---- mudas ----
T['salgueiro_sapling'] = letras("""
................
.....wWWWw......
...wWWWWWWWw....
..WWWWWwWWWWW...
.WWwWWWWWWwWWW..
.WwWWwfWwWWWwWw.
wW.wW.Ff.Ww.wWw.
Ww.w..Ff.w..w.W.
w..W.fFf.W..W.w.
W..w..Ffd...w.W.
v.....Ffd...v.w.
......Ffd.....v.
.....FFfd.......
.....FFfdd......
....FFFffdd.....
................""", 3, .02)
s = letras("""
................
................
................
................
................
......c..c......
.......cc.......
...zccccccccz...
..c...cPkc..c...
......cPkc......
......PPk.......
......PkP.......
......PPk.......
......PkP.......
.....PPPkk......
................""", 3, .02)
for cx, cy, r, a, sn in ((4, 4.5, 3.5, 1.2, 1), (12, 4.5, 3.5, 1.9, -1), (3, 10.5, 2.1, -1.2, -1), (13, 10.5, 2.1, -1.9, 1)):
    L = np.zeros((16, 16)); m = np.zeros((16, 16), bool); broto(cx, cy, r + .1, a, sn, L, m, False); s = sobre(s, pinta(nivel(R_caracol, L), R_caracol, m))
T['samambaia_sapling'] = s

# ---- construcao ----
# 1 espinha de peixe nas duas madeiras
t = np.where(xx < 8, xx, 15 - xx) + yy; faixa = (t // 4) % 2; pos = t % 4
a, b = nivel(R_menta, np.choose(pos, [.95, .72, .62, .12]) + grao(21, .05, False)), nivel(R_ameixa, np.choose(pos, [.95, .68, .58, .05]) + grao(22, .05, False))
T['piso_espinha'] = sobre(pinta(a, R_menta), pinta(b, R_ameixa, faixa == 1))
# 2 telhado de tabuinhas de samambaia: pontas de comprimento desigual
L = np.zeros((16, 16)); rng = np.random.default_rng(6); sorte = [[(rng.integers(0, 2), rng.uniform(-.1, .1)) for _ in range(4)] for _ in range(4)]
for r in range(5):                                             # de baixo para cima, a de cima cobre a de baixo
    fila = (3 - r) % 4; larg = [(5, 4, 4, 3), (4, 3, 5, 4), (3, 5, 4, 4), (4, 4, 3, 5)][fila]; x = (0, 2, 1, 3)[fila]
    for w, (c, tom) in zip(larg, sorte[fila]):
        for i in range(w):
            for j in range(5 + c):
                y = (fila * 4 + j) % 16
                if r == 4 and j < 4: continue                     # so a ponta que passa para o bloco de baixo
                v = .5 + .09 * j + tom
                if i == w - 1: v = .12
                if j == 4 + c: v = .95 + tom if i < w - 1 else .2
                L[y, (x + i) % 16] = v
        x += w
T['telhado_tabuinhas'] = pinta(nivel(R_ameixa, L + grao(7, .04)), R_ameixa)
# 3 cobogo de petalas
u, v = xx - 7.5, yy - 7.5; furo = np.zeros((16, 16), bool)
for sx, sy in ((1, 1), (1, -1)):
    p, q = np.abs(u * sx + v * sy) / 1.414, (u * sx - v * sy) / 1.414
    furo |= ((p - 5) / 3.6) ** 2 + (q / 2.1) ** 2 < 1              # quatro petalas em x
furo |= (np.abs(u) + np.abs(np.abs(v) - 7.5) < 3) | (np.abs(v) + np.abs(np.abs(u) - 7.5) < 3)   # losangos entre um bloco e outro
L = np.full((16, 16), .62) + grao(31, .05)
L[np.roll(furo, 1, 0) & ~furo] = .98; L[np.roll(furo, -1, 0) & ~furo] = .2
T['cobogo_salgueiro'] = pinta(nivel(R_menta, L), R_menta, ~furo)
# 4 lanterna de papel com caracol
b = letras("""
kqqqqqqqqqqqqqqk
qPPPPPPPPPPPPPPq
qPkkkkkkkkkkkkPq
qPkyyyyyyyyyykPq
qPkyyYYYYYYyykPq
qPkyYYYYYYYYykPq
qPkyYYYYYYYYykPq
qPkyYYYYYYYYykPq
qPkyYYYYYYYYykPq
qPkyYYYYYYYYykPq
qPkyYYYYYYYYykPq
qPkyyYYYYYYyykPq
qPkyyyyyyyyyykPq
qPkkkkkkkkkkkkPq
qPPPPPPPPPPPPPPq
kqqqqqqqqqqqqqqk""", 5, .02)
T['lanterna_caracol'] = com_caracol(b, espiral(8, 8, 3.9, .4, 1.4, np.pi / 2, -1), R_luz[:2], 1)
# 5 tabua entalhada com o Blub
T['entalhe_blub'] = letras("""
SSSSSSSSSSSSSSSS
SLLLLLLLLLLLLLLS
SLMSSSMMMSSSMMMS
SLMSLSMMMSLSMMMS
SLMSLSMMMSLSMMMS
SLSSLSSSSSLSSMMS
SLSLLLLLLLLLSMMS
SLSLMMMMMMMMSMMS
SLSLMMMMMMMMSMMS
SLSSSMMMMMSSSMMS
SLSMMMSSSMMMSMMS
SLSMMMMMMMMMSMMS
SLSSSSSSSSSSSMMS
SLMLLLLLLLLLLMMS
SLMMMMMMMMMMMMMS
SSSSSSSSSSSSSSSS""", 14)

if __name__ == '__main__':
    for n, a in T.items(): salvar(a, f'{OUT}/{n}.png'); m = medir(a); print(f"{n:28s} viz {m['vizinhos']} L {m['L']} C {m['C']} h {m['matiz']} cob {m['px']*100//256}%")
    ns = list(T); im = Image.new('RGBA', (7 * 150, (len(ns) + 6) // 7 * 165), (237, 148, 148, 255)); d = ImageDraw.Draw(im)
    for i, n in enumerate(ns):
        t = Image.fromarray(np.clip(np.rint(T[n]), 0, 255).astype(np.uint8), 'RGBA').resize((144, 144), 0); im.paste(t, (i % 7 * 150, i // 7 * 165 + 14), t); d.text((i % 7 * 150, i // 7 * 165), n, fill='black')
    im.save('/tmp/fol.png')
