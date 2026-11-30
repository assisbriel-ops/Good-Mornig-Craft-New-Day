from kit import *
from PIL import Image
# rodada 17 (1x1, grade 15x15): carrot cake britanico (massa de mascavo, cream cheese, nozes, cenourinha de marzipa).
# Fontes: cream cheese = block/cake_top + cake_side; massa = item/cookie; cenoura e rama = item/carrot;
# nozes = item/cookie + item/cocoa_beans; prato = block/light_blue_wool; parede = block/oxidized_copper; mesa = block/oak_planks.
PAL = {
    'W': '#F1EEE7',
    'X': '#E8E2D7',
    'Y': '#DBD1BF',
    'Q': '#CCC1AC',
    'J': '#AB784B',
    'S': '#9D724B',
    'R': '#8A613C',
    'K': '#6F4D2E',
    'f': '#DA7F2C',
    'u': '#B78457',
    'v': '#806643',
    'm': '#55432B',
    'g': '#E18633',
    'h': '#CB7425',
    'i': '#B36722',
    'G': '#ADC13D',
    'F': '#91A32C',
    '1': '#78ABE9',
    '2': '#5C95DB',
    '3': '#4381CE',
    'T': '#77B99D',
    'U': '#6FB095',
    'V': '#5B9F83',
    'N': '#508C72',
    'y': '#715431',
    'z': '#5E482C',
    'x': '#7F6035',
}
FATIA = [
    "TTTTTTTTTTTTTTT",
    "TTTTTTTTTTTTTTT",
    "TTTTTTTTTTGTTTT",
    "UUUuvUihhgGFUUU",
    "UUUWWWWWWWWXUUU",
    "UUUXWWWWWWXYUUU",
    "UUUJSSfSSSSRUUU",
    "UUUSSSSSSfSRUUU",
    "UUUXWWWWWWXYUUU",
    "VVVJSfSSSSSRVVV",
    "VVVSSSSSfSSRVVV",
    "VVVRSSSSSSRKVVV",
    "V1111111111111V",
    "NN22222222222NN",
    "yyyyyyyyyyyyyyy"]
INTEIRO = [
    "TTTTTTTTTTTTTTT",
    "TTTTTTTTTTTTTTT",
    "TTTTTTTTTTTTTTT",
    "TTTTWuWWWuXXTTT",
    "TTWWWWWWGFXXXTT",
    "TuWWWWWhgXXXYuT",
    "TWWuWWWXXXuYYYT",
    "TJJSSfSSSSRRRKT",
    "TJSSSSSSfSRRKKT",
    "TXXXXXXXYYYYQQT",
    "VJSSSfSSSSRRRKV",
    "VVJSSSSSSRRRKVV",
    "V1111111122223V",
    "NN33333333333NN",
    "yyyyyyyyyyyyyyy"]
DE_CIMA = [
    "yyyyy22222yyyyy",
    "yyy221111122yyy",
    "yy221WWWWW122yy",
    "y221WWWuvXX322y",
    "z21WvWWWXXXX32z",
    "21WuWWWXXXGuX13",
    "21WWWWXhgGXvY33",
    "21WWWihggFXYY33",
    "21WvXXYYYYYYY33",
    "21WuXXXXXXYuY33",
    "z21XXXXXYYvY33z",
    "y223XXvuYYY333y",
    "yy223XYYYY333yy",
    "yyy221333333yyy",
    "yyyyy33333yyyyy"]

if __name__ == '__main__':
    for nome, mapa, fundo in [('1x1_carrot_cake_fatia', FATIA, 'TUVNy'), ('1x1_carrot_cake_inteiro', INTEIRO, 'TUVNy'),
                              ('1x1_carrot_cake_de_cima', DE_CIMA, 'yz')]:
        Image.fromarray(np.clip(np.rint(grade15(mapa, PAL, fundo)), 0, 255).astype(np.uint8), 'RGBA').save(nome + '.png')
