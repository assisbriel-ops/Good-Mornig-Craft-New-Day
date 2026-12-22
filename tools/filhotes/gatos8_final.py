from gatos8 import *
import gatos1
r='preto31'; FAM[r]=dict(FAM['preto29']); FAM[r]['M']=np.array([z for z in pt if .41<oklab(z[None])[0,0]<.46]); BT[r]=gatos1.BASE[r]=dict(BT['preto29'],O=.395,D=.35,M=.43)
if __name__=='__main__':                                # adulto 29 como foi aprovado; filhote um pouco mais claro
    salvar(gatos2.pinta2(r,bp(0)),OUT+'preto-31-filhote.png'); t=abrir(OUT+'preto-31-filhote.png'); a=Image.open(OUT+'preto29-29-adulto.png'); velho=Image.open(OUT+'preto29-29-filhote.png'); novo=Image.open(OUT+'preto-31-filhote.png')
    print('L mediana filhote',np.median(oklab(t[opaco(t)][:,:3])[:,0]).round(3))
    F=lambda t:ImageFont.truetype(FONTE,t); c=(50,60,40); o=Image.new('RGB',(1500,460),(196,212,168)); d=ImageDraw.Draw(o); cola=lambda m,cx,base:o.paste(m,(int(cx-m.width/2),int(base-m.height)),m)
    d.text((20,28),'29, adulto (sem mudança)',font=F(24),fill=c); d.text((560,28),'filhote antes',font=F(24),fill=c); d.text((980,12),'31',font=F(44),fill=c); d.text((1055,28),'filhote mais claro',font=F(24),fill=c)
    cola(render(a,GATO,38,20,16),260,430); cola(render(velho,GATINHO,38,20,20),660,430)
    cola(render(novo,GATINHO,38,20,20),1100,430); cola(render(novo,GATINHO,0,14,13),1290,430); cola(render(novo,GATINHO,215,28,13),1410,430); o.save(OUT+'preto-31.png')
