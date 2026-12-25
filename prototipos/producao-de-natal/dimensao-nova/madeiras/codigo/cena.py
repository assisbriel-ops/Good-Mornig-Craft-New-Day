"""Cena montada (bloco em perspectiva isometrica) e prancha numerada."""
from base import *
from gm_tools import _f
S = 32                                                             # meia largura do bloco, em px
def tx(n):
    for p in (f'{OUT}/{n}.png', os.path.dirname(AQUI) + f'/terreno/texturas/{n}.png', os.path.dirname(AQUI) + f'/terreno/{n}.png'):
        if os.path.exists(p): return abrir(p)
    return gm('block/' + n)
def pil(a, luz=1):
    a = a.copy(); a[..., :3] *= luz; return Image.fromarray(np.clip(np.rint(a), 0, 255).astype(np.uint8), 'RGBA')
memo = {}
def face(a, tipo, chave):
    """tipo: top, esq (frente voltada a esquerda), dir."""
    k = (chave, tipo)
    if k in memo: return memo[k]
    e = 16; im = pil(a, {'top': 1, 'esq': .86, 'dir': .72}[tipo]).resize((16 * e, 16 * e), 0); n = 16 * e
    if tipo == 'top': d = (n/(2*S), n/S, -n/2, -n/(2*S), n/S, n/2); tam = (2*S, S)
    elif tipo == 'esq': d = (n/S, 0, 0, -n/(2*S), n/S, 0); tam = (S, S + S // 2)
    else: d = (n/S, 0, 0, n/(2*S), n/S, -n/2); tam = (S, S + S // 2)
    memo[k] = im.transform(tam, Image.AFFINE, d, Image.NEAREST); return memo[k]
class Cena:
    def __init__(s): s.b = {}
    def por(s, x, y, z, topo, lado=None, tipo='cubo', frente=None): s.b[(x, y, z)] = (topo, lado or topo, tipo, frente)
    def desenhar(s, w, h, ox, oy, ceu):
        im = Image.new('RGBA', (w, h), ceu); vaz = lambda n: (tx(n)[..., 3] < 128).any()
        for (x, y, z), (t, l, tipo, fr) in sorted(s.b.items(), key=lambda i: (i[0][0] + i[0][2] + i[0][1], i[0][1])):
            px, py = ox + (x - z) * S, oy + (x + z) * S // 2 - y * S
            if tipo == 'cruz':
                g = pil(tx(t)).resize((int(S * 1.4), int(S * 1.25)), 0); im.alpha_composite(g, (px + S - g.width // 2, py + S // 4)) ; continue
            def coberto(d):
                v = s.b.get((x + d[0], y + d[1], z + d[2])); return v and v[2] == 'cubo' and not vaz(v[1])
            if tipo == 'cubo':
                if not coberto((0, 1, 0)): im.alpha_composite(face(tx(t), 'top', t), (px, py))
                if not coberto((0, 0, 1)): im.alpha_composite(face(tx(l), 'esq', l), (px, py + S // 2))
                if not coberto((1, 0, 0)): im.alpha_composite(face(tx(fr or l), 'dir', fr or l), (px + S, py + S // 2))
            else: im.alpha_composite(face(tx(t), tipo, t), (px + (S if tipo == 'dir' else 0), py + S // 2))   # painel fino na face da frente
        return im

def montar(grama, terra, w=1000, h=760, ox=425, oy=236):
    c = Cena(); NX, NZ = 16, 12
    for x in range(NX):
        for z in range(NZ):
            c.por(x, 0, z, *grama); 
    for z in range(8, NZ): 
        for x in (9, 10): c.por(x, 0, z, 'piso_espinha', terra)
    # casinha: x 7..12, z 3..7
    for y in range(1, 4):
        for x in range(7, 13):
            for z in range(3, 8):
                if x in (7, 12) or z in (3, 7):
                    quina = x in (7, 12) and z in (3, 7)
                    c.por(x, y, z, 'samambaia_log_top' if quina else 'salgueiro_planks', 'samambaia_log' if quina else 'salgueiro_planks')
    c.por(9, 1, 7, 'salgueiro_door_bottom', tipo='esq'); c.por(9, 2, 7, 'salgueiro_door_top', tipo='esq')
    for x in (8, 11): c.por(x, 2, 7, 'cobogo_salgueiro')
    c.por(9, 3, 7, 'entalhe_blub'); c.por(10, 2, 7, 'salgueiro_planks')
    for z in (4, 6): c.por(12, 2, z, 'salgueiro_trapdoor', tipo='dir')
    c.por(12, 1, 5, 'samambaia_door_bottom', tipo='dir'); c.por(12, 2, 5, 'samambaia_door_top', tipo='dir')
    # telhado em degraus
    for k in range(3):
        for x in range(7 + k, 13 - k):
            for z in range(3 + k, 8 - k): c.por(x, 4 + k, z, 'telhado_tabuinhas')
    c.por(8, 1, 10, 'samambaia_stripped_log_top', 'samambaia_stripped_log'); c.por(8, 2, 10, 'lanterna_caracol')
    c.por(11, 1, 10, 'samambaia_stripped_log_top', 'samambaia_stripped_log'); c.por(11, 2, 10, 'lanterna_caracol')
    # salgueiro: tronco 2x2 embaixo, afinando
    for x in (2, 3):
        for z in (5, 6):
            for y in range(1, 5): c.por(x, y, z, 'salgueiro_log_top', 'salgueiro_log')
    for x, z in ((1, 6), (3, 7), (4, 6), (2, 7)): c.por(x, 1, z, 'salgueiro_log')
    for y in (5, 6): c.por(2, y, 5, 'salgueiro_log_top', 'salgueiro_log')
    for y, r in ((5, 3.4), (6, 3.3), (7, 2.5), (8, 1.5)):
        for x in range(-2, 7):
            for z in range(1, 11):
                if np.hypot(x - 2.5, z - 5.5) <= r and (x, y, z) not in c.b: c.por(x, y, z, 'salgueiro_leaves')
    for x, z, n in ((0, 7, 2), (1, 8, 3), (2, 8, 2), (3, 8, 3), (4, 8, 1), (5, 7, 2), (5, 6, 3), (5, 5, 2), (5, 4, 1)):
        for i in range(n): c.por(x, 4 - i, z, 'salgueiro_fios' if i < n - 1 else 'salgueiro_fios_ponta', tipo='cruz')
    # samambaia gigante
    for bx, bz, alt in ((14, 1, 6),):
        for y in range(1, alt + 1): c.por(bx, y, bz, 'samambaia_log_top', 'samambaia_log')
        for dx in range(-2, 3):
            for dz in range(-2, 3):
                if abs(dx) + abs(dz) <= 2: c.por(bx + dx, alt + 1, bz + dz, 'samambaia_leaves')
        for dx, dz in ((2, 0), (-2, 0), (0, 2), (0, -2)): c.por(bx + dx, alt, bz + dz, 'samambaia_leaves')
        c.por(bx, alt + 2, bz, 'samambaia_leaves')
    c.por(5, 1, 10, 'samambaia_sapling', tipo='cruz'); c.por(2, 1, 10, 'salgueiro_sapling', tipo='cruz')
    for x, z, n in ((0, 9, 'capim_rosa'), (7, 9, 'capim_azul'), (6, 10, 'capim_rosa'), (13, 7, 'capim_rosa'), (14, 9, 'capim_azul'), (12, 10, 'capim_rosa'), (13, 11, 'capim_azul'), (15, 5, 'capim_rosa'), (3, 11, 'capim_rosa')):
        try: tx(n); c.por(x, 1, z, n, tipo='cruz')
        except FileNotFoundError: pass
    return c.desenhar(w, h, ox, oy, (112, 212, 200, 255))

def prancha():
    f1, f2, f3 = _f(44), _f(28), _f(21); W = 2000; bg = (247, 240, 226); tinta = (70, 58, 54); suave = (128, 108, 100)
    ce = montar(('grama_rosa_topo', 'grama_rosa_lado'), 'terra').resize((2000, 1520), 0).convert('RGB')
    conj = [('1  Salgueiro branco', 'Como no anúncio: tronco quase preto, copa branca e fios. A madeira menta, a porta e o alçapão são palpite nosso.', 'salgueiro'),
            ('2  Samambaia gigante', 'Palpite nosso: madeira cor de ameixa e folhas enroladas em caracol.', 'samambaia')]
    solo = [('3  Piso espinha de peixe', 'piso_espinha'), ('4  Telhado de tabuinhas', 'telhado_tabuinhas'), ('5  Cobogó de flor', 'cobogo_salgueiro'), ('6  Lanterna caracol', 'lanterna_caracol'), ('7  Entalhe do Blub', 'entalhe_blub')]
    im = Image.new('RGB', (W, 1520 + 2 * 480 + 440), bg); d = ImageDraw.Draw(im); im.paste(ce, (0, 0))
    def peca(n, x, y, e): t = pil(tx(n)).resize((16 * e, 16 * e), 0); im.paste(t, (x, y), t)
    y = 1545
    for tit, sub, k in conj:
        d.text((40, y), tit, fill=tinta, font=f1); d.text((40, y + 58), sub, fill=suave, font=f3)
        ps = [('tronco', 'log'), ('topo', 'log_top'), ('descascado', 'stripped_log'), ('topo', 'stripped_log_top'), ('tábua', 'planks'), ('porta', None), ('alçapão', 'trapdoor'), ('folhas', 'leaves'), ('muda', 'sapling')]
        if k == 'salgueiro': ps.append(('fios', 'fios'))
        for i, (nome, p) in enumerate(ps):
            x = 40 + i * 194
            if p is None: peca(k + '_door_top', x, y + 110, 9); peca(k + '_door_bottom', x, y + 254, 9)
            elif p == 'fios': peca(k + '_fios', x, y + 110, 9); peca(k + '_fios_ponta', x, y + 254, 9)
            else: peca(f'{k}_{p}', x, y + 110, 10)
            d.text((x, y + 410 if p in (None, 'fios') else y + 280), nome, fill=tinta, font=f2)
        y += 480
    for i, (tit, n) in enumerate(solo):
        x = 40 + i * 392; d.text((x, y), tit, fill=tinta, font=f2)
        for a in range(2):
            for b in range(2): peca(n, x + a * 128, y + 50 + b * 128, 8)
    d.text((40, y + 330), 'Do 3 ao 7: palpite nosso (o Blub é um bichinho já confirmado). O chão da cena é do chat do terreno.', fill=suave, font=f3)
    im.save(AQUI + '/prancha.png')
if __name__ == '__main__': prancha()
