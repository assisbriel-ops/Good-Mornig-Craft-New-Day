from motor import *
sk=pele(); c=Image.new('RGB',(1400,560),(45,34,32)); x=0
def show(cn):
    global x
    i=cn.sai(); i=i.resize((i.width*4,i.height*4),0); c.paste(i,(x%1400,x//1400*270),i); x+=280
def novo(): return Cena(70,64,22,50)
a=novo(); boneco(a,sk); a.cubo((-8,0,14),'grama',quebra=5); show(a)
a=novo(); boneco(a,sk,ra=(40,0),la=(-40,0),rl=(-35,0),ll=(35,0)); show(a)
a=novo(); boneco(a,sk,lean=25,agacha=3,ra=(20,0),la=(-10,0),rl=(20,0),ll=(-20,0)); show(a)
a=novo(); boneco(a,sk,ra=(80,30),segura=('oak_planks',6)); a.cubo((-2,0,14),'oak_planks');a.chao((-18,0,14),16,(150,140,130)); show(a)
a=novo(); boneco(a,sk,ra=(170,0)); a.cubo((-8,0,14),'bancada'); show(a)
a=Cena(70,64,22,50,S=1); boneco(a,sk); a.cubo((-8,0,14),'grama',quebra=5); show(a)
a=novo(); boneco(a,sk,yaw=-30); show(a)
a=novo(); boneco(a,sk,yaw=0); show(a)
a=novo(); boneco(a,sk,lean=60,piv=1,head=(-30,0),ra=(150,0),la=(20,0),rl=(20,0),ll=(-20,0)); show(a)
c.save('/home/user/w/t1.png')
