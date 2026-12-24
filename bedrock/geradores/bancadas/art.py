import os,glob
from PIL import Image
R='/home/user/good-mornig-craft-new-day/';G=R+'assets/minecraft/textures/gui/';IT=R+'assets/minecraft/textures/item/'
O='/mnt/project-files/interface-bedrock/pacote/textures/ui/gm/'
op=lambda p:Image.open(p).convert('RGBA')
def sv(i,p):
    os.makedirs(os.path.dirname(O+p),exist_ok=True);i.save(O+p)
bg=lambda n:op(G+f'container/{n}.png').crop((0,0,176,166))
sp=lambda n:op(G+f'sprites/container/{n}.png')
for j,b in dict(inventory='inventario',crafting_table='bancada',loom='tear',stonecutter='cortador',smithing='ferraria',grindstone='rebolo').items():sv(bg(j),b+'/fundo.png')
sv(Image.new('RGBA',(4,4)),'inventario/vazio.png')
for p,q in dict(helmet='elmo',chestplate='peitoral',leggings='calca',boots='botas',shield='escudo').items():sv(op(IT+f'empty_armor_slot_{p}.png'),f'inventario/{q}.png')
for a,b in dict(banner_slot='estandarte',dye_slot='tinta',pattern_slot='molde',pattern='opcao',pattern_highlighted='opcao_mouse',pattern_selected='opcao_escolhida',scroller='rolagem').items():sv(sp('loom/'+a),f'tear/{b}.png')
for a,b in dict(recipe='opcao',recipe_highlighted='opcao_mouse',recipe_selected='opcao_escolhida',scroller='rolagem').items():sv(sp('stonecutter/'+a),f'cortador/{b}.png')
sv(sp('grindstone/error'),'rebolo/erro.png');sv(sp('smithing/error'),'ferraria/erro.png')
def tira(ps,n):
    o=Image.new('RGBA',(16*len(ps),16))
    for k,p in enumerate(ps):
        i=op(p) if p else None
        if i:o.paste(i.crop((0,0,16,16)),(16*k,0))
    sv(o,'ferraria/'+n+'.png')
E_=lambda n:IT+f'empty_slot_{n}.png';A=lambda n:IT+f'empty_armor_slot_{n}.png'
def prox(pat):
    r=sorted(glob.glob(R+'proximas/**/'+pat,recursive=True))
    if not r:print('FALTA',pat)
    return r[0] if r else None
tira([E_('smithing_template_armor_trim'),E_('smithing_template_netherite_upgrade')],'moldes')
arm=['helmet','chestplate','leggings','boots'];tira([A(x) for x in arm],'armaduras')
ls=[A('helmet'),E_('sword'),A('chestplate'),E_('pickaxe'),A('leggings'),E_('axe'),A('boots'),E_('hoe'),prox('*spear.png') and (prox('*/spear.png') or prox('empty_slot_spear.png')),E_('shovel'),prox('*/horse_armor.png') if glob.glob(R+'proximas/**/horse_armor.png',recursive=True) else None,prox('*/nautilus_armor.png') if glob.glob(R+'proximas/**/nautilus_armor.png',recursive=True) else None]
print([bool(x) for x in ls])
tira(ls,'pecas')
tira([E_(x) for x in('ingot','redstone_dust','lapis_lazuli','amethyst_shard','diamond','emerald','quartz')],'materiais')
sv(op(E_('ingot')),'ferraria/lingote.png')
# cartografia: painel 24 px mais alto, para caber o nome do mapa
m=bg('cartography_table');P=m.load();H=24
faixa=m.crop((0,13,176,13+H));F=faixa.load();lim=lambda x,y:P[x,13+y]
for y in range(H):
    for x in range(12,34):F[x,y]=lim(x+30 if x+30<73 else 72,y)
    for x in range(72,130):
        a=lim(max(34,144-x),y) if x<110 else None;b=lim(min(168,258-x),y) if x>94 else None
        if a and b:
            t=(x-94)/16;F[x,y]=tuple(round(p*(1-t)+q*t) for p,q in zip(a,b))
        else:F[x,y]=a or b
for y in range(H-6,H):
    t=(y-(H-7))/7
    for x in range(12,164):F[x,y]=tuple(round(p*(1-t)+q*t) for p,q in zip(F[x,y],P[x,y-(H-6)+7]))
o=Image.new('RGBA',(176,166+H));o.paste(m.crop((0,0,176,13)),(0,0));o.paste(faixa,(0,13));o.paste(m.crop((0,13,176,166)),(0,13+H))
# campo do nome: o mesmo escurecido dos espacos pintados (espaco / pergaminho ao lado)
q=o.load();med=lambda a,b,c,d:[sum(P[x,y][k] for x in range(a,c) for y in range(b,d))/((c-a)*(d-b)) for k in range(3)]
esc=[a/b for a,b in zip(med(17,17,29,28),med(36,17,48,28))]
X0,Y0,X1,Y1=82,10,163,24
for y in range(Y0,Y1):
    for x in range(X0,X1):
        if (x in(X0,X1-1)) and (y in(Y0,Y1-1)):continue
        p=q[x,y];q[x,y]=(*[round(p[k]*esc[k]) for k in range(3)],p[3])
sv(o,'cartografia/fundo.png')
mp=sp('cartography_table/map');dup=sp('cartography_table/duplicated_map')
sv(mp,'cartografia/mapa.png');sv(sp('cartography_table/scaled_map'),'cartografia/ampliar.png')
c=Image.new('RGBA',(66,66));c.alpha_composite(dup,(16,0));c.alpha_composite(dup,(0,0+0) if dup.height>=66 else (0,16));sv(c,'cartografia/copiar.png')
l=mp.copy();l.alpha_composite(sp('cartography_table/locked'),(51,47));sv(l,'cartografia/travar.png')
sv(Image.new('RGBA',(4,4)),'cartografia/vazio.png')
