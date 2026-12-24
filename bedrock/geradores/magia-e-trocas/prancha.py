import sys
from PIL import Image,ImageDraw,ImageFont
P=sys.argv[1]+'/';F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
L=[('bigorna','Bigorna'),('encantamento','Mesa de encantamento'),('pocoes','Suporte de poções'),('cavalo','Burro com baú (cavalo e lhama também)'),('farol','Farol'),('aldeao','Aldeão')]
I=[Image.open(P+n+'.png').convert('RGB') for n,_ in L];I=[i.crop((152,152,i.width-152,i.height-152)) for i in I]
c=[max(I[k+j].width for k in(0,2,4)) for j in(0,1)];S=Image.new('RGB',(sum(c)+120,sum(max(I[k].height,I[k+1].height)+80 for k in(0,2,4))+40),(120,150,120));d=ImageDraw.Draw(S);y=30
for k in(0,2,4):
    for j in(0,1):
        x=40+j*(c[0]+40);d.text((x+8,y),L[k+j][1],font=F,fill=(255,255,255));S.paste(I[k+j],(x,y+44))
    y+=max(I[k].height,I[k+1].height)+80
S.save(sys.argv[2])
