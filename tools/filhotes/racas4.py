from racas3 import *
import racas3
def fam4(raca):
    v=abrir(P+f'wolf_{raca}.png'); m=opaco(v).copy(); m[14:17,:15]=0; m[6,4:10]=0
    px=v[m][:,:3]; L=oklab(px)[:,0]; print(raca,np.quantile(L,[0,.1,.5,.9,1]).round(2))
    if raca=='ashen': return dict(claro=px[L>.68],cinza=px[L<.67])
    return dict(claro=px[L>.66],cinza=px[L<.76])
def cinzento(husky):
    G_=('cinza',.60 if not husky else .555,1.); C_=('claro',.79,1.)
    def f_(k,p,n,f,i,j):
        s=np.sin(p[2]*1.45+(.9 if p[0]>0 else 0))
        if k=='corpo':
            if f==5: return C_
            if f==0: return G_ if p[1]>6 and abs(p[0])>1 else C_
            if f==3: return G_ if p[1]>5 or p[1]>4 and abs(p[0])>2 else C_
            if husky: return G_ if f==4 or p[1]>4.35+.75*s else C_
            return G_ if f==4 or p[1]>4.9+.35*s else C_
        if k=='cabeca':
            if f==0:
                if husky: return G_ if j==0 or j==1 and i in(0,2,3,5) or j==2 and i in(0,5) or j==3 and i in(2,3) else C_   # oculos de husky
                return G_ if j==0 and i in(1,2,3,4) or j==1 and i in(2,3) else C_
            if f in(1,2): return C_ if p[1]<(5 if husky else 6) and p[2]<-4 or p[2]<-6 and p[1]<(6 if husky else 8) else G_
            return G_ if f!=5 else C_
        if k=='orelha': return C_ if f==0 else G_
        if k=='rabo': return C_ if f==4 or f<4 and j<2 else G_
        return C_
    return f_
def neve(cinza):
    B=('claro',.865,1.); g=('cinza',.70,.8)
    def f_(k,p,n,f,i,j):
        if k=='perna': return ('claro',(.82,.79,.75)[j] if not cinza else (.80,.72,.68)[j],.4) if f<4 else ('claro',.74,0)
        if k=='orelha': return (g if f!=0 else B) if cinza else (B if f!=0 else ('claro',.82,.5))
        if cinza:
            if k=='rabo' and (f==4 or f<4 and j<2): return g
            if k=='cabeca' and f==4 and p[2]>-6+.7*np.sin(p[0]*2.2): return 'cinza',.745,.8
            if k=='corpo' and f==4 and abs(p[0]+.4*np.sin(p[2]*1.3))<1.5: return 'cinza',.745,.8
        return B
    return f_
racas3.fam3=fam4
ops4={58:('ashen',cinzento(False),'cinzento, igual ao adulto'),59:('ashen',cinzento(True),'cinzento, carinha de husky'),
      60:('snowy',neve(False),'neve, igual ao adulto'),61:('snowy',neve(True),'neve, orelhas e lombo cinza')}
if __name__=='__main__': prancha(ops4,(('ashen',58,59),('snowy',60,61)),pinta3,'racas-rodada4.png')
