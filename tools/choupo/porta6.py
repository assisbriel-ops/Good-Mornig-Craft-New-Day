# Choupo (1), rodada 9: recorte exato da folha da 16, so descido: 19 (2 px, com argola) e 20 (3 px, sem argola). Icone 21. Rodar na raiz do repo.
import sys;sys.path.insert(0,'/mnt/project-files/choupo');sys.path.insert(0,'tools')
import porta4 as p4
from porta5 import *; from gm_tools import _img
def monta(dy,argola):
    c,n,f=[np.roll(m_,dy,0) for m_ in(p4.cont,p4.nerv,p4.furo)]
    FO=c|n;s=np.roll(FO,1,0)&~FO&~f
    L=np.zeros((32,16));Lm=L.copy();k=0
    for y in range(32):
        Lm[y]=LC+RIP[k]
        if y in JUN: L[y]=LC-.10+fd[y]*.7;k+=1
        else: L[y]=LC+RIP[k]+.022*(y==0 or y-1 in JUN)-.018*(y+1 in JUN)+fd[y]
    L+=G;L[:,0]+=.012;L[:,15]-=.03;L[31]-=.05;L[s]-=.055
    if argola: L[20,12:14]-=.045;L[21,12:14]-=.03;L[23,11:15]-=.05
    o=np.dstack([marrom(L,Lm),np.where(f,0,255.)])
    o[c,:3]=branco(.915-.03*(xx2>8)-.0015*yy2+fb*.7,np.full((32,16),.016))[c]
    o[n,:3]=branco(.858+fb*.7,np.full((32,16),.021))[n]
    o[dob_]=A0[dob_]
    if argola:
        print('esbarra na argola:',(arg&(FO|f)).any());o[arg]=OAK[arg]
    assert (o[dy:,:,3]==E16[:32-dy,:,3]).all()                               # mesmo recorte da 16
    return o
F1=monta(2,True);F2=monta(3,False)
def icone(argola,dy):
    I=np.zeros((16,16,4));k=0
    for y in range(1,16):
        for x in range(3,13):
            l=LC+ti[k]+.018*(y==1)-.03*(x==12)+fd[y,x]*.8-.02*(y-1)/14-.045*(y==15)
            if y in sj: l=LC-.09+fd[y,x]*.7
            I[y,x,:3]=marrom(np.array([[l]]),LC+ti[k])[0,0];I[y,x,3]=255
        k+=y in sj
    for j,r in enumerate(["...#...","..#v#..",".#.v.#.","#.xvx.#","#x.v.x#","#..v..#",".#.v.#.","..#v#..","...#..."]):
        for i,ch in enumerate(r):
            y,x=j+dy,i+4
            if ch=='#': I[y,x,:3]=branco(np.array([[.905-.02*(i>3)]]),np.array([[.016]]))[0,0]
            elif ch in'vx': I[y,x,:3]=branco(np.array([[.858]]),np.array([[.021]]))[0,0]
            elif 0<sum(c=='#' for c in r[:i])<2 and '#' in r[i:]: I[y,x]=0
    if argola: I[nm]=ioak[nm]
    return I
I1=icone(True,3)
if __name__=='__main__':
    for n,a in((19,F1),(20,F2)): _img(a[:16]).save(J+f'porta-{n}-top.png');_img(a[16:]).save(J+f'porta-{n}-bottom.png')
    _img(I1).save(J+'icone-porta-21.png');_img(icone(False,3)).save(J+'icone-porta-21-sem-argola.png')
    folhas=[abrir(P+c+'_poplar_leaves.png') for c in('red','orange','yellow')]
    W,D=fundo(1120,1130,'Porta do choupo: 19 ou 20? E o ícone 21: ok?','O recorte da folha é o mesmo da 16, só mais baixo.')
    for i,(n,s,a) in enumerate((('16 · como estava','folha no lugar de antes',E16),('19 · desceu 2 pixels','a argola cabe, mas apertada',F1),('20 · desceu 3 pixels','encosta na argola, então ela sai',F2))):
        X=40+i*360;D.text((X,76),n,font=ft(22),fill='white');D.text((X,106),s,font=ft(15),fill='#E3E8DA')
        z=_img(a).resize((240,480),0);W.paste(z,(X,136),z)
        cn=Image.new('RGB',(80,64),(150,190,230))
        for x in range(5): f=_img(folhas[(x+i)%3]);cn.paste(f,(x*16,0),f)
        for y in(1,2,3):
            for x in range(5): cn.paste(_img(casca if x in(0,4) else S['t']).convert('RGB'),(x*16,y*16))
        cn.paste('#4B5562',(32,32,48,64));z=_img(a);cn.paste(z,(32,32),z);W.paste(cn.resize((320,256),0),(X,640))
    D.text((40,920),'21 · Ícone',font=ft(22),fill='white');D.rectangle((190,916,349,1075),fill='#8B8B8B');z=_img(I1).resize((160,160),0);W.paste(z,(190,916),z)
    pal=abrir('proximas/1.21.4/assets/minecraft/textures/item/pale_oak_door.png')
    for k,a in enumerate([I1]+[b('../item/'+n+'_door') for n in('oak','spruce','birch','mangrove','cherry')]+[pal]):
        X=380+k*100;D.rectangle((X,950,X+89,1039),fill='#8B8B8B');z=_img(a).resize((80,80),0);W.paste(z,(X+5,955),z)
    W.save(J+'porta-rodada6.png')
