from gatos5 import *
from gatos5 import _w,_rosa,_olho,_f
azulado=np.vstack([px('wolf/wolf_striped',(.40,.86),(.004,.03),(-180,-60))]); prata=np.vstack([px('horse/horse_gray',(.45,.90),(0,.012)),px('wolf/wolf_ashen',(.60,.85),(0,.006))])
ambar=np.array([abrir(A+'red.png')[27,x,:3] for x in(1,2)]); ocre=abrir(A+'ocelot.png'); orelha=np.array([ocre[10,x,:3] for x in(3,9)])
azulolho=px('axolotl/axolotl_cyan',(.60,.75),(.05,.2),(-170,-80))[:2]      # azul do axolote ciano GM
nova('brit22',O=(azulado,.625),D=(azulado,.555)); nova('brit23',O=(prata,.76),D=(prata,.665)); FAM['brit23']['A']=ambar
nova('branco24'); nova('branco25')
for r in('branco24','branco25'): FAM[r].update(A=ambar,Z=azulolho,R=orelha); BT[r].update(O=.91,D=.86); FAM[r].update(O=_w,D=_w)
GRAO.update(brit22=.75,brit23=.75,branco24=.8,branco25=.8)
def britanico(claro):
    def m(k,p,f,i,j,y,x):
        if claro and k=='cabeca' and f==0 and j==1 and i in(0,4): return 'A'
        a=rosto(k,f,i,j)
        if a: return a
        t=np.sin(p[2]*1.7+(1 if p[0]>0 else 0))
        if k=='corpo': return ('D' if p[1]>8.6+.5*t else 'O' if p[1]>5+.4*t else 'W') if claro else 'D' if p[1]<5.2+.5*t else 'O'
        if k=='cabeca':
            if claro: return 'W' if f==5 or f==0 and j>1 or f in(1,2) and p[1]<8.6 and p[2]<-9 else 'D' if f==4 or f==0 and j==0 and i in(1,2,3) else 'O'
            return 'D' if f==4 and j<2 or f==0 and j==0 and i in(1,3) or f==5 else 'O'
        if k=='focinho': return 'W' if claro else 'O'
        if k=='orelha': return 'W' if claro and f==0 else 'O' if f==0 else 'D'
        if k=='rabo': return 'O'
        if k=='rabo2': return 'D' if f==5 or f<4 and j>4 else 'O'
        h=9 if k=='frente' else 5
        return ('W' if claro else 'D') if f==5 or f<4 and j>=h else 'O'
    return m
def branco(cores):
    def m(k,p,f,i,j,y,x):
        if cores and k=='cabeca' and f==0 and j==1 and i in(0,4): return 'A' if i==0 else 'Z'
        a=rosto(k,f,i,j)
        if a: return a
        return 'R' if k=='orelha' and f==0 else 'W'
    return m
CHg=dict(queixo=['DDDDD']*4,nuca=['OOOOO']*4); liso=lambda n,h,c='O':[c*n]*h
b22=gato(['DODOD','OOOOO','OOOOO','OOOOO'],(liso(4,4),liso(4,4)),['ODODO','OEOEO','OOOOO','OOOOO'],CHg,liso(4,7),(['OOOOOOO','OOOOOOO','DODDODO'],['OOOOOOO','OOOOOOO','ODDODDO']),
 ['OOOO','OOOO','DDDD'],['OOOO','OOOO','DDOD'],liso(4,7,'D'),'DDOOO',[['OOOOOO','DDDDDD']]*4,['OOO','OPO','OOO','DDD'],'DO')
b23=gato(['DDDDD','DDDDD','ODDDO','ODDDO'],(['OOOO','OOOO','OOOW','OWWW'],)*2,['ODDDO','AEOEA','WWWWW','WWWWW'],CHw,['ODDO','DDDD','DDDD','DDDD','DDDD','ODDO','OOOO'],(['OOOOOOO','OOOOOOO','OWWWWWW'],['OOOOOOO','OOOOOOO','OOWWWWW']),
 ['OWWO','WWWW','WWWW'],['ODDO','OOOO','WOOW'],liso(4,7,'W'),'DDOOO',[['OOOOOO','WWWWWW']]*4,['OWO','WPW','WWW','WWW'],'DW')
def b_branco(c): return [(x,y,[s.replace('O','W') for s in g],z) for x,y,g,z in gato(liso(5,4),(liso(4,4),liso(4,4)),['WWWWW','AEWEZ' if c else 'WEWEW','WWWWW','WWWWW'],CHw,liso(4,7),(liso(7,3),liso(7,3)),liso(4,3),liso(4,3),liso(4,7),'WWWWW',[['WWWWWW']*2]*4,['WWW','WPW','WWW','WWW'],'WR')]
ops6={22:('brit22',britanico(False),b22,'britânico cinza azulado'),23:('brit23',britanico(True),b23,'britânico prateado, olho âmbar'),
      24:('branco24',branco(False),b_branco(0),'branco, orelhinha rosa'),25:('branco25',branco(True),b_branco(1),'branco, um olho de cada cor')}
if __name__=='__main__': casal(ops6,((22,23),(24,25)),'gatos-rodada6.png')
