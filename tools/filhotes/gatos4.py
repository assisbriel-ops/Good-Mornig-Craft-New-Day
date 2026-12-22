from gatos3 import *
import gatos3
from gatos3 import _w,_rosa,_olho,_f
sv=np.vstack([px('llama/gray',(.36,.66),(0,.03)),px('wolf/wolf_black',(.34,.56),(0,.03))])
def nova(n,**b):                                        # familia de cores + claridades
    f=dict(W=_w,F=_w,C=_w,P=_rosa,E=_olho); f.update({k:v for k,(v,_) in b.items()}); FAM[n]=f
    BT[n]={**dict(W=.91,F=.86,C=.86),**{k:l for k,(_,l) in b.items()}}; gatos1.BASE[n]=BT[n]
O=FAM['cinza']['O']
nova('cinza13',O=(O,.60),D=(sv,.47)); nova('cinza14',O=(O,.60),D=(sv,.525))
cz=np.vstack([px('horse/horse_gray',(.28,.70),(0,.012)),px('rabbit/white_splotched',(.45,.75),(0,.012))])
nova('jellie15',O=(cz,.485),D=(cz,.41)); nova('jellie16',O=(cz,.60),D=(cz,.545))
def jellie(alto):
    def m(k,p,f,i,j,y,x):
        a=rosto(k,f,i,j)
        if a: return a
        c='D' if LISTRA[y,x] else 'O'; s=np.sin(p[2]*1.25+(1.4 if p[0]>0 else 0))+.5*np.sin(p[2]*2.6)
        if k=='corpo':
            if p[2]<-5+.5*np.sin(p[1]*2) : return 'W'
            return c if p[1]>(7.4+.75*s if alto else 5.6+.65*s) else 'W'
        if k=='cabeca':
            if f==5: return 'W'
            if f==0: return 'W' if i==2 or j>1 else 'O'
            if f==4: return 'W' if i==2 and j>2 else 'D' if i in(1,3) and j in(1,2) else 'O'
            return c if p[1]>(9 if alto or p[2]<-10 else 8) else 'W'
        if k=='orelha': return 'W' if f==0 else 'O'
        if k=='rabo': return 'D' if f<4 and j in(2,5) else 'O'
        if k=='rabo2': return ('W' if alto else 'D') if f==5 or f<4 and j>5 else 'D' if f<4 and j in(0,3) else 'O'
        if k=='tras' and not alto: return 'O' if f<4 and j==5 or f==5 else 'W'
        return 'W'
    return m
CHj=dict(queixo=['WWWWW']*4,nuca=['OOOOO','OODOO','OWOOO','WWWWW'])
b15=gato(['ODODO','OOOOO','ODODO','OOWOO'],(['OODO','OODO','OOWW','WWWW'],['ODOO','ODOO','OOOW','WWWW']),['OOWOO','OEWEO','WWWWW','WWWWW'],CHj,
 ['OOOO','DDDO','OOOO','ODDD','OOOO','WOOO','WWWW'],(['ODODOWW','ODODOWW','OOWWWWW'],['ODODOWW','OOODOOW','OWWWOWW']),['WWWW']*3,['ODDO','OOOO','OWWO'],['WWWW']*7,'DODOO',
 [['WWWWWW']*2]*2+[['WWWWWW','OOOOOO']]*2,['WWW','WPW','WWW','WWW'],'OW')
b16=gato(['OOOOO','ODODO','OOWOO','OOWOO'],(['OOOO','OOOO','WWWW','WWWW'],)*2,['OOWOO','OEWEO','WWWWW','WWWWW'],CHj,
 ['OOOO','DDOO','OOOO','OODD','WOOO','WWOW','WWWW'],(['OOOOWWW','OOWWWWW','WWWWWWW'],['OOOOOWW','OWWOWWW','WWWWWWW']),['WWWW']*3,['OOOO','WOOW','WWWW'],['WWWW']*7,'WWODO',
 [['WWWWWW']*2]*4,['WWW','WPW','WWW','WWW'],'OW')
ops4={13:('cinza13',rajado(True),f10,'rajado, listras suaves'),14:('cinza14',rajado(True),f10,'rajado, listras bem suaves'),
      15:('jellie15',jellie(False),b15,'Jellie, manto cinza escuro'),16:('jellie16',jellie(True),b16,'Jellie, mais branca, cinza claro')}
if __name__=='__main__': casal(ops4,((13,14),(15,16)),'gatos-rodada4.png')
