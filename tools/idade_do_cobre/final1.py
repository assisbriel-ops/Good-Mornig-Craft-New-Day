# Finais: lanterna 1 com a luz da tocha de cobre, corrente 5 no cobre e no ferro, icone da corrente = GM. Uso: final1.py <repo> [salvar]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cl1; from cl1 import *; from estagios1 import VL,VC,VI,manchado,quatro
import shutil; from gm_tools import _f,_img
LUZ=de_hex(['#528DD7','#528DD7','#78ABE9','#95BEF0','#B2D1F7','#B2D1F7'])      # os 2 azuis da tocha e o caminho entre eles
LUZ_I=de_hex(['#528DD7','#6A9FE2','#84B2EC','#9BC2F1','#B2D1F7','#B2D1F7'])
def com(luz,f,*a):
    v=cl1.AZ.copy(); cl1.AZ[:]=luz
    try: return f(*a)
    finally: cl1.AZ[:]=v
VIC4=[(0,7),(0,8),(1,8),(3,10),(4,10),(4,11),(5,10),(5,11),(6,11),(9,4),(10,4),(10,5),(11,4),(11,5),(12,5),(13,8),(13,9),(14,7),(14,8),(15,7)]
LAN=com(LUZ,quatro,L1,VL); ILA=com(LUZ_I,quatro,I1,VI); COR=quatro(C5,VC); ICO=quatro(IC4,VIC4)
G4=de_hex(['#868686','#A6A6A6','#BABABA','#D9D9D9'])   # os 4 cinzas da corrente GM
t=C5[0]; M=~np.isnan(t); FE=np.zeros((16,16,4)); FE[M,3]=255; FE[M,:3]=G4[np.digitize(t[M]*9,[4.5,6.5,8.5])]
EST=['','exposed_','weathered_','oxidized_']
def salva():
    P=REPO_+'/proximas/1.21.9/assets/minecraft/textures/'; 
    for e,l,i,c,ic in zip(EST,LAN,ILA,COR,ICO):
        salvar(l,P+f'block/{e}copper_lantern.png'); shutil.copy(caminho('block/lantern')+'.mcmeta',P+f'block/{e}copper_lantern.png.mcmeta')
        salvar(i,P+f'item/{e}copper_lantern.png'); salvar(c,P+f'block/{e}copper_chain.png'); salvar(ic,P+f'item/{e}copper_chain.png')
    alt=REPO_+'/alternativos/assets/minecraft/textures/block/chain.png'; assert not os.path.exists(alt)
    shutil.copy(caminho('block/chain'),alt); salvar(FE,caminho('block/chain'))
    salvar(FE,P+'block/iron_chain.png'); shutil.copy(caminho('item/chain'),P+'item/iron_chain.png')   # nome novo na 1.21.9
def prancha():
    T=abrir(REPO_+'/proximas/1.21.9/assets/minecraft/textures/block/copper_torch.png'); a1=pinta(L1,'novo')[:16]; b1=LAN[0][:16]
    gm=GM; antiga=abrir(REPO_+'/alternativos/assets/minecraft/textures/block/chain.png') if os.path.exists(REPO_+'/alternativos/assets/minecraft/textures/block/chain.png') else B('chain')
    cs=[(cena_l(gm,antiga),abrir(caminho('item/chain')),'Ferro: antes',''),(cena_l(gm,FE),abrir(caminho('item/chain')),'Ferro: agora','')]
    cs+=[(cena_l(l,c),i,'Cobre '+q,ic) for q,l,c,i,ic in zip(('novo','exposto','desgastado','oxidado'),LAN,COR,ILA,ICO)]
    o=Image.new('RGB',(20+6*405,1190),(90,110,80)); d=ImageDraw.Draw(o)
    for k,(c,i,n,ic) in enumerate(cs):
        x=20+k*405; d.text((x,16),n,fill='white',font=_f(28)); o.paste(c,(x,66)); s=[i] if isinstance(ic,str) else [i,ic]
        for j,q in enumerate(s): o.paste(slot(q),(x+(141 if len(s)==1 else 80+120*j),724))
    d.text((20,868),'Luz: conferida com a tocha de cobre',fill='white',font=_f(28))
    corte=lambda a:_img(a).crop((0,0,6,9)).resize((168,252),0)
    for j,(n,im) in enumerate((('tocha de cobre',_img(T).crop((3,1,13,12)).resize((230,253),0)),('lanterna antes',corte(a1)),('lanterna agora',corte(b1)),('ícone antes',_img(pinta(I1,'novo')).resize((256,256),0)),('ícone agora',_img(ILA[0]).resize((256,256),0)))):
        x=20+j*330; d.text((x,908),n,fill=(235,235,220),font=_f(22)); o.paste(im,(x,924+16),im)
    o.crop((0,0,2450,1190)).save(OUT+'/final.png')
if __name__=='__main__':
    if len(sys.argv)>2: salva()
    prancha()
