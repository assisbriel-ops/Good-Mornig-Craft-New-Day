"""Telas do jogo no Bedrock (saco, livro, placas, chat, emotes, NPC, toque) com pixels da GM.
uso: python3 montar.py  -> escreve em para-a-base/ (precisa de /tmp/bedrock-samples, ver ferramentas/simular.py)"""
import json,os,random,math,glob
from PIL import Image,ImageDraw
R='/home/user/good-mornig-craft-new-day/';A=R+'assets/minecraft/textures/';N=R+'proximas/'
V='/tmp/bedrock-samples/resource_pack/textures/ui/'
S=os.path.dirname(os.path.abspath(__file__))+'/para-a-base/'
op=lambda p:Image.open(p).convert('RGBA')
def salvar(i,n,ns=None,pasta='textures/ui/'):
    q=S+pasta+n+'.png';os.makedirs(os.path.dirname(q),exist_ok=True);i.save(q)
    if ns is not None:json.dump({'nineslice_size':ns,'base_size':list(i.size)},open(q[:-3]+'json','w'))
def tela(n,d):
    os.makedirs(S+'ui',exist_ok=True);json.dump(d,open(S+'ui/'+n,'w'),indent=2)
lum=lambda p:.3*p[0]+.59*p[1]+.11*p[2]
SOMBRA=(61,42,33,110)          # sombra dos espacos do livro de receitas GM
NANQUIM=(61,42,33,255)         # a mesma, cheia
seta=op(A+'gui/sprites/recipe_book/page_forward.png')
tons=sorted({p for p in seta.get_flattened_data() if p[3]>200},key=lum);MADEIRA=tons[len(tons)//4]
rnd=random.Random(7)
def arredonda(i,r=2):
    corte={1:[(0,0)],2:[(0,0),(1,0),(0,1)],3:[(0,0),(1,0),(2,0),(0,1),(0,2),(1,1)]}[r];w,h=i.size
    for x,y in corte:
        for X in(x,w-1-x):
            for Y in(y,h-1-y):i.putpixel((X,Y),(0,0,0,0))
    return i

# ---------- saco ----------
o=Image.new('RGBA',(18,18));f=arredonda(Image.new('RGBA',(16,16),SOMBRA),2);o.paste(f,(1,1));salvar(o,'bundle_item_background',4)
plate=op(N+'1.21.2/assets/minecraft/textures/gui/sprites/tooltip/background.png');salvar(plate.crop(plate.getbbox()),'purpleBorder',10)
cores='white black gray light_gray light_blue blue cyan lime green pink purple magenta orange yellow red brown'.split()
B=N+'1.21.2/assets/minecraft/textures/item/'
for c in ['']+cores:
    j=c+'_bundle' if c else 'bundle';b='bundle_'+c if c else 'bundle'
    for s in('','_open_back','_open_front'):
        p=B+j+s+'.png';p=p if os.path.exists(p) else A+'item/'+j+s+'.png'
        if os.path.exists(p):salvar(op(p),b+s,pasta='textures/items/')
        else:print('falta',j+s)
br=op(N+'1.21.2/assets/minecraft/textures/gui/sprites/container/bundle/bundle_progressbar_fill.png').getpixel((40,10))
ch=op(N+'1.21.2/assets/minecraft/textures/gui/sprites/container/bundle/bundle_progressbar_full.png').getpixel((40,10))
json.dump({'namespace':'common','storage_bar':{'primary_color':[round(q/255,3) for q in br[:3]]+[1.0],'full_storage_color':[round(q/255,3) for q in ch[:3]]}},open(os.path.dirname(os.path.abspath(__file__))+'/juntar-em-ui_common.json','w'),indent=2)  # ui_common e da base: ela junta

# ---------- livro ----------
g=op(A+'gui/book.png');G='textures/ui/gm/livro_aberto/'
src=g.crop((20,1,166,180));w0,h0=src.size
argola=g.crop((18,15,27,21))
# tira as argolas da pagina (interpola as linhas de cima e de baixo)
ys=[y for y in range(4,h0-6) if min(src.getpixel((3,y))[:3])>190]
grupos=[]
for y in ys:
    if grupos and y-grupos[-1][-1]<=2:grupos[-1].append(y)
    else:grupos.append([y])
for q in grupos:
    a,b=q[0]-2,q[-1]+3
    for y in range(a,b+1):
        for x in range(0,8):
            src.putpixel((x,y),src.getpixel((x,(a-1-(y-a)%4) if y<(a+b)/2 else b+1+(b-y)%4)))
def estica(i,w,h,e,t,d,b):
    def m(q,n0,n1,a,c):
        if q<a:return q
        if q>=n1-c:return n0-(n1-q)
        return a+int((q-a)*(n0-a-c)/(n1-a-c))
    o=Image.new('RGBA',(w,h));X=[m(x,i.width,w,e,d) for x in range(w)];Y=[m(y,i.height,h,t,b) for y in range(h)]
    for y in range(h):
        for x in range(w):o.putpixel((x,y),i.getpixel((X[x],Y[y])))
    return o
dir_=estica(src,160,207,2,10,10,10)
aberto=Image.new('RGBA',(320,207));aberto.paste(dir_,(160,0));aberto.paste(dir_.transpose(0),(0,0))
g0=grupos[0];y0=g0[0]+1
arg=g.crop((18,y0,27,y0+(g0[-1]-g0[0])+2));meia=arg.width-2
def argolas(i,x,h,espelho=True):
    n=14
    for k in range(n):
        y=round(10+k*(h-25)/(n-1))
        i.alpha_composite(arg,(x-2,y))
        if espelho:i.alpha_composite(arg.transpose(0),(x+2-arg.width,y))
argolas(aberto,160,207);salvar(aberto,'gm/livro_aberto/paginas',20)
# capa: couro sorteado dos pixels da capa vermelha
couro=[g.getpixel((x,y)) for x in(162,163) for y in range(20,165)];M=sum(map(lum,couro))/len(couro)
couro=[p for p in couro if abs(lum(p)-M)<9]
def capa(w,h,arg_=True):
    i=Image.new('RGBA',(w,h));i.putdata([rnd.choice(couro) for _ in range(w*h)])
    d=lambda p,k:tuple(round(q*k) for q in p[:3])+(255,)
    for y in range(h):
        for x in range(w):
            k=1.06-.14*y/h
            if x==w-1 or y==h-1:k*=.72
            elif y==0:k*=1.12
            if arg_ and 10<=x<=11:k*=.84
            if arg_ and x<9:k*=.93
            i.putpixel((x,y),d(i.getpixel((x,y)),k))
    c=g.crop((157,1,166,9));c2=g.crop((157,172,166,180))   # cantoneiras do livro GM
    for q,yy in((c,0),(c2,h-8)):
        for y in range(8):
            for x in range(9):
                p=q.getpixel((x,y))
                if p[3]>200 and p[1]>90 and p[0]-p[1]<60 and (x+y>=8 if yy else x>=y):i.putpixel((w-9+x,yy+y),p)
    return i
c=capa(160,207)
for k in range(14):c.alpha_composite(arg,(0,round(10+k*182/13)))
salvar(c,'gm/livro_aberto/capa',20)
f=capa(225,231,False);pg=estica(g.crop((30,5,158,172)),201,207,1,1,1,1);f.paste(pg,(12,12));salvar(f,'gm/livro_aberto/moldura',20)
for n in('left','right'):
    s=op(A+f'gui/sprites/widget/page_{"backward" if n=="left" else "forward"}.png');sh=op(A+f'gui/sprites/widget/page_{"backward" if n=="left" else "forward"}_highlighted.png')
    for e,i in(('default',s),('hover',sh),('pressed',sh)):
        q=Image.new('RGBA',(24,24));q.alpha_composite(i,(0 if n=='left' else 1,6 if e!='pressed' else 7));salvar(q,f'book_page{n}_{e}')
def forma(p):  # silhueta do simbolo: tudo que nao e o fundo liso
    i=op(p);return [[i.getpixel((x,y))[3]>128 for x in range(i.width)] for y in range(i.height)],i.size
VERM=max(couro,key=lum)
for q in sorted(glob.glob(V+'book_*_default.png')):
    n=os.path.basename(q)[:-12]
    if n in('book_pageleft','book_pageright'):continue
    m,(w,h)=forma(q)
    for e in('default','hover','pressed'):
        if e!='default' and not os.path.exists(V+f'{n}_{e}.png'):continue
        i=Image.new('RGBA',(w,h)) if e=='default' else arredonda(Image.new('RGBA',(w,h),SOMBRA[:3]+(60,)),2)
        for y in range(h):
            for x in range(w):
                if m[y][x]:i.putpixel((x,y),{'default':MADEIRA,'hover':VERM,'pressed':NANQUIM}[e])
        salvar(i,f'{n}_{e}')
i=arredonda(Image.new('RGBA',(8,8),SOMBRA[:3]+(28,)),1);salvar(i,'book_texteditbox_hover',2)
some={'ignored':True};MARROM=[round(q/255,3) for q in tons[0][:3]]
tela('book_screen.json',{'namespace':'book','book_background':{'texture':G+'paginas'},'book_spine_image':some,
 'page_crease_left_image':some,'page_crease_right_image':some,'page_edge_left_image':some,'page_edge_right_image':some,
 'page_number_label':{'color':MARROM},'close_button_default':{'color':[1.0,1.0,1.0]},'cover_and_buttons_panel/cover_panel':{'$book_background_image':G+'capa'},'pick_panel':{'texture':G+'moldura'}})

# ---------- placas ----------
nomes={'oak':('sign','hanging_sign'),'dark_oak':('sign_darkoak','hanging_sign_darkoak')}
for m in('spruce','birch','jungle','acacia','crimson','warped'):nomes[m]=('sign_'+m,'hanging_sign_'+m)
for m in('bamboo','cherry','mangrove'):nomes[m]=(m+'_sign','hanging_sign_'+m)
for m,(a,b) in nomes.items():
    salvar(op(N+f'26.2/assets/minecraft/textures/gui/signs/{m}.png').crop((0,0,24,12)),a);salvar(op(A+f'gui/hanging_signs/{m}.png'),b)
def pinta(i,tabua,tronco=None):  # mesmo desenho da placa de betula, na escala de tons da madeira nova
    i=i.copy();P=[(x,y) for y in range(i.height) for x in range(i.width) if i.getpixel((x,y))[3]]
    def troca(pts,pal):
        pal=sorted(pal,key=lum);v=sorted({lum(i.getpixel(p)) for p in pts})
        for p in pts:
            k=v.index(lum(i.getpixel(p)))/max(1,len(v)-1);i.putpixel(p,pal[round(k*(len(pal)-1))])
    cinza=[p for p in P if max(i.getpixel(p)[:3])-min(i.getpixel(p)[:3])<9]
    barra=[p for p in P if tronco and p[1]<2 and p not in cinza]
    resto=[p for p in P if p not in cinza and p not in barra];md=sum(lum(i.getpixel(p)) for p in resto)/len(resto)
    prego=[p for p in resto if lum(i.getpixel(p))<md*.62];resto=[p for p in resto if p not in prego]
    esc=min(tabua,key=lum)
    for p in prego:i.putpixel(p,tuple(round(q*.55) for q in esc[:3])+(255,))
    troca(resto,tabua)
    if barra:troca(barra,tronco)
    return i
for m,v in(('pale_oak','1.21.4'),('poplar','26.3')):
    b=N+f'{v}/assets/minecraft/textures/block/{m}_';t=list(op(b+'planks.png').get_flattened_data());l=list(op(b+'log.png').crop((0,0,16,16)).get_flattened_data())
    salvar(pinta(op(N+'26.2/assets/minecraft/textures/gui/signs/oak.png').crop((0,0,24,12)),t),m+'_sign')
    salvar(pinta(op(A+'gui/hanging_signs/oak.png'),t,l),'hanging_sign_'+m)

# ---------- chat e NPC ----------
papel=op(A+'gui/sprites/toast/recipe.png').crop((36,4,156,28))   # papel liso do aviso de receita
def folha(w,h):
    o=Image.new('RGBA',(w,h))
    for y in range(h):
        for x in range(w):
            X=x%236;Y=y%46;o.putpixel((x,y),papel.getpixel((X if X<119 else 236-X,Y if Y<23 else 46-Y)))
    return o
def balao(w,h,r=2):
    o=Image.new('RGBA',(w,h));m=arredonda(Image.new('RGBA',(w-1,h-1),SOMBRA[:3]+(90,)),r);o.paste(m,(1,1));p=arredonda(folha(w-1,h-1),r);o.alpha_composite(p,(0,0));return o
pg=estica(g.crop((32,8,152,140)).transpose(Image.Transpose.ROTATE_90),221,96,1,1,1,1)   # papel do livro GM, deitado
o=balao(222,97,3)
for y in range(96):
    for x in range(221):
        if o.getpixel((x,y))[3]==255:o.putpixel((x,y),pg.getpixel((x,y)))
salvar(o,'dialog_bubble',6)
o=Image.new('RGBA',(16,18));p=folha(16,18)
for x in range(16):
    k=(x+1)*8//16
    for y in range(8-k,9+k):o.putpixel((x,min(17,y)),p.getpixel((x,y)))
    if 9+k<18:o.putpixel((x,9+k),SOMBRA[:3]+(90,))
salvar(o,'dialog_bubble_point')
# chat_send vem da frente dos icones
claro=max(papel.get_flattened_data(),key=lum);medio=tuple(round(q*.86) for q in claro[:3])+(255,)
for n,c in(('chat_keyboard',medio),('chat_keyboard_hover',NANQUIM)):
    i=op(V+n+'.png');i.putdata([c if q[3] else (0,0,0,0) for q in i.get_flattened_data()]);salvar(i,n)
def glifo(n,fundo,cor):
    v=op(V+n+'.png');bg=max(v.getcolors(9999))[1];i=arredonda(Image.new('RGBA',v.size,fundo),2) if fundo else Image.new('RGBA',v.size)
    for y in range(v.height):
        for x in range(v.width):
            if v.getpixel((x,y))!=bg and v.getpixel((x,y))[3]>200:i.putpixel((x,y),cor)
    salvar(i,n)
for a,e in(('minimize',('','Hover','Press')),('back_button_',('default','hover','pressed'))):
    for s,(fu,co) in zip(e,((None,NANQUIM),(SOMBRA,claro),(SOMBRA,NANQUIM))):glifo(a+s,fu,co)

# ---------- roda de emotes: circulos do seletor de modo de jogo + aro da barra de itens ----------
slot=op(A+'gui/sprites/gamemode_switcher/slot.png').getpixel((13,13));aro=op(A+'gui/sprites/hud/hotbar_selection.png')
bb=[(x,y) for y in range(aro.height) for x in range(aro.width) if aro.getpixel((x,y))[3]>250 and aro.getpixel((x,y))[0]-aro.getpixel((x,y))[2]>30]
cx=(min(p[0] for p in bb)+max(p[0] for p in bb)+1)/2;cy=(min(p[1] for p in bb)+max(p[1] for p in bb)+1)/2;rr=(max(p[0] for p in bb)-min(p[0] for p in bb)+1)/2-1
def cor_aro(a):
    x,y=cx+rr*math.cos(a),cy+rr*math.sin(a);return min(bb,key=lambda p:(p[0]+.5-x)**2+(p[1]+.5-y)**2)
C=71.5;pos=[(C,C-47),(C+47,C),(C,C+47),(C-47,C)]
def roda(sel=None):
    o=Image.new('RGBA',(143,143))
    for y in range(143):
        for x in range(143):
            for k,(a,b) in enumerate(pos+[(C,C)]):
                r=math.hypot(x+.5-a,y+.5-b)
                if r<=(21.8 if k<4 else 20.8):
                    if k==sel and 17<=r<=20.5:q=aro.getpixel(cor_aro(math.atan2(y+.5-b,x+.5-a)));m=1.08 if r<18 else(.86 if r>19.5 else 1);o.putpixel((x,y),tuple(min(255,round(v*m)) for v in q[:3])+(255,))
                    else:o.putpixel((x,y),slot)
    return o
salvar(roda(),'emote_wheel_updated_base')
for k in range(4):salvar(roda(k),f'emote_wheel_updated_select_{k}')

# ---------- botoes de toque: a madeira dos botoes GM ----------
W={'n':op(A+'gui/sprites/widget/button.png'),'p':op(A+'gui/sprites/widget/button_highlighted.png'),'d':op(A+'gui/sprites/widget/button_disabled.png')}
def tecla(k,x0):
    b=W[k];o=Image.new('RGBA',(22,22));Y=list(range(0,9))+[9,10,8,9]+list(range(11,20));Y=Y[:22]
    Y=[0,1,2,3,4,5,6,7,8,9,10,9,10,11,12,13,14,15,16,17,18,19]
    for y in range(22):
        for x in range(22):
            X=x if x<4 else(200-22+x if x>17 else x0+x);o.putpixel((x,y),b.getpixel((X,Y[y])))
    return o
T=[os.path.basename(q)[:-12] for q in glob.glob(V+'*_pressed.png')]
T=[t for t in T if t in('jump','sneak','sprint','flyingascend','flyingdescend','waterascend','waterdescend','mount','dismount','attack','interact','pick_block','box_exit','box_ride','horse_exit','horse_ride','shield')]
for k,t in enumerate(sorted(T)):
    v=op(V+t+'.png')   # o simbolo e o que e preto puro no miolo da tecla
    m=[(x,y) for y in range(3,18) for x in range(3,19) if v.getpixel((x,y))[3]>200 and max(v.getpixel((x,y))[:3])<20]
    for s,kk,c,dy in(('','n',claro,0),('_pressed','p',NANQUIM,1)):
        o=tecla(kk,20+k*7)
        if not s:
            for x,y in m:
                if (x+1,y+1) not in m and y+1<20:o.putpixel((x+1,y+1),tuple(round(q*.62) for q in o.getpixel((x+1,y+1))[:3])+(255,))
        for x,y in m:o.putpixel((x,y+dy),c)
        salvar(o,t+s)
    if t=='sprint':
        o=tecla('d',30);[o.putpixel((x,y),(claro[0],claro[1],claro[2],255)) for x,y in m]
        o.putalpha(o.getchannel('A').point(lambda q:q*150//255));salvar(o,'sprint_disable')
def disco(n,c):
    o=Image.new('RGBA',(n,n))
    for y in range(n):
        for x in range(n):
            r=math.hypot(x+.5-n/2,y+.5-n/2)
            if r<=n/2:o.putpixel((x,y),c(x,y,r))
    return o
salvar(disco(64,lambda x,y,r:slot),'joystick_frame')
b=W['n']
def bola(x,y,r):
    p=b.getpixel((60+x,3+int(y*13/32)));k=.7 if r>15 else(1.12 if r>13.6 and y<16 else(.86 if r>13.6 else 1));return tuple(min(255,round(q*k)) for q in p[:3])+(255,)
salvar(disco(32,bola),'joystick_knob')
