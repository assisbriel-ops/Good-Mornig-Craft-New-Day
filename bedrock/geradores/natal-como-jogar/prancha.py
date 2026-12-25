"""Prancha numerada. uso: python3 prancha.py PASTA_DAS_TELAS SAIDA.png"""
import sys
from PIL import Image, ImageDraw, ImageFont
N = dict(welcome='Boas-vindas', building_a_shelter='Construindo um abrigo', crafting_table='A bancada de trabalho', mining='Mineração', first_craft_desktop='Primeira criação, no computador', first_craft_mobile='Primeira criação, no celular',
         inventory_desktop='Inventário, no computador', inventory_mobile='Inventário, no celular', selecting_items_desktop='Barra rápida, no computador', selecting_items_mobile='Barra rápida, no celular')
F = lambda t: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', t); w = 768; g = 32; xs = (g, 2 * g + w); y = 104
S = Image.new('RGB', (2 * w + 3 * g, 104 + 2 * (456 + 72) + 3 * (408 + 72)), (62, 43, 32)); d = ImageDraw.Draw(S); d.text((g, 30), 'Como jogar, com a cara da GM', font=F(40), fill=(255, 240, 220))
for i, (n, t) in enumerate(N.items()):
    a = Image.open(f'{sys.argv[1]}/{n}.png'); a = a.resize((w, a.height * 3 // 4), 1); d.text((xs[i % 2], y), f'{i + 1}. {t}', font=F(26), fill=(255, 240, 220)); S.paste(a, (xs[i % 2], y + 40))
    if i % 2: y += a.height + 72
S.save(sys.argv[2])
