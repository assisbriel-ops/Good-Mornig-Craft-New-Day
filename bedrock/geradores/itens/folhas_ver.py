import sys,os,glob;sys.path.insert(0,'/tmp/w');from sheet import sheet
from PIL import Image
O='/tmp/w/itens/para-a-base/textures/'
P=[(os.path.basename(p)[:-4],p) for p in sorted(glob.glob(O+'items/**/*.*',recursive=True))]
print(len(P));k=26
sheet(P[:390],'/tmp/w/o1.png',cols=26,c=44);sheet(P[390:],'/tmp/w/o2.png',cols=26,c=44)
def big(n,s,bg=(90,90,110)):
    im=Image.open(O+n).convert('RGBA');b=Image.new('RGBA',im.size,bg+(255,));b.alpha_composite(im);return b.resize((im.width*s,im.height*s),0).convert('RGB')
big('particle/particles.png',2).save('/tmp/w/o3.png')
c=Image.new('RGB',(1300,900),(139,139,139));x=0
for i,n in enumerate(('geyser_base','geyser_plume','geyser_poof','noxious_gas')):
    im=Image.open(O+f'particle/{n}.png');s=Image.new('RGBA',(128,16),(90,90,110,255))
    for j in range(8):t=im.crop((0,j*16,16,j*16+16));s.paste(t,(j*16,0),t)
    c.paste(s.resize((768,96),0).convert('RGB'),(0,i*100))
c.paste(big('particle/pale_oak_leaves_atlas.png',8),(790,0));c.paste(big('particle/orange_poplar_leaves_atlas.png',8),(1030,0));c.paste(big('particle/biome_tinted_leaves_atlas.png',8),(1030,70))
c.paste(big('map/map_icons.png',6),(790,250));c.paste(big('misc/enchanted_item_glint.png',2),(0,410));c.paste(big('models/armor/copper_baby.png',6),(270,410));c.paste(big('particle/infested.png',6),(1180,250));c.paste(big('particle/cherry_petal_atlas.png',6),(1180,360))
c.paste(big('particles/trial_spawner_atlas.png',10),(1180,480));c.paste(big('particles/trial_spawner_ominous_atlas.png',10),(1180,570))
for i,t in enumerate(('boots','helmet','chestplate','leggings')):
    for k,m in enumerate(('iron','gold','diamond','netherite','copper','leather')):
        b=Image.new('RGBA',(16,16),(139,139,139,255));q=O+f'items/{m}_{t}.'+('tga' if m=='leather' and t!='chestplate' else 'png');a=Image.open(q).convert('RGBA');a.putalpha(a.getchannel('A').point(lambda v:255 if v else 0));b.alpha_composite(a);tr=Image.open(O+f'trims/items/{t}_trim.png');b.alpha_composite(tr);c.paste(b.resize((48,48),0).convert('RGB'),(670+k*50,660+i*50))
c.save('/tmp/w/o4.png')
