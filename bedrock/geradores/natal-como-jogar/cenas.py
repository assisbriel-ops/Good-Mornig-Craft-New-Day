"""As 4 maquetes do Como jogar. uso: python3 cenas.py SAIDA [so,estas]"""
import sys
from cena3d import *
from PIL import ImageDraw
W, H = 1024, 608
b = lambda n, t=None: tex('blocks/' + n, t); it = lambda n: tex('items/' + n)
GRAMA = dict(cima=b('grass_carried'), lado=b('grass_side_carried'), baixo=b('dirt')); TERRA = b('dirt'); PEDRA = b('stone')
MESA = dict(cima=b('crafting_table_top'), s=b('crafting_table_front'), lado=b('crafting_table_side'))
TRONCO = dict(cima=b('log_oak_top'), lado=b('log_oak')); FOLHA = b('leaves_oak_opaque')
def pele(n, fino=False): return tex(SKIN + ('slim/' if fino else 'wide/') + n + '.png'), 'geometry.humanoid.custom' + ('Slim' if fino else '')
def pessoa(c, n, pos, yaw, pose={}, fino=False, item=None, esc=.9375):
    t, g = pele(n, fino); m = c.bicho(g, t, pos, yaw, pose, some=('cape', 'leftItem', 'rightItem'), esc=esc)
    if item is not None:                                  # cabo na mao direita, lamina para a frente e para cima
        def f(P):
            x, y, z = P[:, 0] - 3.5, P[:, 1] - 3.5, P[:, 2]; a = np.radians(10); k = .95
            return m(np.stack([-6 + z * k, 13.2 + (y * np.cos(a) - x * np.sin(a)) * k * 1, -1.5 - (x * np.cos(a) + y * np.sin(a)) * k], 1), 'rightArm')
        c.item(item, f)
def deitado(c, t, x, y, z, esc=.8, giro_=0):
    a = np.radians(giro_); h = t.shape[0]
    def f(P):
        u, v = (P[:, 0] / h - .5) * esc, (.5 - P[:, 1] / h) * esc
        return np.stack([x + u * np.cos(a) - v * np.sin(a), y + .03 + P[:, 2] * .05, z + u * np.sin(a) + v * np.cos(a)], 1)
    c.item(t, f)
def cama(c, x, z, y=0):
    """cabeceira em z, pe em z+1"""
    c.caixa((x, y + 3 / 16, z), (x + 1, y + 9 / 16, z + 1), dict(cima=b('bed_head_top'), lado=b('bed_head_side')), so=())
    ht, ft = np.rot90(b('bed_head_top'), 0), np.rot90(b('bed_feet_top'), 0)
    Y = y + 9 / 16
    c.quad([(x, Y, z), (x + 1, Y, z), (x, Y, z + 1)], ht); c.quad([(x, Y, z + 1), (x + 1, Y, z + 1), (x, Y, z + 2)], ft)
    c.quad([(x + 1, y + 1, z + 1), (x + 1, y + 1, z), (x + 1, y, z + 1)], b('bed_head_side')); c.quad([(x + 1, y + 1, z + 2), (x + 1, y + 1, z + 1), (x + 1, y, z + 2)], b('bed_feet_side'))
    c.quad([(x, y + 1, z + 2), (x + 1, y + 1, z + 2), (x, y, z + 2)], b('bed_feet_end'))
def bau(c, x, z, y=0):
    m = 1 / 16; c.caixa((x + m, y, z + m), (x + 1 - m, y + 14 / 16, z + 1 - m), dict(cima=b('chest_top'), s=b('chest_front'), lado=b('chest_side')), uv='cheio')
def porta(c, x, y, z):
    for i, n in enumerate(('door_wood_lower', 'door_wood_upper')): c.caixa((x, y + i, z), (x + 1, y + 1 + i, z + 3 / 16), dict(s=b(n), lado=b('planks_oak'), cima=b('planks_oak')), so=['s'], uv='cheio')
def vidro(c, x, y, z): c.quad([(x + 1, y + 1, z + 1), (x + 1, y + 1, z), (x + 1, y, z + 1)], b('glass'))
def barco(c, x, z, y=0):
    t = b('planks_oak'); p = 2 / 16; L, A = 2.0, 1.1
    c.caixa((x + p, y, z + p), (x + L - p, y + p, z + A - p), t); c.caixa((x + p, y + p, z), (x + L - p, y + 7 / 16, z + p), t); c.caixa((x + p, y + p, z + A - p), (x + L - p, y + 7 / 16, z + A), t)
    c.caixa((x, y + p, z + p), (x + p, y + 8 / 16, z + A - p), t); c.caixa((x + L - p, y + p, z + p), (x + L, y + 8 / 16, z + A - p), t)
def abelha(c, pos, yaw): c.bicho('geometry.bee', tex('entity/bee/bee_nectar'), pos, yaw, esc=.8)
def papel():
    """fundo: a folha do livro de receitas da GM, esticada, sem a capa vermelha"""
    a = Image.open(T + 'ui/gm/livro/pagina.png').convert('RGB').crop((8, 6, 118, 71)); return a.resize((W // 4, H // 4), 3).resize((W, H), 0).convert('RGBA')
def rotulos(m):
    """numera cada nuvem solta"""
    R = np.zeros(m.shape, int); k = 0
    for y, x in zip(*np.where(m)):
        if R[y, x]: continue
        k += 1; pilha = [(y, x)]; R[y, x] = k
        while pilha:
            a, b_ = pilha.pop()
            for i in (-1, 0, 1):
                for j in (-1, 0, 1):
                    p, q = a + i, b_ + j
                    if 0 <= p < m.shape[0] and 0 <= q < m.shape[1] and m[p, q] and not R[p, q]: R[p, q] = k; pilha.append((p, q))
    return R
def ceu():
    """fundo: o sol em espiral e o ceu da capa de mundo da GM"""
    a = np.array(Image.open(T + 'ui/missing_pack_icon.png').convert('RGB')).astype(float); f = a[:38]
    col = np.median(f, 1); y = np.linspace(0, 76, 152); i = np.interp(y, np.arange(76), np.concatenate([np.arange(38), np.full(38, 37)])); g = np.stack([np.interp(i, np.arange(38), col[:, k]) for k in range(3)], 1)
    g = np.repeat(g[:, None], 256, 1); r = np.random.RandomState(4); g += r.randint(-3, 4, g.shape[:2])[..., None]
    o = Image.fromarray(g.clip(0, 255).astype(np.uint8)).convert('RGBA'); s = np.array(Image.open(T + 'environment/sun.png').convert('RGB')); m = (s.max(2) > 215)
    s = Image.fromarray(np.dstack([s, m * 255]).astype(np.uint8)); s = s.crop(s.getbbox()); k = 4; s = s.resize((s.width * k, s.height * k), 0); o.alpha_composite(s, (158, 22))
    n = np.array(Image.open(T + 'environment/clouds.png').convert('RGBA')); m = n[..., 3] > 60; R = rotulos(m); tam = np.bincount(R.ravel()); tam[0] = 0
    for i, (x, y) in zip([k for k in np.argsort(-tam) if k not in set(np.concatenate([R[0], R[-1], R[:, 0], R[:, -1]])) and np.ptp(np.where(R == k)[1]) < 60 and np.ptp(np.where(R == k)[0]) < 30][:5], ((14, 14), (52, 52), (6, 74), (214, 6), (212, 116))):
        q = n.copy(); q[..., 3] = (R == i) * 225; q = Image.fromarray(q); o.alpha_composite(q.crop(q.getbbox()), (x, y))
    return o.resize((W, H), 0)
def linha(im, a, d, k=4):
    """fio claro com sombra, no grao de 4 px"""
    q = ImageDraw.Draw(im); (x0, y0), (x1, y1) = a, d
    q.rectangle((min(x0, x1), y0 + k, max(x0, x1), y0 + 2 * k - 1), fill=(70, 44, 36, 255)); q.rectangle((min(x0, x1), y0, max(x0, x1), y0 + k - 1), fill=(250, 246, 238, 255))
def cartao(im, t, x, y, k=5):
    """quadradinho do inventario com o item dentro"""
    f = Image.open(T + 'ui/gm/inventario/fundo.png').convert('RGBA').crop((7, 83, 25, 101)).resize((18 * k, 18 * k), 0); q = ImageDraw.Draw(im)
    q.rectangle((x - 8, y - 8, x + 18 * k + 7, y + 18 * k + 11), fill=(70, 44, 36, 255)); q.rectangle((x - 8, y - 8, x + 18 * k + 7, y + 18 * k + 7), fill=(250, 246, 238, 255)); im.paste(f, (x, y))
    i = Image.fromarray(t).crop((0, 0, 16, 16)).resize((16 * k, 16 * k), 0) if isinstance(t, np.ndarray) else t; im.alpha_composite(i, (x + (18 * k - i.width) // 2, y + (18 * k - i.height) // 2))
# ---------------------------------------------------------------- cenas
def abrigo():
    c = Cena()
    for x in range(3):
        for z in range(3):
            for y in range(2): c.bloco(x, y, z, TERRA)
            c.bloco(x, 2, z, GRAMA)
    for y in (0, 1): c.ocup.pop((1, y, 2))
    c.ocup.pop((2, 1, 1)); vidro(c, 2, 1, 1)
    c.bloco(0, 3, 0, GRAMA); c.bloco(-1, 0, 1, GRAMA); c.bloco(3, 0, 0, GRAMA); c.bloco(2, 0, 2, PEDRA)
    porta(c, 1, 0, 2.72)
    c.planta(0, 4, 0, b('flower_oxeye_daisy')); c.planta(1, 3, 1, b('tallgrass'), .8); c.planta(2, 3, 0, b('flower_rose')); c.planta(3, 1, 0, b('tallgrass'), .8)
    c.planta(2.2, 0, 3.2, b('torch_on'), luz=1.05)
    c.caixa((-1.1, 0, 3.3), (-.1, 1, 4.3), MESA, uv='cheio')
    pessoa(c, 'ari', (.3, 0, 5.3), 145, dict(rightArm=(0, 0, -145), leftArm=(8, 0, -6), head=(0, 10, 0)))
    return render(c, W, H, 94, (1.15, 1.75, 1.95), chao=0)
def bancada():
    c = Cena(); beira = GRAMA['lado'][5:13]
    for x in range(3):
        for z in range(3): c.caixa((x, -.5, z), (x + 1, 0, z + 1), dict(cima=GRAMA['cima'], lado=beira), so=['cima'] + (['s'] if z == 2 else []) + (['e'] if x == 2 else []), uv='cheio')
    c.caixa((1, 0, 1), (2, 1, 2), MESA)
    pessoa(c, 'makena', (.35, 0, 1.5), 105, dict(rightArm=(-48, 0, 0), leftArm=(-20, 0, -4), head=(12, 0, 0)), item=it('iron_axe'))
    t = it('bread'); deitado(c, t, 1.5, 1.0, 1.5, .55, 20)
    c.planta(0, 0, 2, b('tallgrass'), .7); c.planta(2, 0, 0, b('flower_dandelion'))
    c.bicho('geometry.chicken', tex('entity/chicken'), (2.75, 0, 2.35), 150, esc=.95)
    f = -.5
    cama(c, -2.1, -.6, f); bau(c, 1.6, -2.1, f); c.caixa((2.75, f, -2.1), (3.75, f + 1, -1.1), dict(cima=b('planks_oak'), lado=b('bookshelf')), uv='cheio')
    barco(c, -.9, 3.9, f)
    deitado(c, it('book_normal'), 4.2, f, .9, .9, 30)
    return render(c, W, H, 108, (1.4, .1, 1.35), chao=f)
def mina():
    c = Cena(); P = lambda x, y, z, t: c.bloco(x, y, z, t)
    alt = {(0, 0): 4, (1, 0): 3, (0, 1): 3, (2, 0): 2, (1, 1): 1, (0, 2): 2, (2, 1): 1, (1, 2): 1, (0, 3): 1, (3, 0): 1, (2, 2): 0, (3, 1): 1}
    gr = {(0, 1), (0, 2), (2, 0), (3, 0), (3, 1)}
    for (x, z), h in alt.items():
        for y in range(h): P(x, y, z, (GRAMA if y == h - 1 else TERRA) if (x, z) in gr else PEDRA)
    P(0, 3, 0, b('iron_ore')); P(1, 2, 0, b('coal_ore')); P(0, 0, 3, b('cobblestone')); P(1, 0, 2, PEDRA); P(0, 1, 1, PEDRA)
    c.planta(3, 1, 1, b('flower_cornflower')); c.planta(2, 2, 0, b('tallgrass'), .8); c.planta(1, 1, 1, b('torch_on'), luz=1.05)
    pessoa(c, 'zuri', (.5, 2, 2.45), 112, dict(rightArm=(-95, 0, 0), leftArm=(14, 0, -4), head=(0, 0, 0)), item=it('iron_pickaxe'))
    return render(c, W, H, 97, (1.2, 1.55, 1.2), chao=0)
def boasvindas():
    c = Cena(); agua = b('water_still_grey', (92, 176, 178))
    alt = {}
    for x in range(6):
        for z in range(6): alt[x, z] = 1
    for x in range(3):
        for z in range(2): alt[x, z] = 1
    lago = {(3, 3), (4, 3), (3, 4), (4, 4), (5, 4), (5, 3), (3, 5), (4, 5)}
    for q in ((5, 0), (0, 5), (5, 5)): alt.pop(q)
    lago &= set(alt)
    for (x, z), h in alt.items():
        for y in range(-1, h):
            if (x, z) in lago and y == 0: continue
            c.bloco(x, y, z, (b('sand') if y == -1 and (x, z) in lago else GRAMA if y == h - 1 else PEDRA if y == -1 else TERRA))
    for x, z in ((2, 4), (2, 3), (3, 2), (2, 5), (4, 2)): c.bloco(x, 0, z, b('sand'))
    for x, z in lago:
        fs = ['cima'] + [f for f, (i, k) in dict(s=(0, 1), e=(1, 0)).items() if (x + i, z + k) not in alt]
        c.caixa((x, 0, z), (x + 1, .86, z + 1), agua, so=fs, alfa=.55)
    # arvore com ninho
    for y in range(1, 4): c.bloco(1, y, 0, TRONCO)
    for x in range(0, 3):
        for z in range(-1, 2): 
            for y in (3, 4):
                if ((x, z) != (1, 0) or y == 4) and not (y == 4 and (x, z) in ((2, 1), (0, 1), (2, -1), (0, -1))): c.bloco(x, y, z, FOLHA)
    c.caixa((1, 2, 1), (2, 3, 2), dict(cima=b('bee_nest_top'), s=b('bee_nest_front_honey'), lado=b('bee_nest_side'), baixo=b('bee_nest_bottom')))
    abelha(c, (3.4, 2.3, 1.9), 120); abelha(c, (.2, 2.5, 2.6), 200)
    pessoa(c, 'steve', (1.0, 1, 3.6), 150, dict(rightArm=(0, 0, -150), leftArm=(10, 0, -5), head=(0, 10, 0)))
    c.bicho('geometry.pig.v3', tex('entity/pig/pig_v3'), (4.4, 1, 1.15), 125)
    c.bicho('geometry.frog', tex('entity/frog/temperate_frog'), (2.6, 1, 4.6), 130, esc=1.2)
    for x, z, a in ((4, 3, 0), (3, 4, 1)): c.quad([(x, .9, z), (x + 1, .9, z), (x, .9, z + 1)], np.rot90(b('carried_waterlily'), a))
    c.planta(3, 1, 0, b('flower_rose')); c.planta(0, 1, 2, b('tallgrass'), .8); c.planta(4, 0, 4, b('seagrass_carried'), .7); c.planta(2, 1, 1, b('flower_oxeye_daisy')); c.planta(5, 1, 2, b('flower_cornflower'))
    return render(c, W, H, 71, (2.5, 1.15, 2.5))
C = dict(building_a_shelter=abrigo, crafting_table=bancada, mining=mina, welcome=boasvindas)
def bloquinho(t):
    c = Cena(); c.caixa((0, 0, 0), (1, 1, 1), t); return render(c, 72, 78, 45, (.5, .5, .5))
def montar(n):
    o = ceu() if n == 'welcome' else papel()
    if n == 'mining':
        linha(o, (300, 74), (470, 74)); linha(o, (640, 190), (800, 190)); linha(o, (170, 452), (290, 452))
    o.alpha_composite(C[n]())
    if n == 'mining': cartao(o, it('raw_iron'), 210, 30); cartao(o, it('coal'), 800, 146); cartao(o, bloquinho(b('cobblestone')), 80, 408)
    return o.convert('RGB')
if __name__ == '__main__':
    for n in C:
        if len(sys.argv) < 3 or n in sys.argv[2].split(','): montar(n).save(f'{sys.argv[1]}/{n}.png'); print(n)
