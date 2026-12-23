from abelha1 import *
import coelho2; from coelho2 import adulto,ad,fi,filhote,patinhas,COELHO,COELHINHO,COELHO_VELHO,velho; A2='assets/minecraft/textures/entity/rabbit/'
r='caerbannog'; O2='/mnt/project-files/filhotes/floresta/coelho/'
salvar(ad(r),O2+r+'-adulto.png'); salvar(fi(filhote)(r),O2+r+'-19.png'); salvar(fi(patinhas)(r),O2+r+'-20.png')
f=fam(); salvar(pintar(ABELHINHA,igual,f),OUT+'abelha-21.png'); salvar(pintar(ABELHINHA,fofa,f),OUT+'abelha-22.png')
I=Image.open
prancha({19:(I(O2+r+'-19.png'),'igual ao adulto'),20:(I(O2+r+'-20.png'),'barriguinha e patas claras')},[(r,19,20)],'/tmp/a.png',lambda r:I(O2+r+'-adulto.png'),COELHO,COELHINHO,ea=14,ef=22.5,antigo=(lambda r:I(A2+r+'.png'),COELHO_VELHO))
prancha({21:(I(OUT+'abelha-21.png'),'igual ao adulto'),22:(I(OUT+'abelha-22.png'),'golinha creme, bumbum dourado')},[('bee',21,22)],'/tmp/b.png',lambda r:I(A+'bee.png'),ABELHA,ABELHINHA,ea=16,ef=42,fundo=((122,143,92),)*2)
o=Image.new('RGB',(1500,1240)); o.paste(I('/tmp/a.png'),(0,0)); o.paste(I('/tmp/b.png'),(0,620)); o.save('/mnt/project-files/filhotes/floresta/prancha6-coelho-abelha.png')
