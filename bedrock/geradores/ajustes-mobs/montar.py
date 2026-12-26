"""Ajustes dos mobs no Bedrock. uso: python3 montar.py <pacote> <bedrock-samples/resource_pack>
Roda por ultimo e uma vez so sobre cada pacote novo (depois do vibrant).

1. Tira do modelo as pecas que a GM deixou vazias de proposito (narizes, ubere, cristas...).
   No Java o vazio some; no Bedrock pode aparecer preto. Sem a peca, nao ha o que pintar.
2. Bau do burro e da mula: no Bedrock o lado de fora e a face de tras, entao a caixa gira meia volta.
   A lhama nao tinha bau: usa o do burro (o segundo tambem girado).
3. Perna de tras do tatuzinho (faltava): a perna da frente dele.
4. Tartaruga: o molde do Bedrock fica 1 pixel a esquerda do molde do Java.
5. Golem de cobre: a versao lampada (proximas/1.21.9/alternativos), com antena, nos 4 estagios.
6. Shulker: a mesma abertura 2 pixels acima, com a base e o bicho subindo juntos.
   Este passo pode repetir: python3 montar.py <pacote> <resource_pack> shulker
   Para voltar ao antigo: apagar models/entity/shulker.geo.json (as texturas so ganharam desenho em area livre)
   ou usar as de alternativos/bedrock/.
"""
import json, os, sys
import numpy as np
from PIL import Image

P, R = sys.argv[1], sys.argv[2]
M = 'models/entity/'
REPO = os.path.abspath(os.path.dirname(__file__) + '/../../..')

# arquivo: {geometria: {osso: [tamanhos das pecas que saem]}}
NARIZ = {'nose': [(2, 4, 2)]}
UBERE = {'body': [(4, 6, 1)]}
TIRAR = {
    'iron_golem': {'geometry.irongolem': {'head': [(2, 4, 2)]}},
    'slime': {'geometry.slime': {'mouth': [(1, 1, 1)]}},
    'slime_armor': {'geometry.slime.armor': {'mouth': [(1, 1, 1)]}},
    'cow.v2': {'geometry.cow.v2': UBERE},
    'cow.warm': {'geometry.cow.warm': UBERE},
    'cow.cold': {'geometry.cow.cold': UBERE},
    'mooshroom.v2': {'geometry.mooshroom.v2': UBERE},
    'chicken': {'geometry.chicken.v1.12': {'comb': [(2, 2, 2)]}},
    'chicken.cold': {'geometry.chicken.cold': {'comb': [(2, 2, 2)]}},
    'ravager': {'geometry.ravager': {'head': [(4, 8, 4)]}},
    'sniffer': {'geometry.sniffer': {'right_mid_leg': [(7, 10, 8)], 'left_mid_leg': [(7, 10, 8)]}},
    'evoker': {'geometry.evoker.v1.8': NARIZ},
    'vindicator': {'geometry.vindicator.v1.8': NARIZ},
    'pillager': {'geometry.pillager': NARIZ},
    'witch': {'geometry.villager.witch.v1.8': {'nose': [(1, 1, 1)]}},
    'villager_v2': {'geometry.villager_v2': NARIZ},
    'zombie_villager_v2': {'geometry.zombie.villager_v2': {'head': [(2, 4, 2)]}},
}


def modelos():
    os.makedirs(f'{P}/{M}', exist_ok=True)
    for arq, geos in TIRAR.items():
        d = json.load(open(f'{R}/{M}{arq}.geo.json', encoding='utf-8-sig'))
        lista = d.get('minecraft:geometry')
        for nome, ossos in geos.items():
            if lista is not None:
                g = next(x for x in lista if x['description']['identifier'] == nome)
            else:
                g = next(v for k, v in d.items() if k.split(':')[0] == nome)
            for osso, tams in ossos.items():
                b = next(x for x in g['bones'] if x['name'] == osso)
                antes = b['cubes']
                b['cubes'] = [c for c in antes if tuple(c['size']) not in tams]
                assert len(antes) - len(b['cubes']) == len(tams), (arq, osso)
                if not b['cubes']:
                    del b['cubes']
        json.dump(d, open(f'{P}/{M}{arq}.geo.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)


def abrir(n):
    return np.array(Image.open(f'{P}/textures/entity/{n}').convert('RGBA'))


def salvar(a, n):
    c = f'{P}/textures/entity/{n}'
    Image.fromarray(a).save(c)
    if n.endswith('.tga'):  # sem o rodape do Pillow, igual aos outros do pacote
        b = open(c, 'rb').read()[:18 + a.size]
        open(c, 'wb').write(b)


def caixa(a, u, v, x, y, z):
    """Copia da caixa x,y,z desenhada em (u, v) e a mascara do que e dela."""
    m = np.zeros((z + y, 2 * (x + z)), bool)
    m[:z, z:z + 2 * x] = True
    m[z:] = True
    return a[v:v + z + y, u:u + 2 * (x + z)].copy(), m


def colar(a, peca, u, v):
    p, m = peca
    a[v:v + p.shape[0], u:u + p.shape[1]][m] = p[m]


def meia_volta(a, u, v, x, y, z):
    """Gira a caixa meia volta em pe: frente e costas trocam, os lados tambem."""
    a, o = a.copy(), a
    t = v + z
    a[t:t + y, u:u + z] = o[t:t + y, u + z + x:u + 2 * z + x]
    a[t:t + y, u + z + x:u + 2 * z + x] = o[t:t + y, u:u + z]
    a[t:t + y, u + z:u + z + x] = o[t:t + y, u + 2 * z + x:u + 2 * (z + x)]
    a[t:t + y, u + 2 * z + x:u + 2 * (z + x)] = o[t:t + y, u + z:u + z + x]
    for c in (u + z, u + z + x):
        a[v:t, c:c + x] = o[v:t, c:c + x][::-1, ::-1]
    return a


def texturas():
    for fim in ('.png', '_mers.tga'):
        bau = caixa(abrir('horse2/donkey' + fim), 26, 21, 8, 8, 3)
        for c in ('donkey', 'mule'):
            salvar(meia_volta(abrir(f'horse2/{c}{fim}'), 26, 21, 8, 8, 3), f'horse2/{c}{fim}')
        for c in ('llama', 'llama_creamy', 'llama_white', 'llama_brown', 'llama_gray'):
            n = f'llama/{c}{fim}'
            if os.path.exists(f'{P}/textures/entity/{n}'):
                a = abrir(n)
                colar(a, bau, 45, 28)
                colar(a, bau, 45, 41)
                a = meia_volta(a, 45, 41, 8, 8, 3)
                salvar(a, n)
        n = 'armadillo/armadillo_baby' + fim
        a = abrir(n)
        colar(a, caixa(a, 24, 0, 2, 2, 2), 24, 4)
        salvar(a, n)
        n = 'sea_turtle' + fim
        if os.path.exists(f'{P}/textures/entity/{n}'):
            a = abrir(n)
            assert not a[:, 0, 3].any() or fim != '.png', 'tartaruga ja ajustada'
            salvar(np.roll(a, -1, 1), n)


def golem():
    """A lampada so existe no cobre novo; nos outros estagios o cobre segue a cor do golem oficial do estagio."""
    alt = REPO + '/proximas/1.21.9/alternativos/assets/minecraft/textures/entity/copper_golem/'
    ler = lambda n: np.array(Image.open(alt + n + '.png').convert('RGBA'))
    corpo, olhos = ler('copper_golem_lampada'), ler('copper_golem_eyes_lampada')
    G = 'copper_golem/copper_golem'
    cobre = lambda a: (a[..., 3] > 0) & (a[..., 0].astype(int) - a[..., 2] > 30)
    aceso = (corpo[..., 3] > 0) & (corpo[..., 2] > 170)
    c0 = abrir(G + '.png')
    onde = cobre(c0)
    base = c0[onde][:, :3].astype(int)
    for est in ('', '_exposed', '_weathered', '_oxidized'):
        cor, mat = abrir(G + est + '.png'), abrir(G + est + '_mers.tga')
        novo = corpo.copy()
        if est:
            for y, x in zip(*np.where(cobre(corpo))):
                d = np.abs(base - corpo[y, x, :3].astype(int)).sum(1)
                novo[y, x, :3] = np.median(cor[onde][d <= d.min() + 6][:, :3], 0).astype(int)
        # material de cada pixel = o da cor mais proxima no golem do mesmo estagio
        cheio = cor[..., 3] > 0
        cs, ms = cor[cheio][:, :3].astype(int), mat[cheio]
        m = mat.copy()
        m[novo[..., 3] == 0] = mat[~cheio][0]
        for y, x in zip(*np.where(novo[..., 3] > 0)):
            m[y, x] = ms[np.abs(cs - novo[y, x, :3].astype(int)).sum(1).argmin()]
        m[aceso] = LUZ
        O = 'copper_golem/copper_golem_eyes' + est
        mo = abrir(O + '_mers.tga')
        mo[:] = mo[abrir(O + '.png')[..., 3] == 0][0]
        mo[olhos[..., 3] > 0] = LUZ
        salvar(novo, G + est + '.png')
        salvar(m, G + est + '_mers.tga')
        salvar(olhos, O + '.png')
        salvar(mo, O + '_mers.tga')


LUZ = (0, 60, 60, 0)
SOBE = 2  # quantos pixels a abertura do shulker sobe
LIVRE = ((0, 0), (48, 0), (0, 28), (48, 28))  # cantos da folha que nem o bicho nem a caixa usam


def shulker():
    pasta = f'{P}/textures/entity/shulker/'
    for f in sorted(os.listdir(pasta)):
        n = f[:-4]
        if not f.endswith('.png') or n == 'spark':
            continue
        cor, mat = abrir(f'shulker/{n}.png'), abrir(f'shulker/{n}_mers.tga')
        tampa = cor[24:28, :, 3] > 0
        corte = 8 - tampa.sum(0) + SOBE  # altura da linha em cada coluna
        y = 11 - np.arange(8)[:, None]  # as 8 fileiras do meio: y 11 a 4
        for a in (cor, mat):
            vazio = a[63, 63].copy()
            meio = np.concatenate([a[20:24], np.where(tampa[..., None], a[24:28], a[44:48])])
            cima = np.where((y >= corte)[..., None], meio, vazio)[:8 - SOBE]
            baixo = np.where(((y < corte) & ~((y < 8) & (np.pad(cor[44:48, :, 3] > 0, ((4, 0), (0, 0))))))[..., None], meio, vazio)[4 - SOBE:]
            for i, (u, v) in enumerate(LIVRE):
                a[v:v + 8 - SOBE, u:u + 16] = cima[:, 16 * i:16 * i + 16]
                a[v + 8 - SOBE:v + 12, u:u + 16] = baixo[:, 16 * i:16 * i + 16]
        salvar(cor, f'shulker/{n}.png')
        salvar(mat, f'shulker/{n}_mers.tga')
    # ordem das faces na folha: leste, norte, oeste, sul
    faces = lambda dv, h: {k: {'uv': [u, v + dv], 'uv_size': [16, h]} for k, (u, v) in zip(('east', 'north', 'west', 'south'), LIVRE)}
    geo = {'format_version': '1.12.0', 'minecraft:geometry': [{
        'description': {'identifier': 'geometry.shulker.v1.8', 'texture_width': 64, 'texture_height': 64,
                        'visible_bounds_width': 3, 'visible_bounds_height': 3, 'visible_bounds_offset': [0, 0.5, 0]},
        'bones': [
            {'name': 'base', 'pivot': [0, 0, 0], 'cubes': [
                {'origin': [-8, 0, -8], 'size': [16, 8, 16], 'uv': [0, 28]},
                {'origin': [-8, 4, -8], 'size': [16, 4 + SOBE, 16], 'uv': faces(8 - SOBE, 4 + SOBE)}]},
            {'name': 'lid', 'parent': 'base', 'pivot': [0, 0, 0], 'cubes': [
                {'origin': [-8, 12, -8], 'size': [16, 4, 16], 'uv': [0, 0]},
                {'origin': [-8, 4 + SOBE, -8], 'size': [16, 8 - SOBE, 16], 'uv': faces(0, 8 - SOBE)}]},
            {'name': 'head', 'parent': 'base', 'pivot': [0, 12 + SOBE, 0], 'cubes': [
                {'origin': [-3, 6 + SOBE, -3], 'size': [6, 6, 6], 'uv': [0, 52]}]}]}]}
    json.dump(geo, open(f'{P}/{M}shulker.geo.json', 'w', encoding='utf-8'), indent=1)


if sys.argv[3:] == ['shulker']:
    shulker()
    sys.exit()
modelos()
texturas()
golem()
shulker()
print('ok', len(TIRAR), 'modelos')
