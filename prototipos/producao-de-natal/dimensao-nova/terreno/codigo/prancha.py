"""Prancha numerada com cenario. python3 prancha.py <pasta das texturas> <saida.png> (na raiz do repo)"""
import sys, os
sys.path.insert(0, 'tools')
from gm_tools import *
import gm_tools as g
T, SAI = sys.argv[1:3]
t = {f[:-4]: abrir(f'{T}/{f}') for f in os.listdir(T) if f.endswith('.png')}
t['caule'] = abrir(caminho('block/mushroom_stem'))
# ---------- cenario: 24 x 13 blocos ----------
W, H = 24, 13
CEU = np.zeros((H * 16, W * 16, 4)); a, b = de_hex(['#7FC3C7'])[0], de_hex(['#D8EAEB'])[0]
k = np.linspace(0, 1, H * 16)[:, None, None]; k = np.clip(k * 1.7, 0, 1); CEU[..., :3] = a * (1 - k) + b * k; CEU[..., 3] = 255
im = g._img(CEU)
def poe(n, x, y, dL=0):
    q = ajustar(t[n], dL=dL) if dL else t[n]; q = g._img(q); im.paste(q, (x * 16, y * 16), q)
alt = [6, 6, 6, 5, 5, 5, 5, 6, 6, 6, 7, 7, 7, 7, 6, 6, 5, 5, 5, 4, 4, 4, 4, 5]        # linha do chao
cor_ = ['rosa'] * 7 + ['rosa_escura'] * 3 + ['rosa'] * 4 + ['rosa_escura'] * 2 + ['rosa'] * 3 + ['verde'] * 5
min_ = {(2, 9): 'ambar', (5, 11): 'ouro', (8, 12): 'alma', (17, 8): 'perola', (20, 8): 'diamante', (22, 10): 'alma', (18, 12): 'carvao', (1, 12): 'diamante', (21, 12): 'ambar', (3, 11): 'carvao', (23, 7): 'ouro'}
lago = {(11, 7), (12, 7)}
cav = {(x, y) for x in range(9, 16) for y in (10, 11)} | {(x, 9) for x in range(10, 15)}
for x in range(W):
    for y in range(alt[x], H):
        if (x, y) in lago: poe('icor', x, y); continue
        if (x, y) in cav: poe('folhelho', x, y, -.15); continue
        n = f'grama_{cor_[x]}_lado' if y == alt[x] else 'terra' if y <= alt[x] + 1 + (x % 3 == 0) else 'folhelho'
        if n == 'folhelho' and (x, y) in min_: n = 'minerio_' + min_[(x, y)]
        poe(n, x, y)
for x in range(9, 16): poe('folhelho_pedregulho' if x in (9, 15) else 'sculk_vivo' if x in (12, 13) else 'folhelho_polido', x, 12)
for x in (10, 13): poe('cipo_de_perolas', x, 9); poe('cipo_de_perolas_ponta', x, 10)
poe('cipo_de_perolas_ponta', 14, 9); poe('cogumelo_rosa', 11, 11); poe('flor_fantasminha', 14, 11)
# ruininha e cogumelo gigante
for x, y, n in ((16, 4, 'tijolos_floridos'), (16, 3, 'tijolos'), (16, 2, 'tijolos_rachados'), (18, 4, 'tijolos'), (18, 3, 'tijolos_floridos'), (17, 1, 'polido'), (16, 1, 'tijolos'), (18, 1, 'tijolos'), (18, 2, 'tijolos')): poe('folhelho_' + n, x, y)
for y in (2, 3, 4): poe('caule', 4, y)
for x, y in ((3, 0), (4, 0), (5, 0), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1)): poe('chapeu_de_cogumelo', x, y)
def alto(c, x): poe(f'capim_alto_{c}_baixo', x, alt[x] - 1); poe(f'capim_alto_{c}_cima', x, alt[x] - 2)
alto('rosa', 1); alto('azul', 14); alto('verde', 21)
for n, x in (('capim_rosa', 0), ('flor_fantasminha', 2), ('capim_rosa', 5), ('cogumelo_rosa', 6), ('moita_coral', 7), ('estrelinhas', 8), ('capim_rosa', 9), ('capim_rosa', 10), ('estrelinhas', 13), ('capim_azul', 15), ('flor_fantasminha', 17), ('capim_verde', 19), ('moita_coral', 20), ('flor_fantasminha', 22), ('capim_azul', 23)): poe(n, x, alt[x] - 1)
E_ = 5; cen = im.resize((im.width * E_, im.height * E_), Image.NEAREST)
# ---------- pecas numeradas ----------
visto = [('Grama rosa', 'grama_rosa'), ('Grama rosa escura', 'grama_rosa_escura'), ('Grama verde', 'grama_verde'), ('Terra rosada', 'terra'), ('Pedra folhelho', 'folhelho'), ('Capim rosa', 'capim_rosa'), ('Capim verde', 'capim_verde')]
palp = [('Pedregulho', 'folhelho_pedregulho'), ('Polido', 'folhelho_polido'), ('Tijolos', 'folhelho_tijolos'), ('Rachados', 'folhelho_tijolos_rachados'), ('Floridos', 'folhelho_tijolos_floridos'), ('Sculk vivo', 'sculk_vivo'), ('Icor (mel)', 'icor'),
        ('Minério de alma', 'minerio_alma'), ('De âmbar', 'minerio_ambar'), ('De pérola', 'minerio_perola'), ('De ouro', 'minerio_ouro'), ('De diamante', 'minerio_diamante'), ('De carvão', 'minerio_carvao'), ('Chapéu gigante', 'chapeu_de_cogumelo'),
        ('Flor fantasminha', 'flor_fantasminha'), ('Estrelinhas', 'estrelinhas'), ('Cogumelo rosa', 'cogumelo_rosa'), ('Moita coral', 'moita_coral'), ('Cipó de pérolas', 'cipo_de_perolas'), ('Capim azul', 'capim_azul')]
LAD = im.width * E_; cw = LAD // 7; s = 7; alto_c = 16 * s * 2 + 44
def quadro(n):
    c = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    def p(k, x, y): q = g._img(t[k]); c.paste(q, (x, y), q)
    if n.startswith('grama'): [p(n + '_topo', x, 0) for x in (0, 16)]; [p(n + '_lado', x, 16) for x in (0, 16)]
    elif n.startswith('capim'): p(n, 0, 16); q = n.replace('capim', 'capim_alto'); p(q + '_baixo', 16, 16); p(q + '_cima', 16, 0)
    elif n == 'cipo_de_perolas': p(n, 8, 0); p(n + '_ponta', 8, 16)
    elif t[n][..., 3].min() > 0: [p(n, x, y) for x in (0, 16) for y in (0, 16)]
    else: return g._img(t[n]).resize((32 * s, 32 * s), Image.NEAREST)
    return c.resize((32 * s, 32 * s), Image.NEAREST)
M = 24; linhas = 1 + -(-len(palp) // 7)
P = Image.new('RGB', (LAD + 2 * M, 84 + cen.height + 2 * 70 + linhas * alto_c + 30), (74, 62, 68)); d = ImageDraw.Draw(P)
d.text((M, 18), 'The Sift: terreno e natureza', fill='white', font=g._f(44)); P.paste(cen, (M, 84)); y = 84 + cen.height + 20; i = 1
for tit, lista in (('Do que já se sabe da Sift, com arte nossa', visto), ('Palpites nossos (13, 14 e 27 vêm da Sift do Dungeons II)', palp)):
    d.text((M, y), tit, fill=(245, 214, 214), font=g._f(32)); y += 50
    for j, (rot, n) in enumerate(lista):
        x = M + j % 7 * cw + (cw - 32 * s) // 2; yy = y + j // 7 * alto_c; q = quadro(n); P.paste(q, (x, yy + 34), q)
        d.text((x, yy + 2), str(i), fill='white', font=g._f(26)); d.text((x + (22 if i < 10 else 38), yy + 7), rot, fill=(225, 235, 232), font=g._f(19)); i += 1
    y += -(-len(lista) // 7) * alto_c + 20
P.save(SAI)
