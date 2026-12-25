from PIL import Image,ImageDraw
import sys,glob
S='/home/user/w/saida/textures/ui/'
fs=[f for f in sorted(glob.glob(S+'*.png')+glob.glob(S+'*icons/*.png')) if Image.open(f).width<200]
c=Image.new('RGB',(1470,560),(60,46,42));d=ImageDraw.Draw(c)
for k,f in enumerate(fs):
    i=Image.open(f);r=min(140//i.width,120//i.height,5);i=i.resize((i.width*r,i.height*r),0);X=k%10*147;Y=k//10*138;c.paste(i,(X,Y+12),i);d.text((X,Y),f.split('/')[-1][:-4][:24],'white')
c.save('/home/user/w/a1.png')
c=Image.new('RGB',(1560,1250),(60,46,42));y=0
def r(n,b,k):
    global y
    i=Image.open(S+n+'.png').crop(b);i=i.resize((i.width*k,i.height*k),0);c.paste(i,(0,y),i);y+=i.height+6
r('marketplace_error_graphic_anim_tree',(0,0,776,80),2);r('marketplace_error_graphic_anim_water',(0,0,776,80),2);r('hammersmashedits',(0,0,980,109),1);r('mine_chop_dig_animation',(0,0,390,10),4);r('mine_chop_dig_animation',(390,0,780,10),4);r('csb_animated_banner_default',(0,0,396,96),2);r('csb_animated_banner_hover',(0,0,396,64),2);r('Wishlist_PDP_UI',(0,0,582,120),2)
c.save('/home/user/w/a2.png')
