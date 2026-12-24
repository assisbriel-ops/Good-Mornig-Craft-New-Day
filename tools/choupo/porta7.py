# Choupo (1), final: porta 22 = 19 com a macaneta 2x2 do mangue GM; icone 23. Rodar na raiz do repo.
import sys;sys.path.insert(0,'/mnt/project-files/choupo');sys.path.insert(0,'tools')
from porta6 import *; from gm_tools import _img
MG=porta('mangrove');mm=(xx2>10)&(yy2>15)&(yy2<24)&(MG[...,3]>0)&(np.ptp(MG[...,:3],axis=2)<4)
ys,xs=np.nonzero(mm);print('macaneta',list(zip(ys.tolist(),xs.tolist())))
FN=monta(2,False);y0,x0=20,12
for y,x in zip(ys,xs): FN[y-ys.min()+y0,x-xs.min()+x0]=MG[y,x]
FN[y0+2,x0:x0+2,:3]*=.84                                                     # sombrinha curta embaixo
IN=icone(False,3);im_=b('../item/mangrove_door');n2=(im_[...,3]>0)&(np.ptp(im_[...,:3],axis=2)<4)&(xx>8);IN[n2]=im_[n2];print('icone',list(zip(*np.nonzero(n2))))
if __name__=='__main__':
    _img(FN[:16]).save(J+'porta-22-top.png');_img(FN[16:]).save(J+'porta-22-bottom.png');_img(IN).save(J+'icone-porta-23.png')
    folhas=[abrir(P+c+'_poplar_leaves.png') for c in('red','orange','yellow')]
    W,D=fundo(1120,690,'Porta do choupo, final: 22, com o ícone 23','A maçaneta é a 2x2 da nossa porta de mangue.')
    D.text((40,76),'22 · Porta',font=ft(22),fill='white');z=_img(FN).resize((256,512),0);W.paste(z,(40,116),z)
    cn=Image.new('RGB',(80,80),(150,190,230))
    for x in range(5):
        for r in(0,1): f=_img(folhas[(x+r)%3]);cn.paste(f,(x*16,r*16),f)
    for y in(2,3,4):
        for x in range(5): cn.paste(_img(casca if x in(0,4) else S['t']).convert('RGB'),(x*16,y*16))
    cn.paste('#4B5562',(32,48,48,80));z=_img(FN);cn.paste(z,(32,48),z);W.paste(cn.resize((480,480),0),(340,132))
    D.text((860,76),'23 · Ícone',font=ft(22),fill='white');D.rectangle((860,132,1069,341),fill='#8B8B8B');z=_img(IN).resize((192,192),0);W.paste(z,(869,141),z)
    W.save(J+'porta-final.png')
