"""Polimento de leitura das telas de celular (26/12): titulos, sinalizador, ejetor, funil, fabricador, ferraria.
Roda depois de abas.py; pode repetir (parte sempre dos PNG de origem guardados em polimento_base/).
uso: python3 polimento.py PACOTE ORIGINAIS"""
import sys,os,json,shutil
import numpy as np
from PIL import Image,ImageDraw
P=sys.argv[1].rstrip('/')+'/';B=sys.argv[2].rstrip('/')+'/'
T=P+'textures/ui/gm/celular/';BASE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'polimento_base/')
os.makedirs(BASE,exist_ok=True)
MARROM=(44,27,18)      # marrom escuro ja usado nos lugares e bordas (sinalizador da GM Java)
CLARO=(177,145,126)    # chao_papel, o couro claro dos paineis
def origem(n):
    if not os.path.exists(BASE+n+'.png'):shutil.copy(T+n+'.png',BASE+n+'.png')
    return np.array(Image.open(BASE+n+'.png').convert('RGBA')).astype(float)
def grava(n,a):Image.fromarray(np.clip(np.round(a),0,255).astype('uint8'),'RGBA').save(T+n+'.png')
def le(n):return json.load(open(P+'ui/'+n+'.json',encoding='utf-8'))
def sv(n,d):json.dump(d,open(P+'ui/'+n+'.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
cor=[round(c/255,3) for c in MARROM]

# 1. titulos e textos das telas em marrom escuro no lugar do cinza
g=le('_global_variables') if os.path.exists(P+'ui/_global_variables.json') else {}
g.update({'$title_text_color':cor,'$pocket_title_text_color':cor});sv('_global_variables',g)
d=le('loom_screen_pocket')
def troca(e):
    if isinstance(e,dict):
        if e.get('text')=='container.loom':e['color']=cor
        for v in e.values():troca(v)
    elif isinstance(e,list):
        for v in e:troca(v)
troca(d);sv('loom_screen_pocket',d)

# 2. sombra do pe dos paineis pela metade
a=origem('degrade');a[...,3]*=.5;grava('degrade',a)

# 3. sinalizador: caixas mais claras com filete, faixa clara por nivel, linha embaixo do titulo
c=np.zeros((8,8,4));c[...,:3]=CLARO;c[...,3]=170;c[1:-1,1:-1]=(*MARROM,88);grava('caixa',c)
f=np.zeros((8,8,4));f[...]=(*CLARO,95)
for y,x in((0,0),(0,7),(7,0),(7,7)):f[y,x,3]=0
grava('faixa',f);json.dump({'nineslice_size':2,'base_size':[8,8]},open(T+'faixa.json','w'))
img=lambda tam,pos,an='top_left':{'type':'image','texture':'textures/ui/gm/celular/faixa','size':tam,'offset':pos,'anchor_from':an,'anchor_to':an,'layer':1}
d=le('beacon_screen_pocket')
def poe(alvo,itens):
    d[alvo]={'modifications':[{'array_name':'controls','operation':'insert_front','value':itens}]}
poe('beacon_button_left_panel/panel/pyramids_and_buttons',[{f'gm_nivel{i+1}':img([89,24],[-4,26*i])} for i in range(3)])
poe('beacon_button_right_panel/panel/buttons_and_pyramid',[{f'gm_nivel{i+1}':img([74,24],[0,26*i],'top_middle')} for i in range(2)])
sv('beacon_screen_pocket',d)

# 4. ejetor e liberador: pedra clara do funil da GM no lugar do buraco preto
a=origem('ejetor');h,w=a.shape[:2];yy,xx=np.mgrid[:h,:w];r=np.hypot(yy-(h-1)/2,xx-(w-1)/2)
chapa=np.array(Image.open(T+'chao_metal.png').convert('RGB')).astype(float).mean(2);gr=np.tile(chapa,(h//chapa.shape[0]+1,w//chapa.shape[1]+1))[:h,:w];gr=gr/gr.mean()
disco=r<57.5
aro=(a[...,0]>150)
fora=~disco&~aro
a[fora,:3]*=1.55
tom=128-26*np.clip((r-47)/10,0,1)
for k in range(3):a[...,k]=np.where(disco&~aro,tom*(1+(gr-1)*.5),a[...,k])
grava('ejetor',a)

# 5. funil: a mesma pedra, clara
a=origem('funil');v=a[...,:3];a[...,:3]=np.where(v<130,v*1.45,v);grava('funil',a)

# 6. ferraria: madeira mais clara e lugares menos pretos
a=origem('chao_madeira');a[...,:3]*=1.22;grava('chao_madeira',a)
a=origem('lugar_escuro');a[...,3]*=.42;grava('lugar_escuro',a)
# 7. fabricador: miolo do lugar de saida no cinza do proprio quadro
b=P+'textures/ui/crafter_item_border.png'
if not os.path.exists(BASE+'crafter_item_border.png'):shutil.copy(b,BASE+'crafter_item_border.png')
a=np.array(Image.open(BASE+'crafter_item_border.png').convert('RGBA')).astype(float)
q=np.array(Image.open(T+'quadro_fabricador.png').convert('RGB'));m=(a[...,0]<60)&(a[...,3]>0);m[:2]=m[-2:]=False;m[:,:2]=m[:,-2:]=False
a[m,:3]=np.median(q[q.shape[0]//2-3:q.shape[0]//2+3,q.shape[1]//2-3:q.shape[1]//2+3].reshape(-1,3),0)*.8
Image.fromarray(a.astype('uint8'),'RGBA').save(b)
print('polimento ok')
