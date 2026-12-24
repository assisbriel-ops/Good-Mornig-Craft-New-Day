"""Icones de menu GM para o Bedrock. Uso: python3 desenhar.py [repo]
Cores: rampas tiradas de pixels da GM (fonte ao lado). Letra no desenho = material; o sombreado sai sozinho."""
import os,sys,json,warnings;warnings.simplefilter("ignore")
from PIL import Image,ImageDraw
AQ=os.path.dirname(os.path.abspath(__file__));OUT=AQ+'/para-a-base/textures/ui/'
G=(sys.argv[1] if len(sys.argv)>1 else '/home/user/good-mornig-craft-new-day')+'/'
T=G+'assets/minecraft/textures/';X=G+'proximas/%s/assets/minecraft/textures/gui/sprites/'
V='/tmp/bedrock-samples/resource_pack/textures/ui/'
hx=lambda h:tuple(int(h[i:i+2],16) for i in (0,2,4))+(255,)
# luz, base, meio (direita), sombra (baixo)
M={k:[hx(c) for c in v.split()] for k,v in {
 '#':'F4EFE6 F4EFE6 DDD5C8 BDB3A5',   # creme dos icones de amigos
 'b':'A89D8E A89D8E 8E8374 766B5D',   # creme de tras (other_players)
 'R':'DE6E68 C44444 A33636 A33636',   # coracao de amigos
 'G':'5D8F2D 568725 497A1A 3D6812',   # server_list/ping_5
 'B':'6CA1E2 528DD7 417ECA 417ECA',   # server_list/pinging_5
 'Y':'F7D880 EBC25A EBC25A C89B3C',   # triangulo ambar
 'M':'EDEDED B8B8B8 9D9D9D 8D8D8D',   # widget/locked_button
 'K':'5D5D5D 3B3B3B 3B3B3B 3B3B3B',   # joaninha
 'T':'A7785C 8F654E 79553E 5C402E',   # madeira do botao
 'P':'A281E7 8260D6 6D49B6 562EA8',   # block/purple_wool
 'E':'FFF2DB FFF2DB F5E1CB DDC5AB',   # carta de amigos
 'C':'E8D188 EBBF3A EBA700 B58000',   # item/bell, item/gold_ingot
 'D':'EEFFFF BAF1FC 9DE0F1 81D2E4',   # item/diamond
 'V':'B8B647 A1A032 898535 898535',   # block/grass_block_side
 'N':'5C402E 4C381F 4C381F 4C381F',   # block/oak_planks
}.items()}
F={'o':hx('2C2020'),'w':hx('F4EFE6'),'v':hx('DDD5C8'),'u':hx('BDB3A5'),'r':hx('A33636'),'k':hx('6B4A1E'),'n':hx('4C381F'),
   's':(0,0,0,62),'e':hx('DDC5AB'),'m':hx('6D6D6D'),'y':hx('B58000'),'h':hx('EDEDED')}
def pinta(txt,cor=M):
    L=[l for l in txt.strip('\n').split('\n')];w=max(map(len,L));L=[l.ljust(w,'.') for l in L];h=len(L)
    g=lambda x,y:L[y][x] if 0<=x<w and 0<=y<h else '.'
    a=Image.new('RGBA',(w,h))
    for y in range(h):
        for x in range(w):
            c=g(x,y)
            if c in F:a.putpixel((x,y),F[c]);continue
            if c not in cor:continue
            up,dn,le,ri=g(x,y-1)==c,g(x,y+1)==c,g(x-1,y)==c,g(x+1,y)==c
            i=1
            if up and not dn:i=3
            elif le and not ri:i=2
            elif dn and not up or ri and not le and up:i=0
            a.putpixel((x,y),cor[c][i])
    return a
def chao(a):
    "sombra no chao, como nos icones de amigos"
    x0,y0,x1,y1=a.getbbox();b=Image.new('RGBA',(a.width,y1+1));b.paste(a,(0,0))
    xs=[x for x in range(a.width) if a.getpixel((x,y1-1))[3]>200]
    for x in range(min(xs)+0,max(xs)+1):b.putpixel((x,y1),F['s'])
    return b
def corta(a):return a.crop(a.getbbox())
def tela(a,w,h,dx=0,dy=0):
    a=corta(a)
    if a.width>w or a.height>h:raise SystemExit(f'nao cabe {a.size} em {(w,h)}')
    b=Image.new('RGBA',(w,h));b.paste(a,((w-a.width)//2+dx,(h-a.height)//2+dy));return b
def item(n):
    a=Image.open(T+n+'.png').convert('RGBA');return corta(a.crop((0,0,a.width,a.width)))
def pr(v,n):return corta(Image.open(X%v+n+'.png').convert('RGBA'))
def vezes(a,k):return a.resize((a.width*k,a.height*k),0)
def creme(a):
    "mesma peca so em creme, para o estado parado"
    b=a.copy();px=[p for p in a.getdata() if p[3]>200];ls=[sum(p[:3]) for p in px];lo,hi=min(ls),max(ls)
    R=[hx('766B5D'),hx('A89D8E'),hx('BDB3A5'),hx('DDD5C8'),hx('F4EFE6')]
    b.putdata([p if p[3]<200 else R[min(4,int(5*(sum(p[:3])-lo)/max(1,hi-lo)*.999))] for p in a.getdata()]);return b
def tom(a,k):
    b=a.copy();b.putdata([tuple(min(255,int(c*k)) for c in p[:3])+(p[3],) for p in a.getdata()]);return b
def reduz(a,w,h):return a.resize((w,h),Image.BOX)
feitos=[]
def salva(n,a,estica=True):
    v=Image.open(V+n+'.png').size
    assert a.size==v,(n,a.size,v)
    p=OUT+n+'.png';os.makedirs(os.path.dirname(p),exist_ok=True);a.save(p);feitos.append(n)
def tam(n):return Image.open(V+n+'.png').size
def poe(n,a,dx=0,dy=0):
    if corta(a).width>tam(n)[0] or corta(a).height>tam(n)[1]:print('NAO CABE',n,corta(a).size,tam(n));return
    salva(n,tela(a,*tam(n),dx,dy))

# ---------- avisos e topo
joaninha=Image.open(X%'26.2'+'pause_menu/bug.png').convert('RGBA')
poe('Feedback',vezes(corta(joaninha),2))
sino=item('item/bell');poe('icon_bell',sino)
def tocando():
    W=Image.new('RGBA',(448,16));base=tela(sino,16,16)
    ang=[0,0,0,0,0,6,14,20,22,16,4,-10,-18,-22,-14,2,12,18,14,4,-4,-6,-3,0,0,0,0,0]
    for i,g in enumerate(ang):
        q=Image.new('RGBA',(16,16))
        for y in range(16):
            d=round(g/22*(y-2)/12*2.4)
            for x in range(16):
                if 0<=x-d<16:q.putpixel((x,y),base.getpixel((x-d,y)))
        W.paste(q,(i*16,0))
    return W
salva('bell_ringing',tocando())
carta=pr('26.4','friends/send_request');poe('icon_mail',carta);poe('mail_icon',vezes(carta,3))
cartinha=pinta('''
EEEEEEEEEE
EeEEEEEEeE
EEeERREeEE
EEERRrREEE
EEEErrEEEE
EEEEEEEEEE
EEEEEEEEEE
''')
poe('Envelope',vezes(cartinha,2));poe('invite',cartinha);poe('invite_base',carta)
eng=pinta('''
.....MM.....
.MM.MMMM.MM.
.MMMMMMMMMM.
..MMMMMMMM..
.MMMM..MMMM.
MMMM....MMMM
MMMM....MMMM
.MMMM..MMMM.
..MMMMMMMM..
.MMMMMMMMMM.
.MM.MMMM.MM.
.....MM.....
''')
poe('icon_setting',eng);poe('gear',eng)
eng15=pinta('''
......MMM......
..MM.MMMMM.MM..
.MMMMMMMMMMMMM.
.MMMMMMMMMMMMM.
..MMMMMMMMMMM..
.MMMMM...MMMMM.
MMMMM.....MMMMM
MMMMM.....MMMMM
MMMMM.....MMMMM
.MMMMM...MMMMM.
..MMMMMMMMMMM..
.MMMMMMMMMMMMM.
.MMMMMMMMMMMMM.
..MM.MMMMM.MM..
......MMM......
''')
poe('settings_glyph_color_2x',vezes(eng15,3));poe('settings_glyph_2x',vezes(creme(eng15),3))
ajuste=pinta('''
...CC..........
NNNCCNNNNNNNNNN
NNNCCNNNNNNNNNN
...CC..........
...............
.........CC....
NNNNNNNNNCCNNNN
NNNNNNNNNCCNNNN
.........CC....
...............
.....CC........
NNNNNCCNNNNNNNN
NNNNNCCNNNNNNNN
.....CC........
'''.replace('N','#'))
poe('settings_pause_menu_icon',vezes(ajuste,2))
def placa(m,grande=True):
    furo='k' if m=='Y' else 'w'
    t='''
.mmmmmmmmmmm.
mmmmmmmmmmmmm
mmmmmmmmmmmmm
mmmmmfffmmmmm
mmmmmfffmmmmm
mmmmmfffmmmmm
mmmmmfffmmmmm
mmmmmfffmmmmm
mmmmmfffmmmmm
mmmmmfffmmmmm
mmmmmfffmmmmm
mmmmmfffmmmmm
mmmmmmmmmmmmm
mmmmmfffmmmmm
mmmmmfffmmmmm
mmmmmfffmmmmm
mmmmmmmmmmmmm
mmmmmmmmmmmmm
.mmmmmmmmmmm.
''' if grande else '''
.mmmmmmm.
mmmmmmmmm
mmmmfmmmm
mmmmfmmmm
mmmmfmmmm
mmmmfmmmm
mmmmfmmmm
mmmmmmmmm
mmmmfmmmm
mmmmmmmmm
.mmmmmmm.
'''
    return pinta(t.replace('m',m).replace('f',furo))
for n,m in (('Caution','Y'),('WarningGlyph','Y'),('ErrorGlyph','R'),('UpdateGlyph','B')):poe(n,placa(m))
for n,m in (('WarningGlyph_small','Y'),('ErrorGlyph_small','R'),('UpdateGlyph_small','B')):poe(n,placa(m,False))
for n,m in (('WarningGlyph_small_hover','Y'),('ErrorGlyph_small_hover','R')):poe(n,tom(placa(m,False),1.12))
poe('red_dot',pinta('''
..RRR..
.RRRRR.
RRRRRRR
RRRRRRR
RRRRRRR
.RRRRR.
..RRR..
'''))
lamp=pinta('''
....YYYYY....
..YYYYYYYYY..
.YYYYYYYYYYY.
.YYwwYYYYYYY.
YYYwYYYYYYYYY
YYYwYYYYYYYYY
YYYYYYYYYYYYY
YYYYkYYYkYYYY
.YYYYkYkYYYY.
.YYYYkYkYYYY.
..YYYkYkYYY..
...YYkYkYY...
....MMMMM....
....MMMMM....
....MMMMM....
.....MMM.....
''');poe('infobulb',lamp)
poe('infobulb_darkborder_small',pinta('''
..YYY..
.YwYYY.
YwYYYYY
YYYYYYY
.YYYYY.
..YYY..
..MMM..
...M...
'''))
poe('icon_new_item',pinta('''
....G....
....G....
...GGG...
.GGGGGGG.
GGGGGGGGG
.GGGGGGG.
...GGG...
....G....
....G....
'''))
# ---------- sinal
def sinal(n,m,w=7,alt=(2,3,5,7)):
    h=7;a=Image.new('RGBA',(7,7));vz=[hx('5C5C5C'),hx('4E4E4E')]
    # degraus colados, como o ping da GM
    for x in range(7):
        i=min(3,x*4//7);t=[2,4,5,7][i]
        for y in range(7-t,7):
            c=(M[m][1] if y<7-t+max(1,t//2) else M[m][3]) if i<n else (vz[0] if y<7-t+max(1,t//2) else vz[1])
            a.putpixel((x,y),c)
    return a
for n,q,m in (('Ping_Green',4,'G'),('Ping_Yellow',2,'Y'),('Ping_Red',1,'R')):
    a=sinal(q,m);salva(n,a);salva(n+'_Dark',a)
off=sinal(0,'R');d=ImageDraw.Draw(off)
for i in range(5):
    off.putpixel((i,i),M['R'][1]);off.putpixel((4-i,i),M['R'][1])
for n in ('Ping_Offline_Red','Ping_Offline_Red_Dark'):salva(n,off)
pc=lambda m:pinta('''
KKKKKK
KmmmmK
KmmmmK
KKKKKK
..KK..
'''.replace('m',m))
rede=pinta('''
....TTTTTT....
....TBBBBT....
....TBBBBT....
....TTTTTT....
......##......
..##########..
..#........#..
TTTTT....TTTTT
TBBBT....TBBBT
TBBBT....TBBBT
TTTTT....TTTTT
''')
poe('lan_icon',rede);poe('Local',rede)
serv=pinta('''
KKKKKK.........
KMMMMK..TTTTTT.
KKKKKK..TBBBBT.
KMMMMK###TGGGGT
KKKKKK#.TTTTTT.
KMMGMK#........
KKKKKK#........
KKKKKK#.TTTTTT.
KKKKKK#.TBBBBT.
KMMGMK###TGGGGT
KKKKKK..TTTTTT.
KKKKKK.........
'''.replace('###T','##T'))
poe('servers',serv)
poe('addServer',creme(serv) if serv.width<=17 and serv.height<=13 else serv)
def bola(m,n=7):
    return pinta({7:'''
..mmm..
.mmmmm.
mmmmmmm
mmmmmmm
mmmmmmm
.mmmmm.
..mmm..
''',9:'''
...mmm...
.mmmmmmm.
.mmmmmmm.
mmmmmmmmm
mmmmmmmmm
mmmmmmmmm
.mmmmmmm.
.mmmmmmm.
...mmm...
'''}[n].replace('m',m))
for n in ('online','player_online_icon'):poe(n,bola('G'))
for n in ('offline','player_offline_icon'):poe(n,bola('b'))
poe('onlineLight',bola('G',9))
ant=pinta('''
.B............B.
B..B........B..B
B.B..........B.B
B.B...RRRR...B.B
B.B...RRRR...B.B
B.B...RRRR...B.B
B..B...##...B..B
.B.....##.....B.
.......##.......
......####......
......#..#......
.....##..##.....
.....#.##.#.....
....##....##....
....#......#....
...##......##...
''');poe('broadcast_glyph_color',ant);poe('broadcast_glyph',creme(ant))
nuv='''
....###.....
..######.##.
.##########.
############
############
############
.##########.
'''
poe('cloud_only_storage',pinta(nuv));poe('local_and_cloud_storage',pinta(nuv))
poe('local_only_storage',pinta(nuv.replace('#','b')))
# ---------- amigos
ami=pr('26.4','friends/friends');um=pr('26.4','friends/profile_highlighted');tri=pr('26.4','pause_menu/other_players')
um10=pinta('''
...####...
...####...
...####...
....##....
..######..
.########.
.########.
.########.
..ssssss..
''')
for n in ('Friend1','Friend2','friend1_black_outline','friend_glyph'):poe(n,um10)
poe('FriendsDiversity',pinta('''
........bbb...
.......bbbbb..
.......bbbbb..
...###..bbb...
..#####.bbbb..
..#####.bbbbb.
...###..bbbbbb
..#####.bbbbbb
.#######.bbbbb
########.bbbbb
########.sssss
########......
.sssssss......
'''))
poe('friend1_black_outline_2x',um)
poe('friend_glyph_desaturated',vezes(um,3))
poe('FriendsIcon',pinta('''
...............
....###........
...#####.......
...#####.......
....###........
..#######......
.#########.....
.######RR#RR...
.#####RRRRRRR..
.#####RRRRRRR..
.######RRRRR...
.#######RRR....
.########R.....
..sssssss......
'''))
for n in ('icon_multiplayer','icons/icon_multiplayer','friendsbutton/navbar-friends-icon'):
    w,h=tam(n);poe(n,tri)
poe('party_glyph_color',tri);poe('party_glyph',creme(tri))
mp=pinta('''
...bbb..........bbb...
..bbbbb..####..bbbbb..
..bbbbb.######.bbbbb..
...bbb..######..bbb...
.bbbbbb..####..bbbbbb.
bbbbbb..######..bbbbbb
bbbbb..########..bbbbb
bbbbb.##########.bbbbb
bbbbb.##########.bbbbb
bbbbb.##########.bbbbb
.......ssssssss.......
''')
poe('multiplayer_glyph_color',mp);poe('multiplayer_glyph',mp)
perf='''
...#####...
...#####...
...#####...
...#####...
....###....
..#######..
.#########.
.#########.
.#########.
.#########.
..sssssss..
'''
poe('profile_glyph',pinta(perf));poe('profile_glyph_color',pinta(perf));poe('profile_glyph_combined',pinta(perf))
u9='''
...###...
...###...
...###...
....#....
..#####..
.#######.
.#######.
.#######.
..sssss..
'''
poe('user_icon_white',pinta(u9));poe('user_icon_small',pinta(u9.replace('#','b')))
poe('user_icon',vezes(pinta(u9),2))
soc=pinta('''
..#######...
.#########..
.##o#o#o##..
.#########..
.#########..
..#######...
..##....bbb.
..#.....bbb.
.......bbbbb
.......bbbbb
.......bbbbb
''');poe('socialbuttonicon/social-default-icon',tom(soc,.85));poe('socialbuttonicon/social-hover-icon',soc)
coroa='''
.....CC.....
.C...CC...C.
.CC.CCCC.CC.
.CCCCCCCCCC.
.CCCCCCCCCC.
.CCCCRRCCCC.
.CCCCRRCCCC.
.CCCCCCCCCC.
.yyyyyyyyyy.
.CCCCCCCCCC.
'''
poe('op',pinta(coroa));poe('permissions_op_crown',pinta(coroa));poe('permissions_op_crown_hover',tom(pinta(coroa),1.1))
poe('deop',pinta(coroa.replace('C','M').replace('R','m').replace('y','m')))
est='''
......C......
.....CCC.....
.....CCC.....
....CCCCC....
CCCCCCCCCCCCC
.CCCCCCCCCCC.
..CCCCCCCCC..
...CCCCCCC...
...CCCCCCC...
..CCCC.CCCC..
..CCC...CCC..
.CC.......CC.
'''
E1=pinta(est);poe('permissions_member_star',E1);poe('permissions_member_star_hover',tom(E1,1.1))
poe('filledStar',E1);poe('filledStarFocus',tom(E1,1.1));poe('emptyStar',pinta(est.replace('C','b')));poe('emptyStarFocus',pinta(est))
poe('sidebar_icons/star',pinta('''
.....CC.....
.....CC.....
....CCCC....
CCCCCCCCCCCC
.CCCCCCCCCC.
..CCCCCCCC..
..CCCCCCCC..
.CCCC..CCCC.
.CCC....CCC.
.C........C.
'''))
mao=pinta('''
....##.##....
....##.##.##.
.##.##.##.##.
.##.##.##.##.
.##.##.##.##.
.##########..
.##########..
.##########..
..#########..
..########...
...#######...
....#####....
....RRRRR....
....RRRRR....
''');poe('permissions_visitor_hand',tom(mao,.95));poe('permissions_visitor_hand_hover',mao)
# ---------- Realms: portal do Nether em la roxa
por='''
KKKKKKKKKKK
KKKKKKKKKKK
KKPPPPPPPKK
KKPPPPPPPKK
KKPPPPPPPKK
KKPPPPPPPKK
KKPPPPPPPKK
KKPPPPPPPKK
KKPPPPPPPKK
KKPPPPPPPKK
KKPPPPPPPKK
KKPPPPPPPKK
KKKKKKKKKKK
KKKKKKKKKKK
'''
def portal(w,h,b):
    a=Image.new('RGBA',(w,h));la=Image.open(T+'block/purple_wool.png').convert('RGBA');ob=Image.open(T+'block/crying_obsidian.png' if 0 else T+'block/obsidian.png').convert('RGBA')
    for y in range(h):
        for x in range(w):
            fora=x<b or y<b or x>=w-b or y>=h-b
            a.putpixel((x,y),ob.getpixel((x%16,y%16)) if fora else tuple(min(255,int(c*1.05)) for c in la.getpixel(((x+3)%16,(y+2)%16))[:3])+(255,))
    # espiral clara do portal
    iw,ih=w-2*b,h-2*b;cx,cy=b+iw//2,b+ih//2
    pts=[(0,0),(-1,0),(-1,-1),(0,-2),(1,-2),(2,-1),(2,0),(2,1),(1,2),(0,3)] if iw>=7 else [(0,0),(-1,1),(0,-1)]
    for dx,dy in pts:
        x,y=cx+dx,cy+dy
        if b<=x<w-b and b<=y<h-b:a.putpixel((x,y),hx('C9B4F5') if 0 else M['P'][0])
    a.putpixel((b,b),M['P'][0]);return a
salva('realmsIcon',portal(11,14,2));salva('realm_icon_small',portal(8,10,1));salva('realmPortalSmall',portal(8,10,1))
salva('sidebar_icons/realms',portal(12,12,2))
poe('glyph_realms',vezes(portal(8,13,1),2))
poe('realms_stories_pause_menu_icon',portal(12,16,2))
ok=pr('26.4','friends/accept');nao=pr('26.4','friends/reject')
def ok_(w,h):return ok
poe('realms_green_check',pinta('''
............GG
...........GGG
..........GGG.
.........GGG..
GG......GGG...
GGG....GGG....
.GGG..GGG.....
..GGGGGG......
...GGGG.......
....GG........
'''))
OK22=pinta('''
.................GGG
................GGGG
...............GGGG.
..............GGGG..
.............GGGG...
GGG.........GGGG....
GGGG.......GGGG.....
.GGGG.....GGGG......
..GGGG...GGGG.......
...GGGG.GGGG........
....GGGGGGG.........
.....GGGGG..........
......GGG...........
.......G............
''');poe('check',OK22);poe('confirm',pinta('''
...........GG
..........GGG
.........GGG.
........GGG..
GG.....GGG...
GGG...GGG....
.GGG.GGG.....
..GGGGG......
...GGG.......
....G........
'''));poe('New_confirm_Hover',tom(ok,1.1) if ok.height<=14 and ok.width<=16 else ok)
poe('realms_slot_check',vezes(ok,2))
for n in ('realms_red_x','redX1','cancel'):poe(n,nao)
liv='''
.wwwww..wwwww.
wEEEEEooEEEEEw
wEeeeEooEeeeEw
wEEEEEooEEEEEw
wEeeeEooEeeeEw
wEEEEEooEEEEEw
wEeeEEooEeeEEw
wEEEEEooEEEEEw
wEEEEEooEEEEEw
.PPPPPPPPPPPP.
'''.replace('w','P').replace('o','e')
liv_=pinta(liv);poe('realmsStoriesIcon',liv_)
b=tela(liv_,22,22);ponto=corta(pinta('.RR.\nRRRR\nRRRR\n.RR.'));b.alpha_composite(ponto,(16,3));salva('realmsStoriesIconUnread',b)
W=Image.new('RGBA',(286,22))
for i in range(13):
    dy=[0,0,-1,-2,-2,-1,0,0,-1,-1,0,0,0][i];W.paste(tela(liv_,22,22,0,dy),(i*22,0))
salva('realmsStoriesIconAnimated',W);salva('realmsStoriesIconOverlay',Image.new('RGBA',(22,22)))
poe('realmsSlotsEditIcon',pinta('''
##.##########.##
##.##########.##
##.#######GG#.##
##.######GG##.##
##.#GG##GG###.##
##.##GGGG####.##
##.###GG#####.##
##.##########.##
##.##########.##
'''))
# ---------- abas do livro de receitas (itens e blocos GM)
def cubo(q):
    "bloco em 3/4 com as faces da GM"
    t,l=[Image.open(T+'block/'+n+'.png').convert('RGBA').crop((0,0,16,16)) for n in q]
    a=Image.new('RGBA',(16,17))
    for y in range(17):
        for x in range(16):
            u=x if x<8 else 15-x
            top0=4-u//2;tb=4+u//2          # losango do topo
            if x<8 and tb<y<=tb+9:a.putpixel((x,y),tuple(int(c*.86) for c in l.getpixel((x*2,min(15,int((y-tb-1)*1.78))))[:3])+(255,))
            elif x>=8 and tb<y<=tb+9:a.putpixel((x,y),tuple(int(c*.70) for c in l.getpixel(((x-8)*2,min(15,int((y-tb-1)*1.78))))[:3])+(255,))
            elif top0<=y<=tb:
                fx=(x-7.5)/8;fy=(y-4)/4;tx=int(max(0,min(15,(fx+fy+1)*8)));ty=int(max(0,min(15,(fy-fx+1)*8)));a.putpixel((x,y),t.getpixel((tx,ty)))
    return a
def junta(w,h,*ps):
    a=Image.new('RGBA',(w,h))
    for p,x,y in ps:a.alpha_composite(p,(x,y))
    return a
poe('icon_recipe_construction',item('block/bricks'))
poe('icon_recipe_equipment',junta(17,17,(item('item/iron_sword'),3,0),(item('item/iron_helmet'),0,17-item('item/iron_helmet').height)))
poe('icon_recipe_item',item('item/water_bucket'))
poe('icon_recipe_nature',junta(17,17,(item('block/dandelion'),4,0),(item('block/grass_block_side').crop((0,0,16,8)),0,9)))
poe('icon_crafting',item('block/crafting_table_top'))
aberto=pinta('''
..EEEEEE.EEEEEE..
TEEEEEEEeEEEEEEET
TEeeeeEEeEeeeeEET
TEEEEEEEeEEEEEEET
TEeeeeEEeEeeeeEET
TEEEEEEEeEEEEEEET
TEeeeEEEeEeeeEEET
TEEEEEEEeEEEEEEET
TEEEEEEEeEEEEEEET
TTTTTTTTTTTTTTTTT
.TTTTTTT.TTTTTTT.
''')
poe('creative_icon',aberto);poe('recipe_book_icon',aberto)
poe('inventory_icon',pinta('''
...TTTTTTTTTTT...
..TTTTTTTTTTTTT..
..TTTTTTTTTTTTT..
..TTTTTCCCTTTTT..
..nnnnnCCCnnnnn..
..TTTTTCCCTTTTT..
..TTTTTTTTTTTTT..
..TTTTTTTTTTTTT..
..TTTTTTTTTTTTT..
..TTTTTTTTTTTTT..
...ssssssssssss..
'''))
lupa=pinta('''
...MMMMM.......
..MMDDDMM......
.MMDDDDDMM.....
MMDhDDDDDMM....
MDDhDDDDDDM....
MDDDDDDDDDM....
MDDDDDDDDDM....
MMDDDDDDDMM....
.MMDDDDDMM.....
..MMDDDMMTT....
...MMMMM.TTT...
..........TTT..
...........TTT.
............TT.
''');poe('magnifyingGlass',lupa)
poe('magnifying_glass',pinta('''
.####..
#....#.
#....#.
#....#.
.####..
....##.
.....##
'''));poe('spyglass_flat',pinta('''
..####...
.#....#..
#......#.
#......#.
#......#.
.#....#..
..#####..
......##.
.......##
'''))
# ---------- gerais
def cad(w):return None
cadg='''
....MMMMMM....
...MMMMMMMM...
..MMM....MMM..
..MM......MM..
..MM......MM..
..MM......MM..
CCCCCCCCCCCCCC
CCCCCCCCCCCCCC
CCCCCoooCCCCCC
CCCCCoooCCCCCC
CCCCCCoCCCCCCC
CCCCCCoCCCCCCC
CCCCCCCCCCCCCC
CCCCCCCCCCCCCC
CCCCCCCCCCCCCC
'''.replace('CCCCCooo','CCCCCCoo').replace('ooCCCCCC','ooCCCCCC')
poe('lock_color',pinta(cadg))
c9='''
..MMMMM..
.MM...MM.
.MM...MM.
.MM...MM.
CCCCCCCCC
CCCCoCCCC
CCCCoCCCC
CCCCCCCCC
CCCCCCCCC
'''
poe('icon_lock',pinta(c9))
poe('icon_unlocked',pinta('''
.MMMM.......
MM..MM......
MM..MM......
MM..........
...CCCCCCCCC
...CCCCoCCCC
...CCCCoCCCC
...CCCCCCCCC
...CCCCCCCCC
'''))
poe('lock',pinta('''
..####..
.##..##.
.##..##.
########
###oo###
###oo###
########
'''));poe('unLock',pinta('''
.###......
##.##.....
##........
..########
..###oo###
..###oo###
..########
'''))
lixo='''
....MMM....
MMMMMMMMMMM
MMMMMMMMMMM
...........
.MMMMMMMMM.
.MmMmMmMmM.
.MmMmMmMmM.
.MmMmMmMmM.
.MmMmMmMmM.
.MmMmMmMmM.
.MmMmMmMmM.
.MMMMMMMMM.
..MMMMMMM..
'''
lx=pinta(lixo)
for n in ('trash','icon_trash','trash_hover'):poe(n,lx)
poe('trash_light',creme(lx))
poe('trash_default',creme(lx));poe('trash_pressed',tom(lx,.85))
lap=pinta('''
...........RR..
..........RRRR.
.........MMRRRR
........CMMMRR.
.......CCCMM...
......CCCCC....
.....CCCCC.....
....CCCCC......
...CCCCC.......
..ECCCC........
..EECC.........
.oEE...........
.o.............
''');poe('pencil_edit_icon',lap);poe('editIcon',lap)
vol='''
....#####...#.
..#########.##
.###.....#####
.##.......####
##.......#####
##............
............##
............##
#####.......##
####.......##.
#####.....###.
##.#########..
.#...#####....
'''
poe('refresh_light',pinta(vol));poe('refresh_hover',pinta(vol));poe('refresh',tom(pinta(vol),.86))
poe('copy',pinta('''
bbbbbbbb....
bbbbbbbb....
bbbEEEEEEEEE
bbbEEEEEEEEE
bbbEeeeeeeEE
bbbEEEEEEEEE
bbbEeeeeeeEE
bbbEEEEEEEEE
...EeeeeEEEE
...EEEEEEEEE
...EEEEEEEEE
'''))
poe('paste',pinta('''
....MMMM....
.TTTMMMMTTT.
.TTTTTTTTTT.
.TEEEEEEEET.
.TEeeeeeEET.
.TEEEEEEEET.
.TEeeeeeEET.
.TEEEEEEEET.
.TEeeeEEEET.
.TEEEEEEEET.
.TTTTTTTTTT.
'''))
poe('import',pinta('''
#############
#############
##.........##
##....#......
##...##......
##..#########
##.##########
##..#########
##...##......
##....#......
##.........##
#############
#############
'''))
poe('external_link',vezes(pinta('''
.....####
.......##
###...#.#
#....#..#
#...#....
#..#...#.
#......#.
#......#.
########.
'''),2))
def compart(b,s):return pinta(f'''
.....{b}.....
....{b*3}....
...{b*5}...
.....{b}.....
.....{b}.....
###..{b}..###
##...{b}...##
##...{b}...##
##...{b}...##
##.......##
###########
###########
''')
poe('share_apple',compart('B',0))
poe('share_glyph_apple',pinta('''
....#....
...###...
..#####..
....#....
##..#..##
#...#...#
#...#...#
#.......#
#########
'''))
tr='''
.........BBB.
.........BBB.
........#BBB.
......##.....
BBB.##.......
BBB#.........
BBB.##.......
......##.....
........#BBB.
.........BBB.
.........BBB.
'''
poe('share_google',pinta(tr));poe('share_google_glyph_color',pinta(tr));poe('share_google_glyph',pinta(tr.replace('B','#')))
poe('share_glyph_google',pinta('''
....##
....##
...#..
##....
##....
...#..
....##
....##
'''))
sg='''
.........B....
.........BB...
...BBBBBBBBB..
##.BBBBBBBBBB.
##.BBBBBBBBB..
##.B.....BB...
##.......B....
##............
##........##..
############..
############..
'''
poe('share_microsoft',pinta(sg))
poe('share_glyph_generic',pinta('''
.....#...
.....##..
..######.
.#######.
.#...##..
#....#...
#......#.
#......#.
########.
'''))
cam=pinta('''
...KKKK......
.MMMMMMMMMMM.
MMMMMMMMMMRMM
MMMMKKKKMMMMM
KKKKKDDKKKKKK
KKKKDhDDKKKKK
KKKKDDDDKKKKK
KKKKKDDKKKKKK
MMMMKKKKMMMMM
.MMMMMMMMMMM.
''');poe('camera-yo',cam);poe('camera-small',cam)
def mundo(n):
    "globo: agua do ping azul, terra da grama GM"
    a=Image.new('RGBA',(n,n));r=n/2;ter=['..VVV.....VV..','.VVVVV...VVVV.','VVVVV....VVVVV','VVVV......VVVV','.VVV.......VV.','..VV..........','...VVV........','...VVVVV...VV.','....VVVV..VVV.','....VVVV..VV..','....VVV.......','.....VV.......','.....V........','..............']
    for y in range(n):
        for x in range(n):
            dx,dy=(x+.5-r)/r,(y+.5-r)/r
            if dx*dx+dy*dy>1.0:continue
            m='V' if ter[int(y*14/n)][int(x*14/n)]=='V' else 'B'
            s=dx*.6+dy*.8;i=0 if s<-.45 else 1 if s<.35 else 2 if s<.7 else 3
            c=M[m][i] if m=='B' else [hx('B8B647'),hx('A1A032'),hx('898535'),hx('72861E')][i]
            a.putpixel((x,y),c)
    return a
g14=mundo(14);poe('World',g14)
bl=cubo(('grass_block_top','grass_block_side'))
# topo da grama e cinza no jogo: usa a faixa verde da lateral
def grama3d():
    lado=Image.open(T+'block/grass_block_side.png').convert('RGBA');top=Image.new('RGBA',(16,16))
    for y in range(16):
        for x in range(16):top.putpixel((x,y),lado.getpixel((x,y%5)))
    global Image_open
    a=Image.new('RGBA',(16,17))
    for y in range(17):
        for x in range(16):
            u=x if x<8 else 15-x;t0=4-u//2;tb=4+u//2
            if tb<y<=tb+9 and y<17:
                k=.92 if x<8 else .74
                q=y-tb-1;c=lado.getpixel(((x*2)%16,[2,7,8,10,11,12,13,14,15][min(8,q)]));a.putpixel((x,y),tuple(int(v*k) for v in c[:3])+(255,))
            elif t0<=y<=tb:
                a.putpixel((x,y),tuple(min(255,int(v*1.08)) for v in top.getpixel(((x+y)%16,(y*2)%16))[:3])+(255,))
    return a
gr=grama3d()
for n in ('worldsIcon','world_glyph_color'):poe(n,gr)
poe('world_glyph',creme(gr))
gg=vezes(mundo(15),2);poe('world_glyph_color_2x',gg);poe('world_glyph_color_2x_black_outline',gg);poe('world_glyph_desaturated',vezes(creme(mundo(13)),3))
seta=pinta('''
..GG..
..GG..
..GG..
GGGGGG
.GGGG.
..GG..
''')
def baixar(k):
    a=Image.new('RGBA',(15,16));a.alpha_composite(tom(mundo(13),k),(0,0));a.alpha_composite(tom(seta,1.25*k),(9,10));return a
for n,k in (('world_download',1),('world_download_default',.92),('world_download_hover',1.08),('world_download_pressed',.8)):salva(n,baixar(k))
poe('free_download',pinta('''
...BB...
...BB...
...BB...
...BB...
BBBBBBBB
.BBBBBB.
..BBBB..
...BB...
'''))
rel=item('item/clock_00');poe('time',rel)
r11=pinta('''
...CCCCC...
..CEEEEEC..
.CEEEoEEEC.
CEEEEoEEEEC
CEEEEoEEEEC
CEEEEoooEEC
CEEEEEEEEEC
CEEEEEEEEEC
.CEEEEEEEC.
..CEEEEEC..
...CCCCC...
''');poe('timer',r11);poe('clock',r11)
poe('icon_timer',pinta('''
..CCCCC..
.CEEEEEC.
CEEEoEEEC
CEEEoEEEC
CEEEoooEC
CEEEEEEEC
CEEEEEEEC
.CEEEEEC.
..CCCCC..
'''))
trof=pinta('''
..CCCCCCCCC..
CCCCCCCCCCCCC
C.CCCCCCCCC.C
C.CCCCCCCCC.C
CCCCCCCCCCCCC
..CCCCCCCCC..
...CCCCCCC...
....CCCCC....
.....CCC.....
.....CCC.....
...TTTTTTT...
...TTTTTTT...
''');poe('trophy',trof)
poe('achievements',pinta('''
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
.CCCCCCC.
..CCCCC..
...CCC...
...CCC...
..TTTTT..
.TTTTTTT.
'''))
bar=pinta('''
RRREEERRREEERR
RRREEERRREEERR
RRREEERRREEERR
RRREEERRREEERR
.RR.EE.RR.EE..
.T..........T.
.T..CC.PP...T.
.T.CCCCPPP..T.
TTTTTTTTTTTTTT
TTTTTTTTTTTTTT
TnnnnnnnnnnnnT
TTTTTTTTTTTTTT
TTTTTTTTTTTTTT
''')
poe('marketplace_pause_menu_icon',bar)
poe('sidebar_icons/marketplace',pinta('''
RREERREERREE
RREERREERREE
RREERREERREE
.R.EE.RR.EE.
.T........T.
.T.CC.PP..T.
TTTTTTTTTTTT
TTTTTTTTTTTT
TnnnnnnnnnnT
TTTTTTTTTTTT
'''))
moeda=lambda n:pinta({9:'''
..CCCCC..
.CCCCCCC.
CCyyyyCCC
CCyCCCCCC
CCyCyyCCC
CCyCCyCCC
CCyyyyCCC
.CCCCCCC.
..CCCCC..
''',11:'''
...CCCCC...
.CCCCCCCCC.
.CCyyyyyCC.
CCCyCCCCCCC
CCCyCCCCCCC
CCCyCyyyCCC
CCCyCCCyCCC
CCCyyyyyCCC
.CCCCCCCCC.
.CCCCCCCCC.
...CCCCC...
'''}[n]);poe('icon_minecoin_9x9',moeda(9));poe('MCoin',moeda(11))
bal='''
..###############..
.#################.
.#################.
.#################.
.####oo##oo##oo###.
.####oo##oo##oo###.
.#################.
.#################.
.#################.
..###############..
...####............
...###.............
...#...............
'''
poe('newOffersIcon',pinta(bal.replace('o','m').replace('#','G').replace('m','w')));poe('previewIcon',pinta(bal.replace('#','B').replace('o','w')));poe('flyout',pinta(bal))
env=pinta('''
.################..
##################.
########G#########.
########GGG#######.
########GGGG######.
###GGGGGGGGGGG####.
###GGGGGGGGGGGG###.
###GGGGGGGGGGG####.
########GGGG######.
########GGG#######.
########G#########.
##################.
.################..
..###..............
..##...............
''');poe('chat_send',env)
# ---------- ajustes: cor = escolhido, creme = parado
def par(n,a,c=None):poe(n+'_color',a);poe(n,c or creme(a))
chave=pinta('''
...CCCCC...
..CCCCCCC..
.CCC...CCC.
.CC.....CC.
.CC.....CC.
.CCC...CCC.
..CCCCCCC..
...CCCCC...
....CCC....
....CCC....
....CCCCC..
....CCCCC..
....CCC....
....CCCC...
....CCCCC..
....CCCCC..
....CCC....
.....C.....
''');par('accessibility_glyph',chave)
ctl=pinta('''
....KKK.......KKK....
..KKKKKKKKKKKKKKKKK..
.KKKKKKKKKKKKKKKKKKK.
.KKKhKKKKKKKKKKKYKKK.
.KKhhhKKKKKKKKKBKRKK.
KKKKhKKKKKKKKKKKGKKKK
KKKKKKKKKKKKKKKKKKKKK
KKKKKKKhKKKKKhKKKKKKK
KKKKKKKKKKKKKKKKKKKKK
KKKKKKK.......KKKKKKK
KKKKKK.........KKKKKK
KKKKK...........KKKKK
.KKK.............KKK.
'''.replace('K','M'));cinza=creme(ctl)
poe('controller_glyph_color',ctl);poe('controller_glyph',cinza);poe('controller_glyph_color_switch',ctl);poe('controller_glyph_switch',cinza)
tec='''
MMMMMMMMMMMMM.MMMMM
MKMKMKMKMKMKM.MMRMM
MMMMMMMMMMMMM.MMRMM
MMKMKMKMKMKMM.MMMMM
MMMMMMMMMMMMM.MMMMM
MKMKKKKKKKMKM.MMMMM
MMMMMMMMMMMMM.MMMMM
MMMMMMMMMMMMM..MMM.
'''
par('keyboard_and_mouse_glyph',pinta(tec))
idi=Image.new('RGBA',(25,13));bb=pinta('''
.########.
##########
#o##o##o##
##########
##########
.########.
.##.......
.#........
''');idi.alpha_composite(bb,(0,1));idi.alpha_composite(mundo(13),(12,0));idc=Image.new('RGBA',(25,13));idc.alpha_composite(bb,(0,1));idc.alpha_composite(creme(mundo(13)),(12,0))
par('language_glyph',idi,idc)
som='''
.....MM..B..B...
....MMM...B..B..
...MMMM...B...B.
TTMMMMM.B..B..B.
TTMMMMM..B.B...B
TTMMMMM..B.B...B
TTMMMMM..B.B...B
TTMMMMM.B..B..B.
...MMMM...B...B.
....MMM...B..B..
.....MM..B..B...
'''
s=pinta(som);par('sound_glyph',s)
s2=vezes(s,2);par('sound_glyph',s);poe('sound_glyph_color_2x',s2);poe('sound_glyph_2x',creme(s2))
tv='''
TTTTTTTTTTTTTTT
TBBBBBBBBBBBBBT
TBBBBBBBBBCCBBT
TBBBBBBBBBCCBBT
TBBVVBBBBBBBBBT
TBVVVVBBBVVVBBT
TVVVVVVVVVVVVVT
TVVVVVVVVVVVVVT
TTTTTTTTTTTTTTT
......TTT......
....TTTTTTT....
'''
t=pinta(tv);par('video_glyph',t);poe('video_glyph_color_2x',vezes(t,2));poe('video_glyph_2x',creme(vezes(t,2)))
dedo=pinta('''
.....BBB......
....B...B.....
....B.#.B.....
......##......
......##......
......##......
......####....
......######..
..##..#######.
..###########.
...##########.
....#########.
.....#######..
.....#######..
''');par('touch_glyph',dedo)
bau='''
..TTTTTTTTTTTTT..
.TTTTTTTTTTTTTTT.
.TTTTTTTTTTTTTTT.
.TTTTTTTTTTTTTTT.
.TTTTTTTTTTTTTTT.
.nnnnnnCCCnnnnnn.
.TTTTTTCCCTTTTTT.
.TTTTTTCCCTTTTTT.
.TTTTTTTTTTTTTTT.
.TTTTTTTTTTTTTTT.
.TTTTTTTTTTTTTTT.
.TTTTTTTTTTTTTTT.
'''
poe('storageIconColor',pinta(bau));poe('storageIcon',creme(pinta(bau)))
cal=pinta('''
...M.......M...
RRRMRRRRRRRMRRR
RRRRRRRRRRRRRRR
RRRRRRRRRRRRRRR
EEEEEEEEEEEEEEE
EeEeEeEeEeEeEEE
EEEEEEEEEEEEEEE
EeEeEeEGGeEeEEE
EEEEEEEGGEEEEEE
EeEeEeEeEeEeEEE
EEEEEEEEEEEEEEE
''');par('subscription_glyph',cal)
par('advanced_glyph',eng);par('automation_glyph',eng);par('dev_glyph',eng)
fer=pinta('''
.MM.......MM.
MM....M....MM
MMM..MMM..MMM
MMMMMM.MMMMMM
.MMMM...MMMM.
...MMM.MMM...
....MMMMM....
.....MMM.....
....TTMTT....
...TTT.TTT...
..TTT...TTT..
.TTT.....TTT.
TTT.......TTT
TT.........TT
''');par('debug_glyph',fer);poe('Wrenches1',fer)
j13=corta(joaninha);par('ui_debug_glyph',j13)
cmd=pinta('''
CCCCCCCCCCCCCCC
CTTTTTTTTTTTTTC
CTMMMMMMMMMMMTC
CTMRMMMMMMMGMTC
CTMMMMMMMMMMMTC
CTMMKKMKKMKKMTC
CTMMKKMKKMKKMTC
CTMMMMMMMMMMMTC
CTMMKKMKKMKKMTC
CTMMKKMKKMKKMTC
CTMMMMMMMMMMMTC
CTMGMMMMMMMRMTC
CTMMMMMMMMMMMTC
CTTTTTTTTTTTTTC
CCCCCCCCCCCCCCC
''');par('creator_glyph',cmd)
# ---------- hora e tempo (janelinha com o ceu GM)
def ceu(c1,c2,astro=None,pos=(8,8),nuvem=0,chuva=0,raio=0,morro=None):
    a=Image.new('RGBA',(17,17));A,B=hx(c1),hx(c2)
    for y in range(17):
        k=y//3*3/15
        for x in range(17):a.putpixel((x,y),tuple(int(A[i]+(B[i]-A[i])*k) for i in range(3))+(255,))
    if astro:
        s=pinta({'sol':'.CCC.\nCCCCC\nCCCCC\nCCCCC\n.CCC.','lua':'.##.\n###.\n##..\n###.\n.##.'}[astro].replace('.##.\n###','.###.\n###'));a.alpha_composite(s,(pos[0]-2,pos[1]-2))
    if morro:
        for x in range(17):
            h=[3,3,4,4,5,5,5,4,4,3,3,2,2,3,3,4,4][x]
            for y in range(17-h,17):a.putpixel((x,y),tuple(int(v*morro) for v in M['V'][0 if y==17-h else 1][:3])+(255,))
    if nuvem:
        n=pinta('...####...\n.########.\n##########\n##########'.replace('#','#' if nuvem==1 else 'b'));a.alpha_composite(n,(6,2));a.alpha_composite(n.crop((2,0,10,4)),(0,5))
    if chuva:
        for x,y in ((2,11),(5,13),(8,10),(11,12),(14,10),(3,15),(9,14),(13,15)):
            a.putpixel((x,y),M['B'][0]);a.putpixel((x,min(16,y+1)),M['B'][0])
    if raio:a.alpha_composite(pinta('..YY\n.YY.\nYYYY\n..YY\n.YY.\n.Y..'),(8,7))
    return a
if os.path.exists(V+'time_1sunrise.png'):
    azul,claro='417ECA','CEEFF8'
    salva('time_1sunrise',ceu('6CA1E2','F7D880','sol',(8,12),morro=.85));salva('time_2day',ceu(azul,claro,'sol',(4,7),morro=1));salva('time_3noon',ceu(azul,claro,'sol',(8,4),morro=1))
    salva('time_4sunset',ceu('6D49B6','DE6E68','sol',(12,12),morro=.65));salva('time_5night',ceu('2C2042','4F308D','lua',(5,7),morro=.4));salva('time_6midnight',ceu('1E1A33','2C2042','lua',(8,4),morro=.3))
    salva('weather_clear',ceu(azul,claro,'sol',(8,6),morro=1));salva('weather_rain',ceu('6D6D6D','9D9D9D',nuvem=1,chuva=1));salva('weather_thunderstorm',ceu('3B3B3B','5D5D5D',nuvem=2,chuva=1,raio=1))
json.dump(sorted(set(feitos)),open(AQ+'/lista.json','w'),indent=0)
print(len(set(feitos)),'icones')
