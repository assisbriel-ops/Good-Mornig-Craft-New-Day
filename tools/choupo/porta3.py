# Choupo (1), rodada 6: a 14 = porta 13 (casca) com o contorno da folha completo e as ripas deitadas. Rodar na raiz do repo.
import sys;sys.path.insert(0,'/mnt/project-files/choupo');sys.path.insert(0,'tools')
from porta2 import *; from gm_tools import _img
H={1:0,2:1,3:2,4:3,5:4,6:5,7:5,8:6,9:6,10:6,11:6,12:6,13:5,14:5,15:4,16:3,17:2,18:1}   # meia largura do contorno
cont=np.zeros((32,16),bool);nerv=cont.copy();furo=cont.copy()
for y,h in H.items():
    for dx in range(-h,h+1):
        k=abs(dx);x=8+dx
        if k==h: cont[y,x]=True
        elif k==0 or any(y==r-k for r in(8,12,16)): nerv[y,x]=True
        else: furo[y,x]=True
nerv[18,8]=True;cont[19:21,8]=True
JUN=(4,10,15,21,26);ab=cor(casca);fd=fibra(33,False,.013);L=np.zeros((32,16));t=[.012,-.012,.018,-.010,.008,-.006];k=0
for y in range(32):
    if y in JUN: L[y]=.325+fd[y]*.7;k+=1
    else: L[y]=.425+t[k]+.022*(y==0 or y-1 in JUN)-.018*(y+1 in JUN)+fd[y]
L+=G;L[:,0]+=.012;L[:,15]-=.03;L[31]-=.05
FO=cont|nerv;s_=np.roll(FO,1,0)&~FO&~furo;L[s_]-=.045                       # sombrinha da folha na ripa
q=np.clip(1-1.5*np.clip(.41-L,0,.3),.7,1)
E14=np.dstack([np.clip(np.rint(rgb(np.dstack([L,ab[0]*q,ab[1]*q]))),0,255),np.where(furo,0,255.)])
fb=fibra(8)
E14[cont,:3]=alvo(.930-.035*(xx2>8)-.0015*yy2+fb*.7)[cont];E14[nerv,:3]=alvo(.872+fb*.7)[nerv]
E14[metal]=A0[metal]
if __name__=='__main__':
    _img(E14[:16]).save(J+'porta-14-top.png');_img(E14[16:]).save(J+'porta-14-bottom.png')
    folhas=[abrir(P+c+'_poplar_leaves.png') for c in('red','orange','yellow')]
    W,D=fundo(1120,700,'Porta do choupo: a 14 está ok?','Na casinha, a porta 14 na parede de choupo. Ao lado, a de carvalho escuro, para ver a diferença.')
    for i,(n,a) in enumerate((('13 · como você viu',C[2][2]),('14 · ajustada',E14))):
        D.text((40+i*284,80),n,font=ft(22),fill='white');z=_img(a).resize((256,512),0);W.paste(z,(40+i*284,124),z)
    cn=Image.new('RGB',(80,80),(150,190,230))
    for x in range(5): f=_img(folhas[x%3]);cn.paste(f,(x*16,0),f);f=_img(folhas[(x+1)%3]);cn.paste(f,(x*16,16),f)
    for y in(2,3,4):
        for x in range(5): cn.paste(_img(casca if x==0 else S['t'] if x<3 else b('dark_oak_planks')).convert('RGB'),(x*16,y*16))
    for x,a in((1,E14),(3,porta('dark_oak'))): cn.paste('#4B5562',(x*16,48,x*16+16,80));z=_img(a);cn.paste(z,(x*16,48),z)
    W.paste(cn.resize((480,480),0),(608,140));W.save(J+'porta-rodada3.png')
    c=E14[...,:3];e=np.zeros((32,16),bool)
    for ax in(0,1):
        for z in(1,-1): e|=(c==np.roll(c,z,ax)).all(-1)
    print('iguais %.0f%%'%(e[~furo].mean()*100))
