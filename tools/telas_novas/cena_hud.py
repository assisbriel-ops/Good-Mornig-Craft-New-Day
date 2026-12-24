import sys;sys.path.insert(0,'/mnt/project-files/telas-novas/ferramentas')
from localizadora import *
import zipfile,io
P0='assets/minecraft/textures/gui/sprites/hud/'
def van(n):return Image.open(io.BytesIO(zipfile.ZipFile('/tmp/w/jars/26.4.1.jar').read(P0+n+'.png'))).convert('RGBA')
def tint(i,c):
  a=np.array(i).astype(float);a[...,:3]*=np.array(c)/255;return im(a)
def cena(op,W=230,H=74):
  T=lambda n:Image.open(R+n+'.png').convert('RGBA')
  s=Image.new('RGBA',(W,H));gr=T('block/grass_block_top')
  try:
    ga=np.array(gr).astype(float)
    if abs(ga[...,0]-ga[...,1]).mean()<6:ga[...,:3]*=np.array([.57,.74,.35])
    gr=im(ga)
  except Exception:pass
  for x in range(0,W,16):
    for y in range(0,H,16):s.paste(gr,(x,y))
  x0=(W-182)//2;y0=H-29
  hb=T('gui/sprites/hud/hotbar');s.alpha_composite(hb,(x0,H-22));s.alpha_composite(T('gui/sprites/hud/hotbar_selection'),(x0-1,H-23))
  for i,n in enumerate(['iron_sword','iron_pickaxe','compass_00','bread','filled_map']):s.alpha_composite(T('item/'+n),(x0+3+i*20,H-19))
  for i in range(10):
    s.alpha_composite(T('gui/sprites/hud/heart/container'),(x0+i*8,H-39));s.alpha_composite(T('gui/sprites/hud/heart/full'),(x0+i*8,H-39))
    s.alpha_composite(T('gui/sprites/hud/food_full'),(x0+182-9-i*8,H-39))
  if op==0:
    b=van('locator_bar_background');B=Image.new('RGBA',(182,5));B.paste(b.crop((5,0,7,5)).resize((172,5),0),(5,0));B.paste(b.crop((0,0,5,5)),(0,0));B.paste(b.crop((7,0,12,5)),(177,0));D=[van('locator_bar_dot/default_%d'%i) for i in range(4)];U,V=[van('locator_bar_arrow_'+k).crop((0,0,7,5)) for k in('up','down')]
  else:
    B,D=OP[op];B=im(B);D=[im(d) for d in D];U,V=im(up),im(dn)
  s.alpha_composite(B,(x0,y0))
  for x,k,c in ((22,0,(230,75,60)),(55,1,(70,150,230)),(104,0,(250,205,70)),(136,2,(170,100,220)),(160,3,(255,255,255))):
    s.alpha_composite(tint(D[k],c),(x0+x,y0-2))
    if x==22:s.alpha_composite(U,(x0+x+1,y0-6))
    if x==55:s.alpha_composite(V,(x0+x+1,y0+6))
  return s
if __name__=='__main__':
  S=Image.new('RGB',(230*4,4*74*4+30),(30,30,30))
  for i,o in enumerate((0,2,3,4)):S.paste(cena(o).convert('RGB').resize((920,296),0),(0,i*306))
  S.save('/tmp/w/hud.png')
