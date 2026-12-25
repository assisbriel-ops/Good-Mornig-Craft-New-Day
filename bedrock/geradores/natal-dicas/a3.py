from PIL import Image
S='/home/user/w/saida/textures/ui/'
c=Image.new('RGB',(1500,1500),(60,46,42))
for n,x,y,s in(('Scaffolding',0,0,(500,500)),('inventory_warning_xbox',510,0,(478,514)),('tnt_animated',1000,0,(500,188)),('world-preview-flat-fixed-pixels',1000,200,(500,272)),('update_world_chunks',0,520,(760,760))):
    i=Image.open(S+n+'.png').resize(s,Image.LANCZOS if n!='Scaffolding' else 0);c.paste(i,(x,y),i)
i=Image.open(S+'world_upgrade.png')
for k,q in enumerate((0,10,14,31)): c.paste(i.crop((q*130,0,q*130+130,127)).resize((364,356),0),(770+k%2*368,520+k//2*360))
c.save('/home/user/w/a3.png')
