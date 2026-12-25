from PIL import Image,ImageDraw,ImageFont
import glob
F=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in f and 'Sans' in f and 'Mono' not in f and 'Oblique' not in f and 'Italic' not in f]
ft=ImageFont.truetype(sorted(F)[0],24)
E=6;U=32*E
W,HH=1840,1500
o=Image.new('RGB',(W,HH),(214,201,180));d=ImageDraw.Draw(o)
L=[(1,'Peixinho','1x1_peixinho_no_aquario',50,60),(2,'Ovo','1x1_ovo_na_frigideira',290,60),
(3,'Girafa','1x2_girafa_de_cachecol',50,330),(4,'Cuco','1x2_relogio_de_cuco',290,330),
(5,'Salsicha de suéter','2x1_cachorro_salsicha',540,60),(6,'Iglu e aurora','2x1_iglu_e_aurora',540,330),
(7,'Vitrola','2x2_vitrola_dourada',980,60),(8,'Beija-flor','2x2_beija_flor_no_hibisco',1410,60),
(9,'Tartaruga no recife','3x3_tartaruga_no_recife',540,600),(10,'Roda-gigante','3x3_roda_gigante',1180,600)]
for n,t,f,x,y in L:
    i=Image.open(f+'.png').convert('RGB');i=i.resize((i.width*E,i.height*E),0)
    d.rectangle((x+7,y+7,x+i.width+6,y+i.height+6),fill=(176,160,136));o.paste(i,(x,y))
    d.text((x,y+i.height+12),f'{n}. {t}',font=ft,fill=(60,42,30))
# junta o espaco vazio: 3x3 sobem
o=o.crop((0,0,W,1240));o.save('prancha.png')
