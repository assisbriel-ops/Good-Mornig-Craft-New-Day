"""As 6 telas do Como jogar (inventario, primeira criacao e barra rapida; computador e celular). uso: python3 telas.py SAIDA"""
import sys, random
SAIDA = sys.argv[1]; sys.argv = ['x']
from cenas import *
sys.path.insert(0, '/mnt/project-files/interface-bedrock/celular')
import previa as cel
W, H, U = 1024, 544, T + 'ui/'
ab = lambda p: Image.open(p).convert('RGBA'); amp = lambda i, k: i.resize((i.width * k, i.height * k), 0)
def icone(n, k):
    """k = lado em px. bloco vira cubinho; item, o desenho"""
    if n.startswith('blocks/') or n in ('mesa', 'tora', 'bau'):
        t = dict(mesa=MESA, tora=TRONCO, bau=dict(cima=b('chest_top'), s=b('chest_front'), lado=b('chest_side'))).get(n) or tex(n)
        c = Cena(); c.caixa((0, 0, 0), (1, 1, 1), t); return render(c, k, k, k * .585, (.5, .5, .5))
    return Image.fromarray(it(n)).crop((0, 0, 16, 16)).resize((k, k), 0)
def por(im, n, cx, cy, k): im.alpha_composite(icone(n, k), (round(cx - k / 2), round(cy - k / 2)))
FONTE = ab(U + '../../font/default8.png')
def numero(im, n, x, y, alvo):
    """cartao de papel com o numero, na letra da GM, e o fio ate o alvo"""
    c = FONTE.width // 16; o = 48 + n; g = FONTE.crop((o % 16 * c, o // 16 * c, o % 16 * c + c, o // 16 * c + c)); g = g.crop(g.getbbox()); k = max(1, round(32 / g.height)); g = amp(g, k); q = ImageDraw.Draw(im)
    ax, ay = alvo; y0 = y + 24
    linha(im, (x if ax < x else x + 48, y0 - 2), (ax, y0 - 2)); q.rectangle((ax - 6, y0 - 6, ax + 9, y0 + 9), fill=(70, 44, 36, 255)); q.rectangle((ax - 6, y0 - 6, ax + 5, y0 + 5), fill=(250, 246, 238, 255))
    q.rectangle((x, y, x + 51, y + 55), fill=(70, 44, 36, 255)); q.rectangle((x, y, x + 47, y + 51), fill=(250, 246, 238, 255))
    s = Image.new('RGBA', g.size, (70, 44, 36, 255)); s.putalpha(g.getchannel('A')); im.alpha_composite(s, (x + (48 - g.width) // 2, y + (52 - g.height) // 2))
def mundo(w, h, k=4, topo=22, escuro=0):
    a = ab(REPO + '/assets/minecraft/textures/gui/realms/new_world.png'); cw, ch = -(-w // k), -(-h // k); x = min(8, 256 - cw)
    a = amp(a.crop((x, topo, x + cw, topo + ch)), k).crop((0, 0, w, h))
    if escuro: a.alpha_composite(Image.new('RGBA', a.size, (30, 20, 14, escuro)))
    return a
def arredonda(im, r, k=4):
    m = Image.new('L', (im.width // k, im.height // k), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, m.width - 1, m.height - 1), r // k, fill=255); im.putalpha(m.resize(im.size, 0)); return im
def ladrilho(t, w, h, k=4):
    i = amp(Image.fromarray(t).convert('RGBA'), k); o = Image.new('RGBA', (w, h))
    for x in range(0, w, i.width):
        for y in range(0, h, i.height): o.paste(i, (x, y))
    return o
def sombreado(im, caixa, tom):
    l = Image.new('RGBA', im.size); q = ImageDraw.Draw(l); q.rectangle(caixa, fill=tom); im.alpha_composite(l)
def monitor(dentro):
    """tela de computador com moldura da nossa madeira"""
    o = ladrilho(b('stripped_oak_log'), W, H)
    d = Image.fromarray(np.rot90(np.array(ladrilho(b('stripped_oak_log'), H, W)))); o.paste(d.crop((0, 0, W, 28)), (0, 0)); o.paste(d.crop((0, H - 36, W, H)), (0, H - 36))
    sombreado(o, (0, 0, W, 3), (255, 236, 200, 70)); sombreado(o, (0, H - 4, W, H), (40, 20, 10, 110)); sombreado(o, (24, 24, W - 25, H - 33), (40, 20, 10, 150))
    o.paste(dentro, (28, 28)); q = ImageDraw.Draw(o); q.rectangle((W - 84, H - 20, W - 61, H - 13), fill=(127, 204, 25, 255)); return o
DW, DH = W - 56, H - 64
def celular(dentro):
    """aparelho de pedra lisa sobre a folha de papel; a tela comeca em (32, 56)"""
    o = papel().resize((W, H), 0); w, h, x, y = 1016, 480, 4, 28; t = tex('blocks/stone_slab_top')[2:14, 2:14]
    s = arredonda(Image.new('RGBA', (w, h), (70, 44, 36, 255)), 40); s.putalpha(s.getchannel('A').point(lambda v: v * 90 // 255)); o.alpha_composite(s, (x, y + 16))
    o.alpha_composite(arredonda(Image.new('RGBA', (w, h), (92, 92, 92, 255)), 40), (x, y)); o.alpha_composite(arredonda(ladrilho(t, w - 8, h - 8), 36), (x + 4, y + 4))
    q = ImageDraw.Draw(o); q.rectangle((28, 52, 995, 491), fill=(60, 60, 60, 255)); q.rectangle((12, H // 2 - 36, 19, H // 2 + 35), fill=(92, 92, 92, 255)); o.paste(dentro, (32, 56)); return o
# ------------------------------------------------ computador (desenho a 2 px por ponto)
def mesa_inventario(grade={}, saida=None, bolsa={}, barra={}, receitas=()):
    p = ab(REPO + '/bedrock/previas/inventario.png').resize((676, 404), 0); im = Image.new('RGBA', p.size)
    im.paste(p, (0, 0)); a = np.array(im); v = (np.abs(a[..., :3].astype(int) - (120, 150, 120)).sum(2) < 6); a[v] = 0; im = Image.fromarray(a)
    f = amp(ab(U + 'gm/inventario/fundo.png'), 2); im.paste(f, (312, 60)); im.paste(p.crop((324, 62, 466, 224)), (324, 62)); im.paste(p.crop((466, 180, 502, 220)), (466, 180))
    for x, n in ((36, 'icon_recipe_construction'), (88, 'icon_recipe_equipment'), (138, 'icon_recipe_item'), (189, 'icon_recipe_nature'), (279, 'magnifyingGlass')):
        im.paste(p.crop((60, 180, 98, 216)), (x - 19, 22)); i = amp(ab(U + n + '.png'), 2); im.alpha_composite(i, (x - i.width // 2, 40 - i.height // 2))
    for i, n in grade.items(): por(im, n, 524 + i % 2 * 36, 112 + i // 2 * 36, 32)
    if saida: por(im, saida, 636, 138, 36)
    for i, n in bolsa.items(): por(im, n, 344 + i % 9 * 36, 244 + i // 9 * 36, 32)
    for i, n in barra.items(): por(im, n, 344 + i * 36, 361, 32)
    for i, n in enumerate(receitas): por(im, n, 44 + i % 7 * 36, 158 + i // 7 * 40, 32)
    return im
REC = ('blocks/planks_oak', 'mesa', 'stick', 'bau', 'door_wood', 'sign', 'boat_oak', 'wood_pickaxe', 'wood_axe', 'wood_sword', 'wood_shovel', 'bowl', 'ladder', 'item_frame')
REC = [n for n in REC if '/' in n or n in ('mesa', 'bau') or os.path.exists(T + f'items/{n}.png')]
BOLSA = {2: 'apple', 4: 'blocks/dirt', 13: 'coal', 19: 'blocks/cobblestone'}; BARRA = {0: 'iron_sword', 1: 'iron_pickaxe', 2: 'bread', 4: 'tora'}
def computador(ui, nums):
    d = mundo(DW, DH, escuro=105); x, y = (DW - ui.width) // 2 - 0, (DH - ui.height) // 2; d.alpha_composite(ui, (x, y)); o = monitor(d); x += 28; y += 28
    for n, lado, (ax, ay) in nums: numero(o, n, 40 if lado == 'e' else 928, y + ay - 24, (x + ax, 0))
    return o
# ------------------------------------------------ celular
def bolso(receitas):
    s = cel.Sim(); k = dict(cel.TELAS['Bancada de trabalho' if receitas else 'Inventário: fabricar']); el = k.pop('el'); k['itens'] = {}
    k['vars'] = cel.C2; k['esconder'] = list(k['esconder']) + ['crafting_table', 'expand', 'contract'] ; r = s.tela(el, 480, 216, **k)
    return r, s.pos
def jogo(w, h, sel=0, celular_=False):
    """o mundo da GM com a barra rapida, a vida e a espada na mao"""
    o = mundo(w, h, topo=26); u = lambda n: ab(U + n + '.png'); k = 3; l = Image.new('RGBA', (w // k, h // k)); lw, lh = l.size; x, y = (lw - 182) // 2, lh - (23 if celular_ else 24)
    # espada na mao
    c = Cena(); a = np.radians(28)
    def f(P): X, Y, Z = P[:, 0] - 3, P[:, 1] - 3, P[:, 2]; return np.stack([(X * np.cos(a) - Y * np.sin(a)) / 16, (X * np.sin(a) + Y * np.cos(a)) / 16, Z * 1.15 / 16], 1)
    c.item(it('iron_sword'), f); e = render(c, 420, 460, 300, (.12, .62, 0), yaw=-38, pitch=8); e = e.crop(e.getbbox()); espada(o, e)
    l.alpha_composite(u('hotbar_start_cap'), (x, y)); l.alpha_composite(u('hotbar_end_cap'), (x + 181, y))
    for i in range(9): l.alpha_composite(u(f'hotbar_{i}'), (x + 1 + 20 * i, y))
    l.alpha_composite(u('selected_hotbar_slot').crop((0, 0, 24, min(24, lh - y + 1))), (x - 1 + 20 * sel, y - 1))
    o.alpha_composite(amp(l, k)); 
    for i, n in {0: 'iron_sword', 1: 'iron_pickaxe', 2: 'bread', 4: 'tora'}.items(): por(o, n, (x + 11 + 20 * i) * k, (y + 11) * k, 48)
    l = Image.new('RGBA', l.size); hx, hy, fx = (4, 4, lw - 12) if celular_ else (x, y - 11, x + 173)
    for i in range(10):
        l.alpha_composite(u('heart_background'), (hx + 8 * i, hy)); l.alpha_composite(u('heart'), (hx + 8 * i, hy)); l.alpha_composite(u('hunger_background'), (fx - 8 * i, hy)); l.alpha_composite(u('hunger_full'), (fx - 8 * i, hy))
    o.alpha_composite(amp(l, k)); m = ab(T + 'gui/icons.png').crop((0, 0, 16, 16)); 
    if not celular_: o.alpha_composite(amp(m, 3), (w // 2 - 24, h // 2 - 24))
    return o, x * k, y * k
def espada(o, e):
    vis = int(e.height * .88); x = o.width - e.width - 20; y = o.height - vis; o.alpha_composite(e.crop((0, max(0, -y), e.width, vis)), (x, max(0, y)))
R = {}
R['first_craft_desktop'] = computador(mesa_inventario({0: 'tora'}, 'blocks/planks_oak', BOLSA, BARRA, REC), [(1, 'd', (578, 156)), (2, 'e', (24, 178))])
R['inventory_desktop'] = computador(mesa_inventario({}, None, BOLSA, BARRA, REC), [(1, 'd', (650, 280)), (2, 'd', (650, 361))])
d, x, y = jogo(DW, DH); o = monitor(d); numero(o, 1, 52, 28 + y + 33 - 24, (28 + x - 6, 0)); R['selecting_items_desktop'] = o
d, x, y = jogo(960, 432, celular_=True); o = celular(d); numero(o, 1, 72, 56 + y + 33 - 24, (32 + x - 6, 0)); R['selecting_items_mobile'] = o
for n, rec in (('first_craft_mobile', True), ('inventory_mobile', False)):
    r, pos = bolso(rec); cel_ = lambda i: ((39 + 14 + i % 6 * 28) * 2, (48 + 14 + i // 6 * 28) * 2)
    for i, k in (enumerate(REC) if rec else {3: 'apple', 7: 'blocks/dirt', 14: 'coal', 20: 'blocks/cobblestone'}.items()): por(r, k, *cel_(i), 44)
    for i, k in BARRA.items(): por(r, k, (114 + 14 + 28 * i) * 2, 198 * 2, 40)
    g, s = pos['crafting_grid_2x2'], pos['output_grid']
    if rec: por(r, 'tora', (g[0] + 14) * 2, (g[1] + 14) * 2, 44); por(r, 'blocks/planks_oak', (s[0] + 14) * 2, (s[1] + 14) * 2, 48)
    q = np.array(r.convert('RGBA')); v = np.abs(q[..., :3].astype(int) - (96, 120, 92)).sum(2) < 6; q[v] = np.array(mundo(960, 432, escuro=105))[v]; o = celular(Image.fromarray(q))
    if rec: numero(o, 1, 850, 176, (776, 0)); numero(o, 2, 330, 270, (182, 0))
    else: numero(o, 1, 448, 214, (412, 0)); numero(o, 2, 136, 430, (262, 0))
    R[n] = o
if __name__ == '__main__':
    for n, i in R.items():
        i.convert('RGB').save(f'{SAIDA}/{n}.png'); print(n, i.size)
