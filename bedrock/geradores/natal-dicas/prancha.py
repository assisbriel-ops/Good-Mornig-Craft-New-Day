from dicas import *
from PIL import ImageDraw,ImageFont
import gm_tools
S='/home/user/w/saida/textures/ui/'; D='/mnt/project-files/criacao-de-natal/bedrock-dicas/'
FT=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in f and 'Sans' in f and 'Mono' not in f and 'Oblique' not in f and 'Italic' not in f]
print(FT[:2]); F1=lambda t:ImageFont.truetype(FT[0],t)
V={'break-block':'Quebrar bloco','camera':'Olhar em volta','chat-open':'Conversar','crafting-table-place':'Pôr a bancada','crafting-table-use':'Usar a bancada','emote':'Acenar','fly-down':'Voar: descer','fly':'Voar','fly-up':'Voar: subir','hotbar':'Trocar de item','jump':'Pular','movement-ZQSD':'Andar (ZQSD)','movement':'Andar','open-inventory-creative':'Inventário criativo','open-inventory':'Fabricar','place-block':'Pôr bloco','sneak':'Agachar','stop-fly':'Parar de voar','stop-sneaking':'Botão de agachar','swim':'Nadar'}
nomes=sorted(DICAS); FUN=(45,34,32); CEL=(66,50,45); TX=(243,238,228)
lab=lambda n:V[n.rsplit('-',1)[0]]+(', toque' if n.endswith('touch') else '')
Q={'break-block':8,'camera':1,'chat-open':9,'crafting-table-place':10,'crafting-table-use':2,'emote':5,'fly-down':4,'fly':12,'fly-up':8,'hotbar':5,'jump':2,'movement-ZQSD':1,'movement':1,'open-inventory-creative':5,'place-block':8,'sneak':5,'stop-fly':1,'stop-sneaking':5,'swim':5}
def cel(d,x,y,w,h,n,t): d.rounded_rectangle((x,y,x+w,y+h),8,fill=CEL); d.text((x+8,y+5),str(n),fill=(240,176,90),font=F1(17)); d.text((x+34,y+7),t,fill=TX,font=F1(13))
tudo={n:folha(n) for n in nomes}
C=7;cw,chh=206,176
def quadro(k,t):
    n=nomes[k]; _,qs,du,w,x0=tudo[n]
    if t is None: q=Q.get(n.rsplit('-',1)[0],0)
    else:
        u=t%sum(du);q=0
        while u>=du[q]: u-=du[q];q+=1
    i=qs[q].crop((x0,0,w,64)); return i.resize((i.width*2,128),0)
L=(34+C-1)//C; W=C*(cw+8)+8
def dicas_(t):
    c=Image.new('RGB',(W,L*(chh+8)+8),FUN);d=ImageDraw.Draw(c)
    for k,n in enumerate(nomes):
        x,y=8+k%C*(cw+8),8+k//C*(chh+8); cel(d,x,y,cw,chh,k+1,lab(n)); i=quadro(k,t); c.paste(i,(x+(cw-i.width)//2,y+36),i)
    return c
A=[('gift_featured','Presente largo'),('gift_square','Presente'),('gift_glyph','Presentinho'),('promo_holiday_gift_long','Natal, largo'),('promo_holiday_gift_small','Natal'),('promo_gift_big','Presente grande'),('promo_gift_small_blue','Azul'),('promo_gift_small_green','Verde'),('promo_gift_small_pink','Rosa'),('promo_gift_small_yellow','Amarelo'),
('icons/icon_best','Melhores'),('icons/icon_blackfriday','Promoção'),('icons/icon_new','Novidades'),('icons/icon_trending','Em alta'),('icons/icon_trailer','Trailer'),('icons/icon_mashupbrush','Texturas'),('icons/icon_mashuphanger','Skins'),('icons/icon_mashupworld','Mundos'),('icons/icon_spring','Primavera'),('icons/icon_summer','Verão'),('icons/icon_fall','Outono'),('icons/icon_winter','Inverno'),('sidebar_icons/featured','Destaque'),('purtle','Tartaruga'),('large_fish_bevel','Peixe grande'),('small_fish_bevel','Peixe pequeno'),
('mine_chop_dig_animation','Carregando'),('hammersmashedits','Martelo'),('Wishlist_PDP_UI','Lista de desejos'),('csb_animated_banner_default','Faixa'),('csb_animated_banner_hover','Faixa acesa'),('marketplace_error_graphic_anim_tree','Erro: na sombra'),('marketplace_error_graphic_anim_water','Erro: na água'),('tnt_animated','Apagar conta'),('Scaffolding','Andaime'),('inventory_warning_xbox','Baú cheio'),('update_world_chunks','Atualizar mundo'),('world-preview-flat-fixed-pixels','Mundo plano'),('world_upgrade','Mundo mais fundo')]
assert len(A)==39
C2={'hammersmashedits':(280,0,420,109),'mine_chop_dig_animation':(120,0,130,10),'Wishlist_PDP_UI':(207,8,374,112),'csb_animated_banner_default':(0,0,198,32),'csb_animated_banner_hover':(0,0,198,32),'marketplace_error_graphic_anim_tree':(25,0,170,80),'marketplace_error_graphic_anim_water':(20,0,170,80),'tnt_animated':(60,0,367,320),'Scaffolding':(120,50,860,900),'world_upgrade':(31*130,0,4160,127)}
def avul():
    L1=4; H=L1*(chh+8)+2*(300+8)+8; c=Image.new('RGB',(W,H),FUN);d=ImageDraw.Draw(c); x=y=8
    P=[]; 
    for k,(n,t) in enumerate(A):
        if k<34-6: X,Y,w,h=8+k%C*(cw+8),8+k//C*(chh+8),cw,chh
        else:
            j=k-28; n1=5 if j<5 else 6; w=(W-8)//n1-8; X=8+(j if j<5 else j-5)*(w+8); Y=8+L1*(chh+8)+(0 if j<5 else 308); h=300
        cel(d,X,Y,w,h,k+35,t); i=px(S+n+'.png'); i=i.crop(C2[n]) if n in C2 else i
        r=min((w-12)/i.width,(h-42)/i.height); r=min(int(r),6) if r>=1 else r; i=i.resize((int(i.width*r),int(i.height*r)),0 if r>=1 else Image.LANCZOS)
        c.paste(i,(X+(w-i.width)//2,Y+32+(h-38-i.height)//2),i)
    return c
a,b=dicas_(None),avul(); p=Image.new('RGB',(W,a.height+b.height),FUN); p.paste(a,(0,0)); p.paste(b,(0,a.height)); p.save(D+'prancha.png'); p.save('/home/user/w/p.png')
fr=[dicas_(t) for t in range(0,6000,100)]; pal=fr[8].quantize(255); fr=[f.quantize(palette=pal,dither=0) for f in fr]
fr[0].save(D+'dicas-em-movimento.gif',save_all=True,append_images=fr[1:],duration=100,loop=0)
