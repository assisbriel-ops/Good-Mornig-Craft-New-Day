from PIL import Image,ImageDraw,ImageFont
import glob
F=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in f and 'Sans' in f and 'Mono' not in f and 'Oblique' not in f and 'Italic' not in f]
ft=ImageFont.truetype(sorted(F)[0],24)
E=6;U=32*E
W,HH=1840,1500
o=Image.new('RGB',(W,HH),(214,201,180));d=ImageDraw.Draw(o)
L=[(11,'Pera','1x1_pera',50,60),(12,'Concha','1x1_concha',290,60),
(13,'Papoula','1x2_papoula_no_frasco',50,330),(14,'Flamingo','1x2_flamingo',290,330),
(15,'Gato dormindo','2x1_gato_dormindo',540,60),(16,'Passarinhos no fio','2x1_passarinhos_no_fio',540,330),
(17,'Cacto','2x2_cacto_no_vaso',980,60),(18,'Coelho na neve','2x2_coelho_na_neve',1410,60),
(19,'Cisne','3x3_cisne_no_lago',540,600),(20,'Montanha e sol','3x3_montanha_e_sol',1180,600)]
for n,t,f,x,y in L:
    i=Image.open(f+'.png').convert('RGB');i=i.resize((i.width*E,i.height*E),0)
    d.rectangle((x+7,y+7,x+i.width+6,y+i.height+6),fill=(176,160,136));o.paste(i,(x,y))
    d.text((x,y+i.height+12),f'{n}. {t}',font=ft,fill=(60,42,30))
# junta o espaco vazio: 3x3 sobem
o=o.crop((0,0,W,1240));o.save('prancha.png')
