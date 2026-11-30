from kit import *
from PIL import Image
# rodada 19 (1x1, grade 15x15): jardim. Regador de cobre regando um broto; margarida vista de cima com abelha.
# Fontes: regador = block/copper_block; cerca viva = block/moss_block; gotas = agua GM; terra = block/dirt + block/rooted_dirt;
# broto e petalas = block/oxeye_daisy (+ block/calcite); miolo = block/sunflower_front; grama = block/short_grass; abelha = entity/bee/bee.
PAL = {
    'A': '#E3A494',
    'B': '#D68770',
    'C': '#D07257',
    'D': '#CA5E46',
    'E': '#B14D34',
    'h': '#95A23C',
    'i': '#8A9638',
    'j': '#7D8834',
    'w': '#8BC6E8',
    's': '#935D3B',
    't': '#875336',
    'u': '#79482D',
    'v': '#5F3D1B',
    'V': '#4D2D12',
    'G': '#A6BF44',
    'g': '#8AA034',
    'x': '#BCBA4F',
    'y': '#A1A034',
    'z': '#969527',
    'Z': '#7C7C29',
    'p': '#F0EDE7',
    'q': '#EAE7E1',
    'r': '#DADADA',
    'm': '#FED05E',
    'n': '#E1AD4C',
    'o': '#CCA03B',
    '1': '#E4B934',
    '2': '#D69A00',
    '3': '#383838',
    '4': '#ECF6F6',
    '5': '#C1CACA',
}
REGADOR = [
    "hhhhhhhhhhhhhhh",
    "hhhhhhhhhhhhhhh",
    "hhhBCChhhhhhhhh",
    "hhBhhhDhhhhBChh",
    "hABBBCDhhhCCDhh",
    "hBBCCDEhhChwhwh",
    "iBBCCDEiCiiiiii",
    "iBBCCDEDiiiiwii",
    "iBBCCDEiiiwiiii",
    "jCCDDEEjjjjjjwj",
    "jjjjjjjjjjGwGjj",
    "sssssssssssgsss",
    "ttttttttttvvvtt",
    "uuuuuuuuuvvVvvu",
    "uuuuuuuuuuuuuuu"]
MARGARIDA = [
    "zyyyyyyzyyyxyyz",
    "yyyzxyyyyyz54yy",
    "yyyyyyzyxyy1312",
    "yxzyyypyyzyy23y",
    "yypyypppyyqyzyy",
    "yzyppppppqyZyyy",
    "yyxppZpZqqZzyxy",
    "zyppZmmnyqryyyz",
    "yppppmnoqrrryyy",
    "yyppZnooZrrZZzx",
    "yyzpqyqZrrZZyyy",
    "xyyqqqrrrrZxzyy",
    "yzqyZrrrZZryyyy",
    "yyyZzyrZZyyZyyy",
    "zxyyyyyZyyyyxyz"]
if __name__ == '__main__':
    for nome, mapa, fundo in [('1x1_regador', REGADOR, 'hijlsu'), ('1x1_margarida_e_abelha', MARGARIDA, 'xyzZ')]:
        Image.fromarray(np.clip(np.rint(grade15(mapa, PAL, fundo)), 0, 255).astype(np.uint8), 'RGBA').save(nome + '.png')
