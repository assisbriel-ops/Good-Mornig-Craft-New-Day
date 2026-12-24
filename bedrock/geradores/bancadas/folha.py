from PIL import Image,ImageDraw,ImageFont
import glob,os
R='/home/user/good-mornig-craft-new-day/';O='/mnt/project-files/interface-bedrock/previas/'
c=glob.glob(R+'assets/minecraft/textures/entity/player/wide/steve.png')+glob.glob(R+'vanilla/**/player/wide/steve.png',recursive=True)
im=Image.open('/tmp/o/inventario.png').convert('RGBA')
if c:
    s=Image.open(c[0]).convert('RGBA');f=Image.new('RGBA',(16,32));k=s.width//64
    for (x,y,w,h),p in [((8,8,8,8),(4,0)),((20,20,8,12),(4,8)),((44,20,4,12),(0,8)),((36,52,4,12),(12,8)),((4,20,4,12),(4,20)),((20,52,4,12),(8,20))]:f.alpha_composite(s.crop((x*k,y*k,(x+w)*k,(y+h)*k)).resize((w,h),0),p)
    f=f.resize((32*4*1*7//8,64*4*7//8),0);X=(40+150+49)*4;im.alpha_composite(f,(X-f.width//2,(40+71)*4-f.height))
    print('boneco',c[0])
im.save('/tmp/o/inventario.png')
g=R+'assets/minecraft/textures/font/ascii.png'
g=g if os.path.exists(g) else (glob.glob(R+'vanilla/**/font/ascii.png',recursive=True)+[None])[0]
if g:
    A=Image.open(g).convert('RGBA');k=A.width//128;c=Image.open('/tmp/o/cartografia2.png').convert('RGBA')
    def esc(t,x,y,cor):
        for h in t:
            if h==' ':x+=4;continue
            n=ord(h);q=A.crop((n%16*8*k,n//16*8*k,(n%16+1)*8*k,(n//16+1)*8*k));b=q.getchannel('A').getbbox();w=-(-b[2]//k)
            q=q.resize((32,32),0);c.paste(Image.new('RGBA',(32,32),cor),(int((x+40)*4),int((y+40)*4)),q.getchannel('A'));x+=w+1
    esc('Nome do mapa',10,13,(76,76,76,255));esc('Meu mapa',86,13,(255,255,255,255));c.save('/tmp/o/cartografia2.png')
N=[('inventario','Inventário'),('bancada','Bancada de trabalho'),('cartografia2','Mesa de cartografia'),('tear','Tear'),('cortador','Cortador de pedra'),('ferraria','Mesa de ferraria'),('rebolo','Rebolo')]
ims={}
for n,t in N:
    i=Image.open(f'/tmp/o/{n}.png').convert('RGBA');w=i.width//4
    i=i.crop((34*4,10*4,i.width-34*4,i.height-34*4)) if w>300 else i.crop((34*4,34*4,i.width-34*4,i.height-34*4));ims[n]=i
    i.convert('RGB').save(O+n.replace('2','')+'.png')
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',34)
F=Image.new('RGB',(2880,2500),(120,150,120));d=ImageDraw.Draw(F)
P=dict(inventario=(70,80),bancada=(1450,80),cartografia2=(60,950),tear=(1020,950),cortador=(1980,950),ferraria=(540,1810),rebolo=(1500,1810))
P={k:(x,y) for k,(x,y) in P.items()}
for n,t in N:
    F.paste(ims[n].convert('RGB'),P[n]);d.text((P[n][0]+24,P[n][1]-52),t,font=ft,fill='white')
F.save(O+'bancadas-prancha.png')
