"""Prancha da entrega. uso: python3 previa.py <pasta da entrega> <saida.png>"""
import sys,os,json,random
from PIL import Image,ImageDraw,ImageFont
O=sys.argv[1]+'/';P=O+'para-a-base/';random.seed(7)
T=json.load(open(O+'juntar/textures/terrain_texture.json'))['texture_data']
def im(n):
    p=P+'textures/blocks/'+n;i=Image.open(p+('.png' if os.path.exists(p+'.png') else '.tga')).convert('RGBA')
    return i.crop((0,0,i.width,i.width)) if i.height>i.width else i
def sorteia(n):
    for v in T.values():
        for x in (v['textures'] if isinstance(v['textures'],list) else [v['textures']]):
            if isinstance(x,dict) and x.get('variations',[{}])[0].get('path')=='textures/blocks/'+n:
                l=x['variations'];return im(random.choices(l,[e.get('weight',1) for e in l])[0]['path'][16:])
    return im(n)
def tinge(k,t):
    if k!='bush':return t
    return Image.merge('RGBA',[t.getchannel(0).point(lambda v,q=q:min(255,int(v*q/150))) for q in(166,173,48)]+[t.getchannel(3)])
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
fo=lambda t:ImageFont.truetype(F,t) if os.path.exists(F) else ImageFont.load_default()
W=1500;S=64;cena=Image.new('RGBA',(W,S*7),(160,200,235,255))
leg=dict(g='grass_side_carried',d='dirt',s='stone',c='cobblestone',a='sand',b='stonebrick',l='bookshelf',p='planks_oak',o='log_oak',f='leaves_oak_carried',t='tallgrass_carried',r='flower_rose_blue',e='flower_paeonia',w='water_still',i='iron_ore',k='coal_ore',m='diamond_ore',x='prismarine_rough',y='prismarine_bricks',W='concrete_white',R='concrete_red',C='camera_front',h='chest_front',G='glass',u='bush',n='sandstone_normal',A='golden_dandelion',D='poplar_trapdoor')
L=['...fff.................','..fffff..bbbbbbb.......','..fffff..bGGbllb.......','...foff..bGGbllb....WRW','.tr.oeu.AbDCpphb.t..RWR','ggggggggggpppppggaaaxyx','sidsskdccsssmssdnaawwww']
leg['G']='glass'
for y,l in enumerate(L):
    for x,c in enumerate(l):
        if c!='.':
            t=tinge(leg[c],sorteia(leg[c])).resize((S,S),0);cena.paste(t,(x*S,y*S),t)
novos='Arbusto:bush|Dente-de-leão dourado:golden_dandelion|Flores silvestres:wildflowers|Folha de carv. pálido:pale_oak_leaves|Prateleira pálida:pale_oak_shelf|Alçapão de choupo:poplar_trapdoor|Rosa azul:flower_rose_blue|Peônia antiga:flower_paeonia|Câmera, frente:camera_front|Câmera, atrás:camera_back|Câmera, lado:camera_side|Câmera, topo:camera_top|Permitir:build_allow|Proibir:build_deny|Borda:border|Obsidiana brilhante:glowing_obsidian|Reator 1:reactor_core_stage_0|Reator 2:reactor_core_stage_1|Reator 3:reactor_core_stage_2|Cortador antigo:stonecutter_side|Rosto entalhado:chiseled_soulshale|Bloco de aviso:missing_tile|Bolhas:bubble_column_down_top_a|Sino:bell_side'.split('|')
c=8;s=132;cw=W//c;rows=-(-len(novos)//c);H=cena.height+110+rows*(s+44);b=Image.new('RGB',(W,H),(96,118,92));b.paste(cena,(0,50),cena);d=ImageDraw.Draw(b)
d.text((16,10),'Blocos da GM no Bedrock (montagem, ainda não é o jogo)',font=fo(24),fill='white');y0=cena.height+100
d.text((16,y0-40),'Desenhos novos',font=fo(24),fill='white')
for i,n in enumerate(novos):
    l,k=n.split(':');x,y=i%c*cw+(cw-s)//2,y0+i//c*(s+44);t=im(k)
    t=tinge(k,t)
    t=t.resize((s,s),0);b.paste(t,(x,y),t);f=fo(14);d.text((x+s/2,y+s+4),l,font=f,fill='white',anchor='ma')
b.save(sys.argv[2])
