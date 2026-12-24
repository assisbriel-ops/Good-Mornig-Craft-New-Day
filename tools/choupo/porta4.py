# Choupo (1), rodada 7: porta 14 com as ripas na listra clara da casca (15) e meio tom acima (16). Rodar na raiz do repo.
import sys;sys.path.insert(0,'/mnt/project-files/choupo');sys.path.insert(0,'tools')
from porta3 import *; from gm_tools import _img
kl=oklab(casca);bri=kl[...,0].mean(0);cl=np.argsort(bri)[-3:]               # as 3 colunas mais claras da casca
abc=np.median(kl[:,cl].reshape(-1,3),0);LC=abc[0];abc=abc[1:]
def clara(Lm,junta,kc=1.):
    L=np.zeros((32,16));k=0
    for y in range(32):
        if y in JUN: L[y]=Lm-junta+fd[y]*.7;k+=1
        else: L[y]=Lm+t[k]+.022*(y==0 or y-1 in JUN)-.018*(y+1 in JUN)+fd[y]
    L+=G;L[:,0]+=.012;L[:,15]-=.03;L[31]-=.05;L[s_]-=.055
    q=np.clip(1-.9*np.clip(Lm-L,0,.3),.75,1)*kc
    o=np.dstack([np.clip(np.rint(rgb(np.dstack([L,abc[0]*q,abc[1]*q]))),0,255),np.where(furo,0,255.)])
    o[FO]=E14[FO];o[metal]=A0[metal];return o
E15=clara(LC+.02,.15);E16=clara(LC+.09,.17)
if __name__=='__main__':
    print('listra',cl,bri.round(2),LC.round(3),np.hypot(*abc).round(3))
    for n,a in((15,E15),(16,E16)): _img(a[:16]).save(J+f'porta-{n}-top.png');_img(a[16:]).save(J+f'porta-{n}-bottom.png')
    folhas=[abrir(P+c+'_poplar_leaves.png') for c in('red','orange','yellow')]
    W,D=fundo(1120,980,'Porta clara do choupo: 15 ou 16?','Embaixo, cada porta na parede de choupo, com o tronco ao lado para ver de onde vem a cor.')
    for i,(n,s,a) in enumerate((('14 · nas alternativas','tons médios da casca',E14),('15 · Listra clara','a cor da listra clara da casca',E15),('16 · Mais clara','a mesma listra, meio tom acima',E16))):
        X=40+i*360;D.text((X,76),n,font=ft(22),fill='white');D.text((X,106),s,font=ft(15),fill='#E3E8DA')
        z=_img(a).resize((240,480),0);W.paste(z,(X,136),z)
        cn=Image.new('RGB',(80,64),(150,190,230))
        for x in range(5): f=_img(folhas[(x+i)%3]);cn.paste(f,(x*16,0),f)
        for y in(1,2,3):
            for x in range(5): cn.paste(_img(casca if x in(0,4) else S['t']).convert('RGB'),(x*16,y*16))
        cn.paste('#4B5562',(16,32,32,64));z=_img(a);cn.paste(z,(16,32),z);W.paste(cn.resize((320,256),0),(X,650))
    W.save(J+'porta-rodada4.png')
