# Choupo (2), final: alcapao 4 = o 1 com o recorte da folha 1 pixel mais baixo. Rodar na raiz do repo.
import sys;sys.path.insert(0,'/mnt/project-files/choupo');sys.path.insert(0,'tools')
from alcapao1 import *; from gm_tools import _img
c0,n0,f0=folha_diag();c,n,f=[np.roll(m_,1,0) for m_ in(c0,n0,f0)]
L,Lm=tabuado();A4=fim(L,Lm,c,n,f);ferragem(A4)
assert (A4[1:,:,3]==A1[:-1,:,3]).all()
if __name__=='__main__':
    _img(A4).save(J+'alcapao-4.png')
    W,D=fundo(1120,760,'Alçapão do choupo, final: 4','A folha é a mesma, só desceu 1 pixel.')
    for i,(t,a) in enumerate((('1 · como você viu',A1),('4 · final',A4))):
        D.text((40+i*360,80),t,font=ft(22),fill='white');z=_img(a).resize((320,320),0);W.paste(z,(40+i*360,120),z)
        W.paste(cena(a,0).crop((5,40,325,290)),(40+i*360,456))
    W.paste(cena(A4,1).crop((5,40,325,290)),(760,456))
    cn=Image.new('RGB',(48,48))
    for y in range(3):
        for x in range(3): cn.paste(_img(S['t']).convert('RGB'),(x*16,y*16))
    cn.paste('#4B5562',(16,16,32,48));z=_img(FN);cn.paste(z,(16,16),z)
    cn.paste('#4B5562',(16,0,32,16));z=_img(A4);cn.paste(z,(16,0),z)
    W.paste(cn.resize((320,320),0),(760,120));W.save(J+'alcapao-final.png')
