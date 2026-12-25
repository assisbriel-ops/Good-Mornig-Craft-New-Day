from PIL import Image,ImageDraw,ImageFont
import sys;sys.path.insert(0,'tools');import gm_tools as g
print(g.FONTE)
S=5;M=40;F=lambda t:ImageFont.truetype(g.FONTE,t)
L=[[('1.1','3x4_garca_no_amanhecer','Garça no amanhecer'),('1.2','3x4_ramo_de_laranjeira','Ramo de laranjeira')],[('2.1','4x2_urso_polar_dormindo','Urso-polar dormindo'),('2.2','4x2_canoa_vermelha_no_lago','Canoa vermelha no lago')],[('3.1','4x3_elefante_e_passarinho','O elefante e o passarinho'),('3.2','4x3_cauda_da_baleia','Cauda da baleia')],[('4.1','4x4_arvore_dourada','Árvore dourada'),('4.2','4x4_jamanta_no_azul','Jamanta no azul')]]
T=['3 x 4','4 x 2','4 x 3','4 x 4'];W=640*2+M*3
def row(im,d,x,y,it):
    n,f,t=it;a=Image.open(f+'.png').convert('RGB');a=a.resize((a.width*S,a.height*S),0);d.rectangle([x+7,y+7,x+a.width+7,y+a.height+7],fill=(203,190,163));im.paste(a,(x,y));d.text((x,y+a.height+14),n,font=F(30),fill=(170,60,45));d.text((x+58,y+a.height+16),t,font=F(26),fill=(70,50,35));return a.size
H=sum(Image.open(r[0][1]+'.png').height*S+150 for r in L)+60
im=Image.new('RGB',(W,H),(236,226,204));d=ImageDraw.Draw(im);y=30
for t,r in zip(T,L):
    d.text((M,y),t+' blocos',font=F(34),fill=(70,50,35));y+=56
    w=Image.open(r[0][1]+'.png').width*S;x0=(W-2*w-M)//2;h=[row(im,d,x0+i*(w+M),y,it) for i,it in enumerate(r)][0][1];y+=h+94
im.save('prancha2.png');print(im.size)
