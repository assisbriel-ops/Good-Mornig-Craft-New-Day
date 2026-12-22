from racas1_final import *                              # 50 e 53 aprovados
if __name__=='__main__':
    for r,n in(('chestnut',50),('striped',53)): grava(abrir(f'{OUT}{r}-{n}.png'),r)
