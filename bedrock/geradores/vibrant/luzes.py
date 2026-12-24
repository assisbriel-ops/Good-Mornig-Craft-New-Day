"""Luzes da GM no Vibrant Visuals. uso: python3 luzes.py <pasta pacote/> <bedrock-samples> <saida> (depois de materiais.py)
Cor de cada luz = media dos pixels acesos da propria textura da GM. Sol e contraste: o original, amaciado."""
import sys,os,json,glob,re
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tga import ler
P,A,S=sys.argv[1:4]
def pega(r,k):
    for e in('.tga','.png'):
        if os.path.exists(r+k+e):return ler(r+k+e)
def cor(n):
    c=pega(P+'/textures/blocks/',n);m=pega(S+'/textures/blocks/',n+'_mers')[...,1]>0;x=(c[...,:3][m&(c[...,3]>8)]/255.)**2.2
    x=x.mean(0);x=(x/x.max())**(1/2.2);return '#%02X%02X%02X'%tuple(int(round(v*255)) for v in x)
def grava(f,j):
    f=S+'/'+f;os.makedirs(os.path.dirname(f),exist_ok=True);json.dump(j,open(f,'w'),indent=1)
Q,R,V,Z=cor('lantern'),cor('soul_lantern'),cor('redstone_torch_on'),cor('copper_lantern')
L={}
def por(c,t,*b):
    for x in b:L['minecraft:'+x]={'light_color':c,'light_type':t}
p,e='point_light','static_light'
por(Q,p,'torch','lantern','candle');por(R,p,'soul_torch','soul_lantern');por(V,p,'redstone_torch');por(Z,p,'copper_torch','copper_lantern')
por(cor('end_rod'),p,'end_rod');por(cor('sea_pickle'),p,'sea_pickle')
por(Q,e,'fire','campfire','lit_pumpkin','lit_furnace','lit_blast_furnace','lit_smoker');por(R,e,'soul_fire','soul_campfire')
por(cor('lava_still'),e,'lava','flowing_lava','magma');por(cor('glowstone'),e,'glowstone','respawn_anchor');por(cor('redstone_lamp_on'),e,'lit_redstone_lamp')
por(cor('shroomlight'),e,'shroomlight');por(cor('sea_lantern'),e,'sea_lantern');por(cor('copper_bulb_lit'),e,*[w+x+'copper_bulb' for w in('','waxed_') for x in('','exposed_','weathered_','oxidized_')])
for x in('ochre','pearlescent','verdant'):por(cor(x+'_froglight_side'),e,x+'_froglight')
B=json.loads(re.sub(r'//.*','',open(A+'/resource_pack/blocks.json',encoding='utf-8-sig').read()));fora=[x for x in L if x[10:] not in B and x!='minecraft:sea_lantern']  # la ele se chama seaLantern
if fora:print('fora do blocks.json, retirados:',fora);[L.pop(x) for x in fora]
grava('local_lighting/local_lighting.json',{'format_version':'1.21.120','minecraft:local_light_settings':L})
f=[0,0,226,0];grava('pbr/global.json',{'format_version':'1.21.40','minecraft:pbr_fallback_settings':{x:{'global_metalness_emissive_roughness_subsurface':f} for x in('blocks','actors','particles','items')}})
sol=pega(P+'/textures/environment/','sun');sol=sol[...,:3][(sol[...,3]>128)&(sol[...,:3].max(-1)>150)].mean(0)
def mac(c):
    if isinstance(c,str):c=[int(c[i:i+2],16) for i in(1,3,5)]
    if min(c[1:])>190:return c  # luz do meio do dia fica branca como no original
    return [int(round(.65*x+.35*y)) for x,y in zip(c,sol)]
lim=lambda t:json.loads(re.sub(r'//.*','',t));n=0
for a in sorted(glob.glob(A+'/resource_pack/lighting/*.json')):
    j=lim(open(a,encoding='utf-8-sig').read());s=j['minecraft:lighting_settings'];o=s.get('directional_lights',{}).get('orbital',{}).get('sun')
    if any(x in a for x in('nether','end_')) or not o or 'color' not in o:continue
    o['color']={k:mac(v) for k,v in o['color'].items()} if isinstance(o['color'],dict) else mac(o['color'])
    grava('lighting/'+os.path.basename(a),j);n+=1
for a in sorted(glob.glob(A+'/resource_pack/color_grading/*.json')):
    j=lim(open(a,encoding='utf-8-sig').read());c=j['minecraft:color_grading_settings']['color_grading']
    for z in c.values():
        if isinstance(z,dict) and 'contrast' in z:z['contrast']=[round(1+(v-1)*.4,3) if v>1 else v for v in z['contrast']]
    grava('color_grading/'+os.path.basename(a),j);n+=1
print('sol',sol.round(),n,'ajustes de luz;',{k[10:]:v['light_color'] for k,v in L.items()})
