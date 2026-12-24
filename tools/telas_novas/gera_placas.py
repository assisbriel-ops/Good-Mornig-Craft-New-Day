import sys,os;sys.path.insert(0,os.path.dirname(__file__))
from placas import *;from PIL import Image
R=sys.argv[1];O=sys.argv[2]
T=R+'/assets/minecraft/textures/entity/signs/'
for w in 'oak spruce birch jungle acacia dark_oak mangrove cherry bamboo crimson warped'.split():
  a=np.array(Image.open(T+w+'.png').convert('RGBA'));h=np.array(Image.open(T+'hanging/'+w+'.png').convert('RGBA'))
  for n,i in (('block/%s_sign'%w,conv(a,SIGN)),('block/%s_hanging_sign'%w,conv(h,HANG)),('gui/signs/'+w,tela(a))):
    p=O+'/26.2/assets/minecraft/textures/'+n+'.png';os.makedirs(os.path.dirname(p),exist_ok=True);Image.fromarray(i).save(p)
