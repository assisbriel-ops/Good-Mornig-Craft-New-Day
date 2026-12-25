# Carvalho palido final (25 sem losango) e prancha da colecao, lida dos arquivos salvos. Rodar na raiz do repo.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from prat9 import *; from prat1 import _f,_img
T='proximas/1.21.9/'+B_
salvar(filete('pale_oak'),T+'pale_oak_shelf.png');_img(abrir(T+'pale_oak_shelf.png')).save(OUT+'pale_oak-final.png')
N=[('oak','Carvalho'),('spruce','Pinheiro'),('birch','Bétula'),('jungle','Selva'),('acacia','Acácia'),('dark_oak','Carvalho escuro'),('mangrove','Mangue'),('cherry','Cerejeira'),('pale_oak','Carvalho pálido'),('bamboo','Bambu'),('crimson','Carmesim'),('warped','Distorcido'),('poplar','Choupo')]
P=Image.new('RGB',(1500,1330),(90,112,80));d=ImageDraw.Draw(P)
def desenha(m,itens,dx=0,parte='unpowered'):
    if m not in('bamboo','crimson'): return prat1.modelo(m,itens,dx,parte)
    els=prat1.modelo(m,itens,dx,parte)[3:]
    for x in json.load(open(f'proximas/1.21.9/assets/minecraft/models/block/{m}_shelf.json'))['elements']:
        x['from'][0]+=dx;x['to'][0]+=dx
        for g in x['faces'].values(): g['texture']=m if g['texture']=='#all' else 'extra'
        els.append(x)
    return els
def folhas(m):
    p=(P263 if m=='poplar' else T)+m;f={m:abrir(p+'_shelf.png'),'P'+m:tab(m)}
    if os.path.exists(p+'_shelf_extra.png'): f['extra']=abrir(p+'_shelf_extra.png')
    return prat1.busca(f)
t=folhas('pale_oak');d.text((20,14),'Carvalho pálido: filete corrido, sem o detalhe do centro',font=_f(26),fill='white')
P.paste(render(desenha('pale_oak',()),t,28,14,14,360,centro=(8,8,12)),(20,55))
w=parede('pale_oak',-16,32,-16,32);it=('apple','clock_00','bread')
P.paste(render(w+desenha('pale_oak',('book','','potion'),16)+desenha('pale_oak',it)+desenha('pale_oak',('','honey_bottle',''),-16),t,30,12,9,480,centro=(8,8,14)).crop((10,60,470,420)),(440,55))
P.paste(render(desenha('pale_oak',(),16,'left')+desenha('pale_oak',(),0,'center')+desenha('pale_oak',(),-16,'right'),t,-24,16,9.5,520,centro=(8,8,14)).crop((0,110,520,410)),(950,85))
d.text((20,440),'A coleção completa',font=_f(26),fill='#FFE08A')
for i,(m,n) in enumerate(N):
    X=20+i%5*295;Y=480+i//5*280;P.paste(render(desenha(m,it),folhas(m),24,12,11.5,270,centro=(8,8,12)),(X,Y));d.text((X+20,Y+2),n,font=_f(19),fill='white')
P.save(OUT+'colecao-final.png')
