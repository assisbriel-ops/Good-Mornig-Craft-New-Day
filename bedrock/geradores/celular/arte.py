"""Pinta as pecas do celular a partir das telas do Java da GM. Toda cor vem de pixel da GM."""
import os,json,shutil
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from materiais import *
AQUI=os.path.dirname(os.path.abspath(__file__));PAC=os.path.dirname(AQUI)+'/pacote/textures/ui/';O=AQUI+'/para-a-base/textures/ui/';S=G+'gui/sprites/'
def sv(nome,i,nine=None):
    p=O+nome+'.png';os.makedirs(os.path.dirname(p),exist_ok=True);i.save(p)
    if nine is not None:json.dump({'nineslice_size':nine,'base_size':list(i.size)},open(p[:-3]+'json','w'))
    return i
C_=lambda n,b:im(C+n+'.png').crop(b)
def tinta(i,limpo=None,forca=1.0):
    """Tira o papel de tras de um desenho escuro: sobra so a tinta, com transparencia."""
    a=arr(i);L=a.mean(2);bg=np.median(np.concatenate([L[0],L[-1],L[:,0],L[:,-1]])) if limpo is None else limpo;mn=np.percentile(L,1);al=np.clip((bg*.93-L)/(bg*.93-mn),0,1)
    cor=a[L<=np.percentile(L,3)].mean(0);o=np.zeros((*L.shape,4));o[...,:3]=cor;o[...,3]=al*255*forca;o[...,3][o[...,3]<70*forca]=0
    return Image.fromarray(limpa(o).astype('uint8'),'RGBA')
def limpa(o,mn=9):
    """Apaga pingos soltos menores que mn pixels."""
    on=o[...,3]>0;v=np.zeros_like(on);H,W=on.shape
    for y0,x0 in zip(*np.where(on)):
        if v[y0,x0]:continue
        f=[(y0,x0)];v[y0,x0]=1;g=[]
        while f:
            y,x=f.pop();g.append((y,x))
            for a in(-1,0,1):
                for b in(-1,0,1):
                    p=(y+a,x+b)
                    if 0<=p[0]<H and 0<=p[1]<W and on[p] and not v[p]:v[p]=1;f.append(p)
        if len(g)<mn:
            for p in g:o[p][3]=0
    return o
def foto(i):
    """Tira o papel que ficou em volta da moldura branca da foto."""
    a=np.asarray(i).copy();br=a[...,:3].min(2)>205;H,W=br.shape;f=[(y,x) for y in range(H) for x in(0,W-1)]+[(y,x) for x in range(W) for y in(0,H-1)];v=set(f)
    while f:
        y,x=f.pop()
        if br[y,x]:continue
        a[y,x,3]=0
        for p in((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
            if 0<=p[0]<H and 0<=p[1]<W and p not in v:v.add(p);f.append(p)
    return Image.fromarray(a)
def apara(i):return i.crop(i.getbbox())
def centro(i,w,h,dx=0,dy=0):
    o=Image.new('RGBA',(w,h));o.alpha_composite(i,(max(0,(w-i.width)//2+dx),max(0,(h-i.height)//2+dy)));return o
def grao(cor,w,h,amp=4,seed=1):
    r=np.random.default_rng(seed).normal(0,amp,(h,w,1));return pil(np.array(cor[:3])[None,None]+r)
def redondo(w,h,r,ss=1):
    m=Image.new('L',(w,h),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),r,fill=255);return m

# ---------- materiais
chao=dict(papel=papel(),chapa=chapa(),fim=pedra_do_fim(),mapa=mapa(),madeira=madeira())
sh=arr(im(C+'shulker_box.png'))
def furo(b):  # cratera da caixa de shulker: razao de claridade contra a pedra em volta
    x0,y0,x1,y1=b;p=sh[y0:y1,x0:x1].mean(2);r=p/np.median(sh[72:82,20:150].mean(2));r[r>.95]=1;return r
f2=np.tile(chao['fim'],(2,1,1));fs=[furo(b) for b in((15,1,34,13),(55,0,64,7),(91,1,103,11),(140,2,153,14),(72,12,81,18),(112,12,120,18),(130,12,137,18))]
for k,(x,y) in zip((0,3,2,4,5,6,1,3,5,2),((14,16),(84,10),(46,48),(110,38),(70,30),(8,70),(28,88),(92,74),(58,84),(112,90))):
    r=fs[k][...,None];f2[y:y+r.shape[0],x:x+r.shape[1]]*=r
chao['fim']=f2
h=arr(im(C+'hopper.png'));rg=np.random.default_rng(3)
chao['metal']=np.stack([np.roll(h[14+rg.integers(4)][20:148],rg.integers(128),0) for _ in range(32)])
pg=arr(im(PAC+'gm/livro/pagina.png'));chao['pagina']=repete(pg[8:140,16:132],88,100,24,28,30)
cl=arr(im(C+'loom.png'));chao['pano']=np.tile(cl[34:62,62:116][:24,:48],(2,2,1))
for k,a in chao.items():sv('gm/celular/chao_'+k,pil(a))
# borda e degrade iguais aos do Java: so escurecem, servem em qualquer material
g54=arr(im(C+'generic_54.png')).mean(2);bx=[g54[30:110,x].mean()/g54[30:110,5:7].mean() for x in range(4)]
print('borda',np.round(bx,2))
m=np.zeros((16,16,4));
for q in range(4):
    al=255*(1-min(1,bx[q]));m[q:16-q,q:16-q]=(40,24,16,al)
m[4:12,4:12]=0
sv('gm/celular/borda',Image.fromarray(m.astype('uint8'),'RGBA'),4)
col=g54[8:216,2:4].mean(1);col=np.convolve(np.pad(col,15,'edge'),np.ones(31)/31,'valid');col=col/col.max();k=np.interp(np.linspace(0,1,64),np.linspace(0,1,len(col)),col);k=np.minimum.accumulate(k)
d=np.zeros((64,1,4));d[...,:3]=(40,24,16);d[...,3]=((1-k)*255*.9)[:,None];sv('gm/celular/degrade',Image.fromarray(d.astype('uint8'),'RGBA'))
print('degrade',np.round(k[::9],2))
# ---------- pecas comuns
base=Image.open(PAC+'dialog_background_opaque.png').convert('RGBA');sv('background_panel',base,4);sv('background_image',base,4)
esc=lambda al:(44,27,18,al)
def quadro(w,h,dentro,borda,n=1):
    i=Image.new('RGBA',(w,h),dentro);dr=ImageDraw.Draw(i)
    for q in range(n):dr.rectangle((q,q,w-1-q,h-1-q),outline=borda)
    return i
def cabecalho(w,h):
    i=Image.new('RGBA',(w,h),esc(34));dr=ImageDraw.Draw(i);dr.line((0,h-2,w,h-2),esc(110));dr.line((0,h-1,w,h-1),(255,240,224,60));return i
sv('header_bar',cabecalho(5,8),[1,1,1,3]);sv('header_bar_2',cabecalho(16,16),[1,1,1,3])
sv('panel_outline',quadro(4,4,(0,0,0,0),esc(120)),1);sv('dark_bg',quadro(3,3,esc(60),esc(90)),1);sv('item_cell',quadro(16,16,esc(48),esc(80)),1)
# setas: o > da bigorna e a seta do mapa
sinal=apara(tinta(C_('anvil',(106,43,125,66))));mais=apara(tinta(C_('anvil',(50,45,70,64))));print('sinal',sinal.size,mais.size)
claro=lambda i,c:Image.merge('RGBA',[Image.new('L',i.size,v) for v in c]+[i.split()[3]])
sv('arrow_icon',centro(sinal,24,16) if sinal.height<=16 else centro(sinal,24,sinal.height).crop((0,(sinal.height-16)//2,24,(sinal.height-16)//2+16)))
baixo=sinal.rotate(-90,expand=True);sv('gm/celular/seta',centro(sinal,22,18));sv('gm/celular/seta_baixo',centro(baixo,20,22));sv('gm/celular/mais',centro(mais,18,18))
sv('arrow_down_large',centro(baixo,15,22) if baixo.width<=15 else centro(baixo,baixo.width,22).crop(((baixo.width-15)//2,0,(baixo.width-15)//2+15,22)))
v=Image.new('RGBA',(11,9));dv=ImageDraw.Draw(v);tc=sinal.getpixel(max(((x,y) for x in range(sinal.width) for y in range(sinal.height)),key=lambda q:sinal.getpixel(q)[3]))[:3]
for x in range(5):
    for t in(0,1):v.putpixel((1+x if x<5 else 0,2+x-(1 if x==4 else 0)+t),(*tc,235));v.putpixel((9-x,2+x-(1 if x==4 else 0)+t),(*tc,235))
sv('arrow_down_small',v);sv('arrow_dark_right',im(S+'container/villager/trade_arrow.png').resize((16,13),0) if False else centro(sinal.crop((0,max(0,(sinal.height-13)//2),sinal.width,max(0,(sinal.height-13)//2)+13)),16,13))
er=apara(im(S+'container/anvil/error.png'));sv('gm/celular/erro',centro(er,22,18) if er.width<=22 and er.height<=18 else er);print('erro',er.size)
bt=im(S+'widget/button.png');
def botao(n):
    w=im(S+f'widget/{n}.png');i=Image.new('RGBA',(64,20));i.paste(w.crop((0,0,32,20)),(0,0));i.paste(w.crop((168,0,200,20)),(32,0));return i
sv('pocket_button_default',botao('button'),4);sv('pocket_button_hover',botao('button_highlighted'),4);sv('pocket_button_pressed',botao('button_disabled'),4)
# lugares: redondo (barra), furo da shulker, papel branco do fabricador, chapa
def lugar(w,r,al,cor=(44,27,18)):
    i=Image.new('RGBA',(w,w));k=redondo(w-2,w-2,r).point(lambda q:q*al//255);i.paste(Image.new('RGBA',(w-2,w-2),(*cor,255)),(1,1),k);return i
sv('gm/celular/lugar_redondo',lugar(28,13,132));sv('gm/celular/lugar_redondo_grande',lugar(32,15,132));sv('gm/celular/lugar_escuro',lugar(28,3,165,(24,12,6)))
hc=sh[24:28,60:64].mean((0,1));hs=sh[19:21,58:66].mean((0,1));i=Image.new('RGBA',(28,28));dr=ImageDraw.Draw(i);dr.ellipse((1,1,26,26),fill=(*[int(q) for q in hs],255));dr.ellipse((1,4,26,26),fill=(*[int(q) for q in hc],255))
a=np.asarray(i).astype(float).copy();a[...,:3]+=np.random.default_rng(5).normal(0,2.5,(28,28,1));sv('gm/celular/lugar_furo',Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA'))
br=arr(C_('crafter',(24,16,40,32))).mean((0,1));ln=arr(C_('crafter',(43,30,44,33))).mean((0,1))
def folhinha(cor,l):
    i=grao(cor,28,28,2);ImageDraw.Draw(i).rectangle((0,0,27,27),outline=(*[int(q) for q in l],255));return i
dz=arr(im(S+'container/crafter/disabled_slot.png').crop((5,5,13,13))).mean((0,1));lin=(br*.74)
sv('slot_enabled_pocket',folhinha(br,lin));sv('slot_disabled_pocket',folhinha(dz,lin));sv('slot_enabled_hover_pocket',folhinha(np.minimum(255,br*1.04),(255,255,255)))
sv('crafter_item_border',C_('crafter',(129,30,155,56)))
# folha branca com sombra (bancada, fabricador) e moldura escura do fabricador
def folha(cor,borda=None):
    i=Image.new('RGBA',(32,32));s=Image.new('RGBA',(32,32));ImageDraw.Draw(s).rounded_rectangle((3,4,29,30),2,fill=esc(120));i.alpha_composite(s.filter(ImageFilter.GaussianBlur(1.2)));dr=ImageDraw.Draw(i)
    if borda:dr.rounded_rectangle((1,1,29,29),3,fill=(*borda,255));dr.rectangle((3,3,27,27),fill=(*cor,255))
    else:dr.rectangle((1,1,29,28),fill=(*cor,255))
    return i
pp=[int(q) for q in arr(C_('crafting_table',(48,4,62,14))).mean((0,1))];mo=[int(q) for q in arr(C_('crafter',(20,30,21,60))).mean((0,1))];print('folha',pp,mo)
sv('gm/celular/folha',folha(pp),6);sv('gm/celular/quadro_fabricador',folha([int(q) for q in br],mo),6)
# caixa rebaixada (farol, trocas, encantamento)
sv('gm/celular/caixa',(lambda i:(i.putalpha(i.split()[3]),i)[1])(quadro(8,8,esc(120),esc(150))),2)
# ---------- cores que ficam cinza no original
sv('icon_expand',(lambda i:i)(claro(Image.open('/tmp/bedrock-samples/resource_pack/textures/ui/icon_expand.png').convert('RGBA'),tc)) if False else (lambda i,dr:([dr.line(l,(*tc,255)) for l in((0,0,3,0),(0,0,0,3),(1,1,3,3),(11,0,8,0),(11,0,11,3),(10,1,8,3),(0,11,3,11),(0,11,0,8),(1,10,3,8),(11,11,8,11),(11,11,11,8),(10,10,8,8))],i)[1])(*(lambda i:(i,ImageDraw.Draw(i)))(Image.new('RGBA',(12,12)))))
sv('icon_armor',centro(im('item/iron_chestplate').crop((0,0,16,16)),17,17))
e=im('item/emerald').crop((0,0,16,16));i=Image.new('RGBA',(18,17));i.alpha_composite(e,(1,0));sv('trade_icon',i)
sv('lapis',im('item/empty_slot_lapis_lazuli').crop((0,0,16,16)));sv('gm/celular/lingote',im('item/empty_slot_ingot').crop((0,0,16,16)))
q=Image.new('RGBA',(15,15))
# ---------- pocoes: canos em linha cinza, termometro, bolhas
bs=arr(im(C+'brewing_stand.png'));cano=[int(q) for q in bs[36:44,86:93].reshape(-1,3)[np.argmax(np.ptp(bs[36:44,86:93].reshape(-1,3),1)*-1)]];print('cano',cano)
def linha(w,h,ps):
    i=Image.new('RGBA',(w,h));dr=ImageDraw.Draw(i)
    for p in ps:dr.line(p,(*cano,255),2)
    return i
sv('gm/celular/canos',linha(68,32,[[(28,0),(28,26),(26,27),(0,27)],[(34,0),(34,31)],[(40,0),(40,26),(42,27),(67,27)]]))
sv('gm/celular/cano_po',linha(26,16,[[(16,0),(16,12),(17,13),(25,13)]]))
bf=im(S+'container/brewing_stand/bubbles.png');sv('bubbles_full_pocket',centro(bf,12,30));sv('bubbles_empty_pocket',claro(centro(bf,12,30),cano).copy())
i=Image.open(O+'bubbles_empty_pocket.png');i.putalpha(i.split()[3].point(lambda q:q*70//255));sv('bubbles_empty_pocket',i)
bp=im(S+'container/brewing_stand/brew_progress.png');print('termometro',bp.size)
i=Image.new('RGBA',(9,42));i.paste(bp.crop((0,0,9,10)),(0,0))
for y in range(14):i.paste(bp.crop((0,6+y%4,9,7+y%4)),(0,10+y))
i.paste(bp.crop((0,10,9,28)),(0,24));sv('brewing_arrow_large_full',i)
al=i.split()[3];r=claro(i,cano);r.putalpha(al.point(lambda q:q*110//255));sv('brewing_arrow_large_empty',r)
g=apara(tinta(C_('brewing_stand',(83,60,93,75)),limpo=70)) if False else None
bt_=arr(C_('brewing_stand',(80,58,97,76)));L=bt_.mean(2);k=np.zeros((18,17,4));k[...,:3]=bt_[L<L.min()+4].mean(0);k[...,3]=np.clip((np.median(L[4:14,4:13])-L)*9,0,255);yy,xx=np.mgrid[:18,:17];k[...,3][(xx-8)**2+(yy-8.5)**2>49]=0;k[...,3][k[...,3]<60]=0
gar=apara(Image.fromarray(k.astype('uint8'),'RGBA'));print('garrafa',gar.size);sv('gm/celular/garrafa',gar)
fl=im(S+'container/brewing_stand/fuel_length.png');sv('gm/celular/po',fl);print('po',fl.size)
sv('gm/celular/po_vazio',Image.new('RGBA',(4,4),(*cano,120)))
# ---------- farol: piramides soltas do fundo
bc=arr(im(C+'beacon.png'))
for n,(x,y) in enumerate(((13,21),(13,46),(13,71),(153,21)),1):
    p=bc[y:y+22,x:x+21];bg=np.median(bc[y:y+22,x+24:x+30],(0,1));dd=np.abs(p-bg).sum(2);sat=np.ptp(p,2);k=np.zeros((22,21,4));k[...,:3]=p
    on=(dd>75);k[...,3]=on*255;sv(f'gm/celular/piramide_{n}',centro(apara(Image.fromarray(limpa(k).astype('uint8'),'RGBA')),19,20))
so=np.asarray(tinta(C_('beacon',(12,115,36,130))));sv('gm/celular/sombra',centro(apara(Image.fromarray(so)),22,8));print('sombra',apara(Image.fromarray(so)).size)
i=Image.new('RGBA',(104,18));z=Image.open(O+'gm/celular/sombra.png')
for x in(-3,19,41,63,85):
    w=z if x>=0 else z.crop((-x,0,z.width,z.height));i.alpha_composite(w.crop((0,0,min(w.width,104-max(x,0)),w.height)),(max(x,0),10))
sv('gm/celular/sombras',i);sv('beacon_item_seperator_pocket',Image.new('RGBA',(5,18)))
# ---------- encantamento
for n in('enchantment_slot','enchantment_slot_disabled','enchantment_slot_highlighted'):sv('gm/celular/'+n,im(S+f'container/enchanting_table/{n}.png'),[3,3,3,3])
# ---------- bigorna e ferraria: o martelo
a=arr(C_('anvil',(16,6,51,41)));sat=np.ptp(a,2);on=(sat<16);k=np.zeros((*sat.shape,4));k[...,:3]=a;k[...,3]=on*255
mt=Image.fromarray(k.astype('uint8'),'RGBA');s=Image.new('RGBA',mt.size);s.paste(Image.new('RGBA',mt.size,esc(255)),(2,2),mt.split()[3].crop((0,0,mt.width-2,mt.height-2)).point(lambda q:q*90//255) if False else None) if False else None
sb=Image.new('L',mt.size);sb.paste(mt.split()[3],(1,2));sb=sb.filter(ImageFilter.GaussianBlur(1.2)).point(lambda q:q*110//255);s=Image.new('RGBA',mt.size,esc(0));s.putalpha(sb);s.alpha_composite(mt);sv('gm/celular/martelo',s)
sv('gm/celular/bancada_aco',C_('smithing',(60,3,124,28)));
# ---------- rebolo: roda e postes, esticados sem borrar (linhas repetidas)
gz=C_('grindstone',(33,14,81,69));print('rebolo',gz.size)
a=arr(im(C+'grindstone.png'));roda=[a[20:60,42:46].mean((0,1)),a[20:60,48:49].mean((0,1))];w=grao(roda[0],40,80,3,9);b2=[int(q) for q in a[15:17,46:70].mean((0,1))];ImageDraw.Draw(w).rectangle((0,0,39,79),outline=(*b2,255));
i=Image.new('RGBA',(56,96));post=C_('grindstone',(33,25,41,69));p2=C_('grindstone',(73,25,81,69))
for x,p in((0,post),(48,p2)):
    c=Image.new('RGBA',(8,82))
    for y in range(82):c.paste(p.crop((0,y%22,8,y%22+1)) if y<44 else p.crop((0,24+y%19,8,25+y%19)),(0,y))
    i.paste(c,(x,14))
i.paste(w,(8,0));sv('gm/celular/rebolo',i)
# ---------- ejetor: pedra, disco e aro; funil
dp=arr(im(C+'dispenser.png'));cz=dp[6:12,54:70].mean((0,1));esq=dp[36:40,70:73].mean((0,1));aro=dp[42:44,53:57].mean((0,1));print('ejetor',cz.round(),esq.round(),aro.round())
W=132;i=Image.new('RGBA',(W,W));p=np.tile(chao['metal'],(5,2,1))[:W,:W];p=p/p.mean((0,1))*cz;pd=pil(p);dr=ImageDraw.Draw(pd)
for q in range(0,W,33):dr.line((0,q,W,q),(*[int(v*.8) for v in cz],255))
s4=4;d_=Image.new('RGBA',(W*s4,W*s4));e_=ImageDraw.Draw(d_)
c0=W*s4/2
def cir(r,c):e_.ellipse((c0-r*s4,c0-r*s4,c0+r*s4,c0+r*s4),fill=(*[int(v) for v in c],255))
e_.rectangle((0,c0-3*s4,W*s4,c0+2*s4),fill=(*[int(v) for v in aro],255));cir(62,aro);cir(58,esq*.9);d_=d_.resize((W,W),Image.BOX)
al=d_.split()[3].point(lambda q:255 if q>127 else 0);d_.putalpha(al);pd.alpha_composite(d_);dr.rectangle((0,0,W-1,W-1),outline=(*[int(v*.7) for v in cz],255));sv('gm/celular/ejetor',pd)
W,H=152,54;i=Image.new('RGBA',(W,H));cl_=arr(im(C+'hopper.png'))[2:10,20:148];rg=np.random.default_rng(4)
t=pil(np.stack([np.resize(cl_[rg.integers(1,7)],(W,3)) for _ in range(9)]));m2=pil(np.tile(chao['metal'],(2,2,1))[:50,:W])
i.paste(t,(0,0));i.paste(m2.crop((0,0,W,33)),(0,9));i.paste(m2.crop((0,0,W-28,12)),(14,42));sv('gm/celular/funil',i)
# ---------- tear: madeira com fios; pano com fita vermelha
lo=im(C+'loom.png');fio=lo.crop((117,12,117+45,40)).crop((3,0,43,27));a=np.tile(arr(fio),(2,4,1));sv('gm/celular/chao_fios',pil(repete(arr(lo.crop((119,16,164,48))),36,24,6,5)))
pano=lo.crop((8,6,58,76));k=arr(pano);print('pano',pano.size)
sv('gm/celular/pano',pil(np.concatenate([k[8:17],k[56:69]])),[3,9,3,6])
# ---------- retratos: foto da floresta (jogador) e da cerca (montaria), 2x
ft=C_('inventory',(25,4,77,82));sv('gm/celular/foto_jogador',foto(ft));fc=C_('horse',(24,14,81,71));sv('gm/celular/foto_montaria',foto(fc))
sv('gm/celular/vazio',Image.new('RGBA',(4,4)))
z=Image.open(O+'gm/celular/seta.png');sv('gm/celular/seta_clara',claro(z,[int(q) for q in arr(im(C+'smithing.png'))[10:20,80:120].mean((0,1))]))
fc=arr(C_('crafter',(84,40,120,45)));print('fio',fc.shape);w=fc.mean(1);on=np.abs(w-w[0]).sum(1)>40;sv('gm/celular/fio',pil(w[on][None] if on.any() else w[None]))

# ---------- linhas de troca do aldeao: a tabua do pacote, em nove partes
for a,b in(('linha','linha_button'),('linha_on','linha_button_highlighted'),('linha_off','linha_button_disabled')):sv('gm/celular/'+a,im(os.path.abspath('../pacote/textures/ui/gm/aldeao/'+b+'.png')),[5,5,5,5])

# ---------- setinhas da troca: a forma do jogo na tinta das setas da GM
_s=np.asarray(Image.open(O+'gm/celular/seta.png').convert('RGBA'));_t=tuple(int(v) for v in np.median(_s[_s[...,3]>200][:,:3],axis=0))
for a,q in(('left',[7,0,1,0]),('right',[1,0,7,0])):
    f=Image.new('RGBA',(16,13));d=ImageDraw.Draw(f)
    for k in range(7):d.line([(k,6-k),(k,6+k)],fill=_t+(255,))
    d.rectangle([7,5,15,7],fill=_t+(255,))
    sv('arrow_dark_'+a+'_stretch',f if a=='left' else f.transpose(0),q)
