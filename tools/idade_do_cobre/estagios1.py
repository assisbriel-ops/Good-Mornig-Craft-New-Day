# Estagios da lanterna 1 com a corrente 5. Manchas do desgastado postas uma a uma (linha, coluna)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cl1 import *
VL=[(1,3),(1,4),(2,3),(2,4),(2,5),(3,5),(4,5),(2,0),(3,0), (6,0),(7,0),(7,1),(8,0),(8,1),(7,5),(8,5), (10,1),(10,2),(11,1),(9,4),(9,5),(10,5),(13,3),(13,4),(14,3), (3,11),(4,11),(4,12),(7,11),(7,12),(10,11),(11,11)]
VL=[(y+16*q,x) for q in range(8) for y,x in VL]
VC=[(4,0),(5,1),(4,2), (8,1),(9,0),(10,0), (4,4),(5,5),(6,5), (15,3),(0,3),(1,4)]
VI=[(1,9),(1,10),(2,10),(4,5),(4,6),(5,5),(5,6),(6,9),(6,10),(6,11),(7,11),(8,11),(11,4),(12,4),(12,5),(12,6),(13,4),(13,5),(14,5)]
VIC=[(1,9),(1,10),(2,9),(2,10),(5,5),(5,6),(6,6),(6,7),(9,6),(9,7),(10,5),(10,6),(13,9),(13,10),(14,9),(14,10),(15,9)]
def manchado(m,vs):   # luz em cima da mancha, sombra embaixo, como no bloco GM
    t=m[0].copy(); S=set(vs)
    for y,x in S: t[y,x]=np.clip(.62+.18*((y-1,x) not in S)-.14*((y+1,x) not in S)+.25*(t[y,x]-.6),0,1)
    return pinta((t,m[1],m[2]),'desgastado',vs)
def quatro(m,vs): return [pinta(m,'novo'),pinta(m,'exposto'),manchado(m,vs),pinta(m,'oxidado')]
if __name__=='__main__':
    op=[]
    for q,l,c,i,ic in zip(('novo','exposto','desgastado','oxidado'),quatro(L1,VL),quatro(C5,VC),quatro(I1,VI),quatro(IC5,VIC)):
        op.append([cena_l(l,c),i,'1 e 5',q,ic])
    monta([x[:4] for x in op],OUT+'/estagios.png')
    o=Image.open(OUT+'/estagios.png'); 
    for k,x in enumerate(op): o.paste((90,110,80),(20+k*405,724,20+k*405+390,850)); o.paste(slot(x[1]),(20+k*405+80,730)); o.paste(slot(x[4]),(20+k*405+200,730))
    o.save(OUT+'/estagios.png')
