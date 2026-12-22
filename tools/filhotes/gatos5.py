from gatos4 import *
from gatos4 import _w,_rosa,_olho,_f
BT['jellie17']=gatos1.BASE['jellie17']=BT['jellie16']; FAM['jellie17']=FAM['jellie16']
def jellie17():                                         # a 16 com o manto 1 pixel mais perto do pescoco
    v=jellie(True)
    def m(k,p,f,i,j,y,x):
        if k=='corpo' and p[2]<4: return v(k,p+np.array([0,0,1.]) if p[2]<-4 else p,f,i,j,y,x)
        return v(k,p,f,i,j,y,x)
    return m
b17=gato(['OOOOO','ODODO','OOWOO','OOWOO'],(['OOOO','OOOO','WWWW','WWWW'],)*2,['OOWOO','OEWEO','WWWWW','WWWWW'],CHj,
 ['OOOO','DDOO','OOOO','OODD','OOOO','WOOO','WWOW'],(['OOOOOWW','OOOWWWW','WWWWWWW'],['OOOOOOW','OOWWOWW','WWWWWWW']),['WWWW']*3,['OOOO','WOOW','WWWW'],['WWWW']*7,'WWODO',
 [['WWWWWW']*2]*4,['WWW','WPW','WWW','WWW'],'OW')
creme=np.vstack([px('llama/creamy',(.60,.97),(.03,.08),(66,84)),px('horse/horse_creamy',(.60,.97),(.03,.08),(66,84)),_f('red')['C'],px('cat/ocelot',(.70,.92),(.02,.075),(66,90))]); pess=np.vstack([px('wolf/wolf',(.60,.93),(.05,.10),(54,68)),px('rabbit/gold',(.60,.93),(.05,.10),(54,68))])
sia=px('cat/siamese',(.74,.97),(0,.05)); choco=px('rabbit/brown',(.40,.72),(.012,.04)); azul=px('wolf/wolf_striped',(.40,.80),(.004,.03),(-180,-60))
nova('persa18',O=(creme,.835),D=(creme,.70)); nova('persa19',O=(pess,.77),D=(pess,.69))
nova('rag20',O=(sia,.89),M=(sia,.80),D=(choco,.555)); nova('rag21',O=(sia,.89),M=(sia,.80),D=(azul,.56))
GRAO.update(persa18=.7,persa19=.8,rag20=.6,rag21=.6)
def persa(juba):
    def m(k,p,f,i,j,y,x):
        a=rosto(k,f,i,j)
        if a: return a
        t=np.sin(p[2]*2.1+(.8 if p[0]>0 else 0))        # mechas do pelo comprido
        if k=='corpo':
            if juba: return 'W' if p[2]<-3.6+.9*np.sin(p[1]*1.9+p[0]) or p[1]<5 else 'D' if p[1]<6.2+.8*t else 'O'
            return 'D' if p[1]<5.7+.9*t else 'O'
        if k=='cabeca':
            if juba:
                if f==0: return 'W' if j>1 else 'O'
                return 'W' if f==5 or f in(1,2) and p[1]<9+(p[2]>-9) else 'D' if f==4 and j==0 and i in(1,3) else 'O'
            if f==0: return 'D' if j>1 and i in(0,4) or j==0 and i==2 else 'O'
            return 'D' if f==5 or f in(1,2) and p[1]<8+.8*np.sin(p[2]*2.4) or f==3 and j>1 else 'O'
        if k=='focinho': return 'W' if juba else 'O' if j==0 or f==4 else 'D' if i!=1 or f else 'O'
        if k=='orelha': return ('W' if f==0 else 'O') if juba else ('O' if f==0 else 'D')
        if k=='rabo': return 'O' if (i+j)%4 or f>3 else 'D'
        if k=='rabo2': return ('W' if juba else 'D') if f==5 or f<4 and j>4+(f%2) else 'O'
        h=9 if k=='frente' else 5
        return ('W' if juba else 'D') if f==5 or f<4 and j>=h-(i+f)%2*(1 if not juba else 2) else 'O'
    return m
def ragdoll(luva):
    def m(k,p,f,i,j,y,x):
        a=rosto(k,f,i,j)
        if a: return a
        if k=='corpo':
            if p[2]<-4+.8*np.sin(p[1]*1.8): return 'W'
            return 'M' if p[1]>7.7+.7*np.sin(p[2]*1.2+(1 if p[0]>0 else 0)) else 'O' if p[1]>4.8 else 'W'
        if k=='cabeca':
            if f==5 or f==3 and j>2: return 'W'
            if luva:
                if f==0: return 'D' if j<3 else 'W'
                if f==4: return 'D' if j>1 or i in(1,2,3) and j>0 else 'O'
            else:
                if f==0: return 'W' if i==2 or j>1 and i in(1,3) or j==3 else 'D'
                if f==4: return 'W' if i==2 and j>2 else 'D' if j>0 else 'O'
            return 'D' if f in(1,2) and p[2]<-9.2+.9*(p[1]>9) and p[1]>7.9 else 'O'
        if k=='focinho': return ('D' if j==0 and i!=1 or f==4 else 'W') if luva else 'W'
        if k=='orelha': return 'O' if f==0 and not luva else 'D'
        if k in('rabo','rabo2'): return 'D'
        if luva: h=10 if k=='frente' else 6; return 'W' if f==5 or f<4 and j>=h-2 else 'D' if f<4 and j>=h-4-(i+f)%2 else 'O'
        return 'W'
    return m
CHd=dict(queixo=['DDDDD']*2+['ODDDO']*2,nuca=['OOOOO','OOOOO','DOODO','DDDDD']); CHw=dict(queixo=['WWWWW']*4,nuca=['OOOOO','OOOOO','WOOWO','WWWWW'])
b18=gato(['OOOOO']*4,(['OOOO','OOOO','DOOO','DDOD'],['OOOO','OOOO','DOOO','DODD']),['OODOO','OEOEO','DOOOD','DOOOD'],CHd,['OOOO']*7,(['OOOOOOO','OOOOOOO','DODDODO'],['OOOOOOO','OOOOOOO','ODDODDO']),
 ['OOOO','OOOO','DOOD'],['OOOO','OOOO','DDOD'],['DDDD','ODDO','DDDD','ODDO','ODDD','DDDO','ODDO'],'DDOOO',[['OOOOOO','DDDDDD']]*4,['OOO','OPO','DOD','DDD'],'DO')
b19=gato(['ODODO','OOOOO','OOOOO','OOOOO'],(['OOOO','OOOO','WWOO','WWWW'],)*2,['OOOOO','OEOEO','WWWWW','WWWWW'],CHw,['OOOO']*5+['OWOO','WWWW'],(['OOOOOOW','OOOOOWW','DODDWWW'],['OOOOOOW','OOOOOWW','ODDOOWW']),
 ['WWWW']*3,['OOOO','OOOO','DODD'],['WWWW']*7,'WWOOO',[['WWWWWW']*2]*2+[['OOOOOO','WWWWWW']]*2,['OWO','WPW','WWW','WWW'],'OW')
b20=gato(['OOOOO','DDDDD','DDDDD','DDWDD'],(['OODD','OODD','OOOD','OOOW'],)*2,['DDWDD','DEWED','DWWWD','WWWWW'],CHw,['MMMM','MMMM','OMMM','MMMO','OMMO','OOOO','WWWW'],(['MMOMOOW','OOOOOWW','OOOOWWW'],['MMMOOOW','OOOOOOW','OOOOWWW']),
 ['WWWW']*3,['MMMM','OMMO','OOOO'],['WWWW']*7,'DDDDD',[['WWWWWW']*2]*4,['WWW','WPW','WWW','WWW'],'DO')
b21=gato(['OOOOO','ODDDO','DDDDD','DDDDD'],(['OODD','OODD','OOOD','OOOO'],)*2,['DDDDD','DEDED','DDDDD','WWWWW'],CHw,['MMMM','MMMM','OMMM','MMMO','OMMO','OOOO','OWWO'],(['MMOMOOO','OOOOOOW','OOOOOWW'],['MMMOOOO','OOOOOOO','OOOOOWW']),
 ['OWWO','WWWW','WWWW'],['MMMM','OMMO','OOOO'],['WWWW']*7,'DDDDD',[['DDDDDD','WWWWWW']]*4,['DDD','DPD','WWW','WWW'],'DD')
ops5={17:('jellie17',jellie17(),b17,'Jellie 16 com o manto 1 pixel à frente'),18:('persa18',persa(False),b18,'persa creme'),19:('persa19',persa(True),b19,'persa pêssego, juba clara'),
      20:('rag20',ragdoll(False),b20,'ragdoll marrom, risca branca'),21:('rag21',ragdoll(True),b21,'ragdoll cinza azulado, de luvinhas')}
if __name__=='__main__': casal(ops5,((17,),(18,19),(20,21)),'gatos-rodada5.png')
