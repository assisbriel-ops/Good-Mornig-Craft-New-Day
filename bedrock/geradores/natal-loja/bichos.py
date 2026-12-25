"""Os 16 bichos da loja."""
import sys,os
from motor import *;from modelos import *
D='/mnt/project-files/criacao-de-natal/';ORI=D+'bedrock-dicas/originais/ui/';SAI=D+'bedrock-loja/para-a-base/textures/ui/';os.makedirs(SAI,exist_ok=True)
E='entity/'
def por(n,im,cheio=False):
    "encaixa no mesmo lugar em que o bicho original esta, centrado"
    o=Image.open(ORI+n+'.png').convert('RGBA');x0,y0,x1,y1=(0,0,*o.size) if cheio else o.getchannel('A').point(lambda v:255*(v>20)).getbbox()
    s=Image.new('RGBA',o.size);s.alpha_composite(im,(max(0,min((x0+x1-im.width)//2,o.width-im.width)),max(0,y1-im.height)));s.save(SAI+n+'.png')
def cx(n):
    a=Image.open(ORI+n+'.png').convert('RGBA').getchannel('A').point(lambda v:255*(v>20)).getbbox();return a[2]-a[0],a[3]-a[1]
def abelha(asa=35,**k):return montar(ABELHA,[(E+'bee/bee',None)],dict(wd=dict(r=(0,-15,asa)),we=dict(r=(0,15,-asa*.35+14)),p1=dict(r=(25,0,0)),p2=dict(r=(25,0,0)),p3=dict(r=(25,0,0))),**k)
A1=lambda c:render(abelha(38),yaw=36,pitch=26,roll=-20,dist=34,caber=c)
A2=lambda c:render(abelha(22),yaw=32,pitch=20,dist=34,caber=c)
A3=lambda c:render(abelha(38),yaw=-40,pitch=14,roll=8,dist=34,caber=c)
A4=lambda c:render(abelha(45),yaw=-30,pitch=12,roll=22,dist=34,caber=c)
def raposa_dorme(c):
    f=montar(RAPOSA,[(E+'fox/fox_sleep',None)],dict(corpo=dict(o=(0,21,-6),r=(90,0,-90)),rabo=dict(r=(-150,0,0)),cabeca=dict(o=(1,19.49,-3),r=(0,-120,0))),fora=('td','te','fd','fe'))
    return render(f,yaw=130,pitch=14,dist=60,caber=c)
def raposa_corre(c):
    f=montar(RAPOSA,[(E+'fox/fox',None)],dict(fd=dict(r=(-62,0,0)),fe=dict(r=(-22,0,0)),td=dict(r=(58,0,0)),te=dict(r=(18,0,0)),rabo=dict(r=(8,0,0)),cabeca=dict(r=(4,-20,0))))
    return render(f,yaw=68,pitch=10,dist=60,caber=c)
def cavalo(c):
    p=dict(corpo=dict(r=(-45,0,0)),pescoco=dict(o=(0,-6,-5),r=(5,0,0)),fe=dict(o=(4,3,-8),r=(-75,0,0)),fd=dict(o=(-4,3,-8),r=(-50,0,0)),te=dict(r=(12,0,0)),td=dict(r=(18,0,0)),rabo=dict(r=(65,0,0)))
    return render(montar(CAVALO,[(E+'horse/horse_brown',None),(E+'horse/horse_markings_whitedots',None)],p),yaw=-62,pitch=6,dist=110,caber=c)
def papagaio(c):return render(montar(PAPAGAIO,[(E+'parrot/parrot_blue',None)],dict(cabeca=dict(r=(0,-12,0)),c2={},crista=dict(r=(-24,0,0)))),yaw=-52,pitch=8,dist=34,caber=c)
def porco(c):return render(montar(PORCO,[(E+'pig/pig',None)],dict(cabeca=dict(r=(-6,14,10)),fd=dict(r=(-18,0,0)),te=dict(r=(-18,0,0)),fe=dict(r=(18,0,0)),td=dict(r=(18,0,0)))),yaw=30,pitch=24,roll=-6,dist=44,caber=c)
def axolote(c):
    p=dict(cabeca=dict(r=(-4,8,0)),fd=dict(r=(20,30,75)),fe=dict(r=(20,-30,-75)),td=dict(r=(20,-30,75)),te=dict(r=(20,30,-75)),rabo=dict(r=(0,34,0)),g1=dict(r=(-20,0,0)),g2=dict(r=(0,25,0)),g3=dict(r=(0,-25,0)))
    return render(montar(AXOLOTE,[(E+'axolotl/axolotl_lucy',None)],p),yaw=50,pitch=17,dist=52,caber=c)
def galinha(c):
    return render(montar(GALINHA,[(E+'chicken',None)],dict(wd=dict(r=(0,0,85)),we=dict(r=(0,0,-70)),cabeca=dict(r=(0,-10,0)),pe=dict(r=(-30,0,0)),pd=dict(r=(12,0,0)))),yaw=26,pitch=4,dist=40,caber=c)
def creeper(c):return render(montar(CREEPER,[(E+'creeper/creeper',None)],dict(cabeca=dict(r=(6,8,0)),fd=dict(r=(-35,0,0)),te=dict(r=(-35,0,0)),fe=dict(r=(35,0,0)),td=dict(r=(35,0,0)))),yaw=20,pitch=6,dist=60,caber=c)
def aranha(c):return render(montar(ARANHA,[(E+'spider/spider',None)],dict(cabeca=dict(r=(4,10,0)))),yaw=38,pitch=24,dist=70,caber=c)
def lobo(c):
    return render(montar(LOBO,[(E+'wolf/wolf_tame',None)],dict(fd=dict(r=(32,0,0)),fe=dict(r=(-32,0,0)),td=dict(r=(-28,0,0)),te=dict(r=(28,0,0)),rabo=dict(r=(110,0,0)),cabeca=dict(r=(0,-8,0)))),yaw=44,pitch=12,dist=50,caber=c)
def porco_ovelha(c):
    "os dois espiando por cima da borda"
    s=Image.new('RGBA',c);y=0
    a=render(montar(PORCO,[(E+'pig/pig',None)]),yaw=-52,pitch=8,dist=70,caber=(c[0]//2-10,900))
    b=render(montar(OVELHA,[(E+'sheep/sheep',None),(E+'sheep/sheep_fur',LA)]),yaw=52,pitch=8,dist=70,caber=(c[0]//2-10,900))
    return a,b
def flor(n,k):a=Image.open(TX+n+'.png').convert('RGBA');a=a.crop((0,0,a.width,a.width)).crop(a.getbbox());return a.resize((a.width*k,a.height*k),0)
if __name__=='__main__':
    T=dict(csb_faq_bee=A1,csb_faq_fox=raposa_dorme,csb_faq_horse=cavalo,csb_faq_parrot=papagaio,csb_faq_pig=porco,promo_axolotl=axolote,promo_bee=A2,promo_chicken=galinha,promo_creeper=creeper,promo_spider=aranha,promo_wolf=lobo,realms_faq_bee=A2,realms_faq_fox=raposa_corre,realms_faq_spider=aranha)
    q=sys.argv[1:]
    for n,f in T.items():
        if not q or n in q:por(n,f(cx(n)))
    if not q or 'promo_pig_sheep' in q:
        a,b=porco_ovelha((600,99));s=Image.new('RGBA',(600,99));s.alpha_composite(a.crop((0,0,a.width,99)),(0,0));s.alpha_composite(b.crop((0,0,b.width,99)),(600-b.width,0));s.save(SAI+'promo_pig_sheep.png')
    if not q or 'qr_code_bees' in q:
        s=Image.new('RGBA',(750,750))
        for f,c,p in((A3,(128,105),(4,215)),(A1,(205,210),(540,2)),(A4,(170,170),(570,455))):s.alpha_composite(f(c),p)
        for n,k,x in(('block/oxeye_daisy',12,14),('block/dandelion',9,118),('block/azure_bluet',7,290)):
            i=flor(n,k);s.alpha_composite(i,(x,750-i.height))
        s.save(SAI+'qr_code_bees.png')
