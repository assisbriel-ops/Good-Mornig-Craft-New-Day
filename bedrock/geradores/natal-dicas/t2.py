from motor import *
sk=pele(); c=Image.new('RGB',(1500,900),(45,34,32))
print(np.unique(tex('block/destroy_stage_5').reshape(-1,4),axis=0)[:12])
for k,(y,hy,S,e) in enumerate([(-14,0,4,1.25),(-14,-20,4,1.25),(-20,-15,4,1.25),(-20,-15,2,1.25),(-20,-15,1,1.25),(-25,-20,4,1.4),(-14,-20,3,1.12)]):
    a=Cena(62,64,20,54,S=S); boneco(a,sk,yaw=y,head=(0,hy),e=e); a.cubo((-6,0,17),'grama',quebra=6)
    i=a.sai();i=i.resize((i.width*6,i.height*6),0);c.paste(i,(k%4*370,k//4*440),i)
c.save('/home/user/w/t2.png')
