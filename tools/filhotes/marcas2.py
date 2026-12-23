"""Marcas grandes e pintas claras dos potros: manchas redondas em 3D, continuas entre as faces, de borda macia."""
from marcas1 import *
def livre(k,p,F,i,j):                                   # nunca por cima de crina, topete, olho, narina, casco, rabo
    X,Y,Z=p
    if k in('rabo','orelha') or k=='perna' and (Y<2 or F==5): return False
    a=base()(k,p,F,i,j)[0]; return a not in 'MEnH'
def bolhas(L,borda=.35):
    """L: (nome da parte, centro, raio xyz, forca)"""
    def m(k,p,F,i,j):
        if not livre(k,p,F,i,j): return 0
        s=0
        for n,c,r,f in L:
            if n!=k: continue
            q=(np.array(p)-c)/r; d=np.sqrt((q**2).sum())+.07*np.sin(p[0]*1.3+p[2]*1.9)*np.cos(p[1]*1.7); s=max(s,f*float(np.interp(d,(1-borda,1+borda*.6),(1,0))))
        return s if s>.12 else 0
    return m
CARA=[('cabeca',(0,24,-9.5),(1.9,2.6,5.5),.95)]
f22=bolhas([('corpo',(0,15.6,.5),(6,5.2,4.6),.95),('corpo',(0,9.5,-7.5),(3.4,3,2.2),.9),('pescoco',(0,12.5,-8),(2.6,3,2),.9)]+CARA)
f23=bolhas([('corpo',(3.6,13,4.8),(4.6,4.6,4.2),.95),('corpo',(-4,11.5,-3),(3.4,3.6,3.6),.95),('corpo',(-3,15,6.5),(2.6,2.4,2.6),.9),('corpo',(4,9.5,-5.5),(2.2,3,2.6),.9),('pescoco',(-2,15,-6),(2,2.6,2.4),.9)]+[('cabeca',(1.2,23.5,-10.5),(2.6,3,4.2),.95)])
P24=[('corpo',c,(r,r,r),.8) for c,r in(((-4,13,4.5),1.7),((-4,10.8,.2),1.3),((-4,13.2,-3.8),1.6),((4,12.4,2.6),1.7),((4,10.4,-2.4),1.4),((4,13.6,-5),1.2),((1.4,15,3.6),1.6),((-1.6,15,-.4),1.4),((1.8,15,-3.2),1.2),((-1,12,7),1.6))]
f24=bolhas(P24+[('pescoco',(-2,14.5,-6.5),(1.2,1.2,1.2),.7),('pescoco',(2,16.5,-6.6),(1.2,1.2,1.2),.7),('cabeca',(.2,24,-9.5),(1.2,1.4,1.5),.8)],.45)
def f25(k,p,F,i,j):                                     # manta de neve: garupa clara que se desfaz em flocos
    if not livre(k,p,F,i,j): return 0
    X,Y,Z=p; s=bolhas([('corpo',(-4,12.6,-1),(1.3,)*3,.75),('corpo',(-4,10.4,-3.6),(1.1,)*3,.65),('corpo',(4,12.2,-2),(1.3,)*3,.75),('corpo',(1.5,15,-2.2),(1.3,)*3,.75),('cabeca',(.2,24,-9.5),(1.2,1.4,1.5),.8)],.45)(k,p,F,i,j)
    if k=='corpo' and F!=5: s=max(s,.95*float(np.interp(Z+.32*(Y-12)+.5*np.sin(Y*1.4+X),(1.2,4.4),(0,1)))*float(np.interp(Y,(7.4,9.6),(.15,1))))
    return s if s>.1 else 0
if __name__=='__main__':
    ops={22:('whitefield',f22),23:('whitefield',f23),24:('whitedots',f24),25:('whitedots',f25)}
    for n,(k,m) in ops.items(): salvar(marca(m),f'{OUT}marca-{k}-{n}.png')
    b=OUT+'potro-chestnut-6.png'; g=lambda n:junta(b,f'{OUT}marca-{ops[n][0]}-{n}.png'); a=lambda k:junta(H+'horse_chestnut.png',H+f'horse_markings_{k}.png')
    prancham([(a('whitefield'),CAVALO,POTRO,12,'manchas grandes, adulto atual',[(22,g(22),'igual ao adulto'),(23,g(23),'manchas espalhadas')]),
              (a('whitedots'),CAVALO,POTRO,12,'pintas claras, adulto atual',[(24,g(24),'igual ao adulto'),(25,g(25),'garupa nevada')])],'marcas-rodada7.png')
