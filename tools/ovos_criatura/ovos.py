# Ovos de criatura GM: desenho do ovo GM (spawn_egg + overlay) multiplicado pelas 2 cores do Vanilla.
import json,os
from PIL import Image,ImageDraw,ImageFont
R='/home/user/assisbriel-ops/good-mornig-craft-new-day/'; D='/mnt/project-files/ovos-criatura/'
CORES=json.load(open(D+'cores-vanilla-1.21.4.json'))   # cores que o próprio jogo usava
# bichos mais novos que a 1.21.4: cores tiradas dos pixels do ovo Vanilla de cada um
NOVOS={'happy_ghast':('1.21.6','#F0F0F0','#D8CCCC','Ghast feliz'),'copper_golem':('1.21.9','#E3826C','#904931','Golem de cobre'),
'nautilus':('1.21.11','#DB5A41','#E1D7CD','Náutilo'),'zombie_nautilus':('1.21.11','#D9DABF','#7C9E0D','Náutilo zumbi'),
'camel_husk':('1.21.11','#544937','#24201C','Camelo ressecado'),'parched':('1.21.11','#746E66','#DDC38E','Esqueleto ressecado'),
'sulfur_cube':('26.2','#ECF390','#D1AF8A','Cubo de enxofre'),'frostbite':('26.4','#7EA7A4','#265E78','Zumbi congelado')}
PT=dict(x.split(':') for x in '''allay:Allay|armadillo:Tatu|axolotl:Axolote|bat:Morcego|bee:Abelha|blaze:Blaze|bogged:Esq. do pântano|breeze:Breeze|camel:Camelo|cat:Gato|cave_spider:Aranha caverna|chicken:Galinha|cod:Bacalhau|cow:Vaca|creaking:Rangedor|creeper:Creeper|dolphin:Golfinho|donkey:Burro|drowned:Afogado|elder_guardian:Guardião-mestre|ender_dragon:Dragão|enderman:Enderman|endermite:Endermite|evoker:Invocador|fox:Raposa|frog:Sapo|ghast:Ghast|glow_squid:Lula brilhante|goat:Cabra|guardian:Guardião|hoglin:Hoglin|horse:Cavalo|husk:Zumbi do deserto|iron_golem:Golem de ferro|llama:Lhama|magma_cube:Cubo de magma|mooshroom:Vaca cogumelo|mule:Mula|ocelot:Jaguatirica|panda:Panda|parrot:Papagaio|phantom:Phantom|pig:Porco|piglin:Piglin|piglin_brute:Piglin bruto|pillager:Saqueador|polar_bear:Urso polar|pufferfish:Baiacu|rabbit:Coelho|ravager:Devastador|salmon:Salmão|sheep:Ovelha|shulker:Shulker|silverfish:Traça|skeleton:Esqueleto|skeleton_horse:Cavalo esqueleto|slime:Slime|sniffer:Sniffer|snow_golem:Golem de neve|spider:Aranha|squid:Lula|stray:Esq. da neve|strider:Strider|tadpole:Girino|trader_llama:Lhama mercador|tropical_fish:Peixe tropical|turtle:Tartaruga|vex:Vex|villager:Aldeão|vindicator:Vingador|wandering_trader:Mercador|warden:Warden|witch:Bruxa|wither:Wither|wither_skeleton:Esq. Wither|wolf:Lobo|zoglin:Zoglin|zombie:Zumbi|zombie_horse:Cavalo zumbi|zombie_villager:Aldeão zumbi|zombified_piglin:Piglin zumbi'''.split('|'))
assert set(PT)==set(CORES),set(PT)^set(CORES)
B=[Image.open(R+f'assets/minecraft/textures/item/spawn_egg{x}.png').convert('RGBA') for x in('','_overlay')]
def tinge(m,h):
    c=[int(h[i:i+2],16) for i in(1,3,5)]; o=m.copy(); p=o.load()
    for y in range(16):
        for x in range(16):
            q=p[x,y]; p[x,y]=tuple(round(q[i]*c[i]/255) for i in range(3))+(q[3],) if q[3] else (0,0,0,0)
    return o
def ovo(a,b): o=tinge(B[0],a); o.alpha_composite(tinge(B[1],b)); return o
OV={}
def grava(n,v,im):
    p=D+f'proximas/{v}/assets/minecraft/textures/item/'; os.makedirs(p,exist_ok=True); im.save(p+n+'_spawn_egg.png'); OV[n]=im
for n,(a,b) in CORES.items(): grava(n,'1.21.5',ovo(a,b))
for n,(v,a,b,_) in NOVOS.items(): grava(n,v,ovo(a,b))
F=lambda s,b=0:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
W,H=1560,1790; I=Image.new('RGBA',(W,H),(236,232,222,255)); d=ImageDraw.Draw(I); ink=(50,45,40)
def slot(x,y,s,im,e):
    d.rectangle((x,y,x+s-1,y+s-1),fill=(139,139,139)); d.line((x,y+s-1,x,y,x+s-1,y),fill=(70,70,70),width=2); d.line((x+s-1,y,x+s-1,y+s-1,x,y+s-1),fill=(245,245,245),width=2)
    k=16*e; I.alpha_composite(im.resize((k,k),0),(x+(s-k)//2,y+(s-k)//2))
d.text((40,24),'Bichos novos: à esquerda o ovo do Minecraft, à direita o nosso',font=F(26,1),fill=ink)
van=lambda n:Image.open(f'/tmp/jar/b/assets/minecraft/textures/item/{n}_spawn_egg.png').convert('RGBA')
for i,n in enumerate(['nautilus','zombie_nautilus','sulfur_cube','frostbite','happy_ghast','copper_golem','camel_husk','parched']):
    x=40+i%4*375; y=74+i//4*205
    slot(x,y+20,100,van(n),5); slot(x+110,y,148,OV[n],8); d.text((x,y+156),f'{i+1}  {NOVOS[n][3]}',font=F(20,1),fill=ink)
d.text((40,500),'Os outros 81, com as cores que o próprio jogo usava',font=F(26,1),fill=ink)
for i,n in enumerate(sorted(CORES,key=lambda k:PT[k].lower().replace('á','a'))):
    x=40+i%11*136; y=552+i//11*152
    slot(x+12,y,100,OV[n],5); d.text((x+62,y+106),str(i+9),font=F(15,1),fill=ink,anchor='ma'); d.text((x+62,y+125),PT[n],font=F(13),fill=ink,anchor='ma')
I.convert('RGB').save(D+'ovos-rodada1.png'); print(len(OV))
