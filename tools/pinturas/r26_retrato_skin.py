from kit import *
import sys
# rodada 26: retratos de skins. Skin legada 64x32 (sem alfa: preto puro na camada de cima = vazio).
# Pixels da skin intactos, ampliados em blocos; luz suave do alto a esquerda (+-4% L), sombra no fundo, grao GM.
# Fundos medios/escuros para a camisa clara destacar (referencia_quadros_gm).


def ler_skin(p):
    a = np.array(Image.open(p).convert('RGBA')).astype(float)
    if a.shape[0] == 32:  # legado: preto puro na camada de cima = transparente
        cima = np.zeros_like(a, bool)[..., 0]; cima[0:16, 32:64] = True
        vazio = cima & (a[..., :3].sum(-1) == 0); a[vazio, 3] = 0
    return a


def partes(s):
    def r(x, y, w, h): return s[y:y + h, x:x + w].copy()
    def sob(base, top):
        m = top[..., 3:4] / 255.; base[..., :3] = base[..., :3] * (1 - m) + top[..., :3] * m; return base
    cabeca = sob(r(8, 8, 8, 8), r(40, 8, 8, 8))
    corpo = r(20, 20, 8, 12)
    braco_d = r(44, 20, 4, 12); braco_e = braco_d[:, ::-1].copy()
    return cabeca, corpo, braco_d, braco_e


def colar(t, px, x, y, k, alvo):
    """cola pixels da skin (rgba) ampliados k vezes em (x,y) na tela; marca 'alvo' (mascara da figura)."""
    lab = oklab(px[..., :3])
    for j in range(px.shape[0]):
        for i in range(px.shape[1]):
            if px[j, i, 3] < 128: continue
            y0, x0 = y + j * k, x + i * k
            if y0 >= t.h or x0 >= t.w: continue
            t.lab[max(y0, 0):y0 + k, max(x0, 0):x0 + k] = lab[j, i]
            alvo[max(y0, 0):y0 + k, max(x0, 0):x0 + k] = True


def moldura_limpa(t, sombra=0.0):
    """so o anel de 1 px de madeira GM (mesma sequencia do kit); sombra opcional so no anel de dentro, sem misturar madeira"""
    w, h = t.w, t.h; seq = oklab(FRAME_SEQ)
    def faixa(n, k): return seq[(np.arange(n) + k) % len(seq)]
    if sombra:
        for (ys, xs) in [((1,), slice(1, w-1)), ((h-2,), slice(1, w-1)), (slice(2, h-2), (1,)), (slice(2, h-2), (w-2,))]:
            t.lab[ys, xs] = t.lab[ys, xs] - np.array([sombra, 0, 0])
    t.lab[0, :] = faixa(w, 0); t.lab[h-1, :] = faixa(w, 40)[::-1]
    t.lab[:, 0] = faixa(h, 17); t.lab[:, w-1] = faixa(h, 29)[::-1]


def retrato(skin, W, H, k, cab_xy, fundo, seed=261, mostrar_bracos=True, moldura=None):
    cab, corpo, bd, be = partes(skin)
    t = Tela(W, H, seed)
    t.lab[:] = t.rampa_campo(fundo, t.yy / H)
    fig = np.zeros((H, W), bool)
    cx, cy = cab_xy
    by = cy + 8 * k
    colar(t, corpo, cx, by, k, fig)
    if mostrar_bracos:
        colar(t, bd, cx - 4 * k, by, k, fig); colar(t, be, cx + 8 * k, by, k, fig)
    colar(t, cab, cx, cy, k, fig)
    # sombra da figura no fundo (desloca para baixo-direita, suave)
    som = np.roll(np.roll(fig, k, 0), k, 1) & ~fig
    lab = t.lab.copy(); lab[..., 0] -= .06 * t.suave(som, k * .6) * (~fig); t.lab = lab
    # luz do alto a esquerda so na figura
    luz = ((W - t.xx) / W * .5 + (H - t.yy) / H * .5 - .5) * .08
    t.lab[..., 0] += luz * fig
    t.grao(0.012, (~fig).astype(float)); t.grao(0.004, fig.astype(float))
    if moldura is None: t.moldura()
    else: moldura_limpa(t, moldura)
    return t.img()


CEU = ['#99CCEB', '#90C5E4', '#8BB3CD']          # ceu do polvo na praia
MADEIRA = ['#695539', '#634831', '#553C2C']      # parede do bicho da praia
GRAMA = ['#8EA637', '#759F33', '#6E982C']        # casa no morro / floresta clara
CREME = ['#E2D8BF', '#D9C6B6', '#BDB6A4']        # areia do polvo na praia + chao do bicho
NEVOA = ['#CCDEE9', '#B5CFDE', '#A5BBC8']        # ceu da casa no morro
OCRE = ['#F8C67F', '#F6B455', '#E2A349']         # block/hay_block_side

# fundos de mais contraste (rodada 3): rampas das las GM e madeira do bicho da praia
FUNDOS3 = {
    'louis':    [('azul profundo', ['#3E64B5', '#2C4A8E', '#213A71']),          # blue_wool
                 ('madeira escura', ['#634831', '#553C2C', '#3E3026']),          # parede do bicho da praia
                 ('verde musgo', ['#497A1A', '#35610F', '#284709'])],            # green_wool
    'charlie':  [('ouro', ['#F8C67F', '#F6B455', '#E2A349']),                    # hay_block_side
                 ('rosa', ['#F5B6B6', '#EEAAAA', '#EA8080']),                    # pink_wool
                 ('azul claro', ['#99CCEB', '#90C5E4', '#78ABE9'])],             # praia GM + light_blue_wool
    'talbot':   [('roxo', ['#8868DA', '#7E55D2', '#653CB9']),                    # purple_wool
                 ('azul profundo', ['#3E64B5', '#2C4A8E', '#213A71']),
                 ('creme', ['#E2D8BF', '#D9C6B6', '#BDB6A4'])],
    'whiskers': [('vermelho', ['#AC2929', '#8D1F1F', '#691616']),                # red_wool
                 ('azul noite', ['#2C4A8E', '#213A71', '#1D2227']),              # blue_wool + ceu do castelo
                 ('madeira escura', ['#634831', '#553C2C', '#3E3026'])],
}

def tom(hexes, L_alvo, C_fator):
    """mesma matiz da la GM; claridade media levada a L_alvo e croma multiplicado (envelhecer = menos croma)."""
    lab = oklab(de_hex(hexes)); lab[:, 0] += L_alvo - lab[:, 0].mean(); lab[:, 1:] *= C_fator
    return ['#%02X%02X%02X' % tuple(int(round(v)) for v in c) for c in rgb(lab)]


# rodada 4 (aprovada): fundos escolhidos pelo Gabriel, ajustados por valor contra a figura
# (cabeca/corpo medidos: louis 0,91/0,64 · charlie 0,56/0,30 · talbot 0,56/0,37 · whiskers 0,88/0,51)
FINAIS = {
    'louis':    tom(['#78ABE9', '#669CDF', '#528DD7'], .66, .80),   # light_blue_wool, abaixo da camisa e do rosto
    'charlie':  tom(['#AC2929', '#8D1F1F', '#691616'], .45, .55),   # red_wool envelhecido: entre o terno e o rosto
    'talbot':   tom(['#E59052', '#D88242', '#C96D29'], .72, .55),   # orange_wool envelhecido: acima da pele verde e da roupa
    'whiskers': tom(['#3E64B5', '#2C4A8E', '#213A71'], .38, .90),   # blue_wool, abaixo do casaco
}

if __name__ == '__main__':
    out = sys.argv[1]
    skins = dict(zip(['louis', 'charlie', 'talbot', 'whiskers'], sys.argv[2:6]))
    for n, p in skins.items():
        a = retrato(ler_skin(p), 32, 32, 2, (8, 4), FINAIS[n], moldura=0.0)
        Image.fromarray(a.astype(np.uint8)).save(f'{out}/1x1_retrato_{n}.png')
        print(n, FINAIS[n])
