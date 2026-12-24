"""Armadura de cobre (1.21.9), adulto: tres figurinos. 1 escafandrista, 2 hoplita, 3 inventor. Rodar na raiz do repositorio.
Cada peca e um mapa de letras, com as faces lado a lado: direita|frente|esquerda|costas. Toda cor sai de pixels da GM (PAL)."""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'/mnt/project-files/bebes/armaduras')
from armadura1 import *
OUT='/mnt/project-files/armadura-cobre/'; TX='assets/minecraft/textures/'
lum=lambda c:c@np.array([.299,.587,.114])
def pal(f,cond=lambda r,g,b:True,lo=0,hi=255):
    c=np.concatenate([np.array(Image.open(TX+q).convert('RGBA')).reshape(-1,4) for q in f]); c=np.unique(c[c[:,3]>250][:,:3].astype(int),axis=0)
    c=np.array([q for q in c if cond(*q) and lo<=lum(q)<=hi]); return c[np.argsort(lum(c))]
marrom=lambda r,g,b:r>g+14 and g>=b+8
creme=lambda r,g,b:16<=r-b<=60 and r>=g>=b and r-g<22
PAL=dict(cob=pal(['block/copper_block.png','item/copper_ingot.png'],lambda r,g,b:r>g+20),
 lona=pal(['block/sandstone.png','models/armor/gold_layer_1.png','models/armor/iron_layer_2.png'],lambda r,g,b:(24 if r<205 else 12)<=r-b<=70 and r>=g>=b and r-g<22,120),
 couro=pal(['item/saddle.png','entity/villager/profession/leatherworker.png'],marrom,45,135),
 vidro=pal(['models/armor/diamond_layer_1.png'],lambda r,g,b:b>r+15),
 chumbo=pal(['models/armor/iron_layer_1.png','models/armor/chainmail_layer_1.png'],lambda r,g,b:max(r,g,b)-min(r,g,b)<4,60,190),
 patina=pal(['block/oxidized_copper.png'],lambda r,g,b:g>r+15))
def parelha(c,n):  # n cores da GM em degraus iguais de claridade
    l=lum(c); return c[sorted({int(abs(l-v).argmin()) for v in np.linspace(l[0],l[-1],n)})]
PAL={k:parelha(v,26) for k,v in PAL.items()}
# letra: material, altura do tom (0 a 1)
S={str(k):('cob',((k-.5)/9)**1.25*.93) for k in range(1,10)}
for m,ls in dict(lona='abcdef',couro='pqrst',vidro='wxyz',chumbo='jklmn',patina='GHIJK').items(): S.update({c:(m,(i+.5)/len(ls)) for i,c in enumerate(ls)})
GR=dict(cob=.035,lona=.035,couro=.04,vidro=.03,chumbo=.03,patina=.08)
def poe(t,x,y,mapa,r):
    L=[l.replace('|','').replace(' ','') for l in mapa.strip().split('\n')]
    assert len({len(l) for l in L})==1,[(i,len(l)) for i,l in enumerate(L)]
    for j,l in enumerate(L):
        for i,c in enumerate(l):
            if c=='.': continue
            m,a=S[c]; R=PAL[m]
            for _ in range(6):
                k=R[int(np.clip(round((a+r.normal(0,GR[m]))*(len(R)-1)),0,len(R)-1))]
                if not((i and l[i-1]!='.' and (t[y+j,x+i-1,:3]==k).all()) or (j and L[j-1][i]!='.' and (t[y+j-1,x+i,:3]==k).all())): break
            t[y+j,x+i]=[*k,255]
P={}
P[1]=dict(nome='escafandrista',sub='o par do náutilo: capacete de janelas, lona e chumbo',
topo="""56666665
67777776
67777776
67777776
67777776
67777776
67777776
56777765""",
cab="""56666665|6777z776|56666665|56666665
56666665|67....76|56666665|56666665
453yz354|6......6|453yz354|45666654
45xyzy54|6......6|45xyzy54|45511554
45xxyy54|5......5|45xxyy54|45511554
443wx344|5......5|443wx344|44555544
34444443|45....54|34444443|34444443
82828282|82828282|82828282|82828282""",
topo2="""........
..9889..
.8....8.
.8.97.8.
.8.76.8.
.8....8.
..8778..
........""",
cab2="""........|..9999..|........|........
..8998..|.9....9.|..8998..|...88...
.8....8.|9......9|.8....8.|..8998..
.8....8.|8......8|.8....8.|..9..8..
.7....7.|8......8|.7....7.|..8..7..
.7....7.|7......7|.7....7.|..7776..
..6776..|.7....7.|..6776..|...66...
........|..7667..|........|........""",
ctopo="""77777777
78888887
78888887
77777777""",
corpo="""6777|77888877|7776|77777777
5666|66777766|6665|66666666
9292|92777729|2929|92929292
3333|33966933|3333|33333333
bcde|def99fed|edcb|cdeffedc
bcde|deknmked|edcb|cdeffedc
bcdd|djmnmljd|ddcb|cdeeeedc
bcdd|djlmlkjd|ddcb|cddeeddc
bbcd|cdjlkjdc|dcbb|bcddddcb
bbcc|ccdjjdcc|ccbb|bccddccb
sttq|sttq99qt|qtts|sttssttq
aabb|abbccbba|bbaa|abbbbbba""",
btopo="6776\n7887\n7887\n6776",
braco="""6776|6776|5665|6776
3443|3443|3333|3443
cdee|deed|ccdc|deed
cdee|deed|ccdc|deed
cdde|cded|bccc|cdec
bcdd|cddc|bbcb|cddc
abbb|bbbb|abba|bbbb
cdee|deed|bcdc|deed
8998|8998|7887|8998
4554|4554|3443|4554""",
perna="""cdde|deed|cddc|deed
cdde|deed|cddc|deed
cdde|deed|bcdc|cdec
bcdd|cddc|bccb|cddc
rssr|rttr|qrrq|bccb
rssr|rssr|qrrq|abba
rrrq|qrrq|qqqq|bccb
bcdd|cddc|bccb|cddc
bccd|cddc|bccb|cddc
abbb|bbbb|abba|bbbb""",
cint="""cdde|deeeeeed|eddc|deeeeeed
bccd|cddccddc|dccb|cddccddc""",cinty=10,
bota=(6,"""bccd|dccb|bbcb|bccb
qrrq|qssq|pqqp|qrrq
rssr|rssr|qrrq|rssr
9669|9669|8558|qrrq
qrr6|6886|6rrq|qrrq
klm5|5775|5mlk|kllk"""),sola='kllk\nlmml\nlmml\nkllk')
P[2]=dict(nome='hoplita',sub='guerreiro grego: elmo de crista, peitoral esculpido e caneleiras',
topo="""56733765
67833876
67833876
67833876
67833876
67833876
67833876
67833876""",
cab="""56666666|67833876|66666665|56733765
56666777|78899887|77766665|55633655
45666788|99988999|88766654|45633654
45567751|15588551|15776554|45633654
44567752|2..77..2|25776544|44533544
44566775|5..66..5|57766544|44533544
34456677|776..677|77665443|34433443
99999999|987..789|99999999|99999999""",
topo2="\n".join(["...IJ...","...JK...","...JI...","...KJ...","...JJ...","...JK...","...IJ...","...JK..."]),
cab2="""........|...KJ...|........|...IJ...
........|...JI...|........|...HI...
........|........|........|...IH...
........|........|........|...HI...
........|........|........|...HG...
........|........|........|...GH...
........|........|........|...HG...
........|........|........|...G....""",
ctopo="""78888887
7......7
7......7
78888887""",
corpo="""4567|88....88|7654|78888887
4567|78899887|7654|67788776
4568|89977998|8654|57755775
4568|88855888|8654|56755765
4567|76633667|7654|45744754
3456|55744755|6543|45644654
3456|68855886|6543|56744765
3455|45533554|5543|45644654
3455|57744775|5543|56755765
3444|34533543|4443|45566554
9898|98988989|8989|98988989
feqf|feqffqef|fqef|feqffqef""",
btopo="7887\n8998\n8998\n7887",
braco="""6776|6776|5665|6776
8998|8998|7887|8998
feqf|feqf|eqfe|feqf
feqf|feqf|eqfe|feqf
d.qd|e.qe|dq.d|e.qe""",
perna="""feqf|feqf|eqde|feqf
feqf|feqf|eqde|feqf
feqf|feqf|eqde|feqf
edqe|edqe|dqcd|edqe
9797|9797|8686|9797""",
cint="""feqf|feqffqef|fqef|feqffqef
feqf|feqffqef|fqef|feqffqef""",cinty=10,
bota=(5,""".799|9999|997.|....
.578|7997|875.|....
prs7|6886|7srp|prrp
.457|6776|754.|....
.456|5775|654.|....
prs5|5775|5srp|prrp
rstt|sttt|ttsr|sttr"""),sola='qrrq\nrssr\nrssr\nqrrq')
P[3]=dict(nome='inventor',sub='touca de aviador, óculos de cobre, avental e engrenagem',
topo="""qrsrrsrq
rssrrssr
rssrrssr
rstrrtsr
rssrrssr
rssrrssr
rssrrssr
qrsrrsrq""",
cab="""rrsstssr|rssttssr|rsstssrr|rrssssrr
rrsstssr|qqqqqqqq|rsstssrr|rrssssrr
pppppppp|qqqqqqqq|pppppppp|pppppppp
rrsstssr|rrrrrrrr|rsstssrr|rrssssrr
rrsstsr.|........|.rstssrr|rrssssrr
qrrssrr.|........|.rrssrrq|rrssssrr
..rs9r..|........|..r9sr..|qrrssrrq
..qrr...|........|...rrq..|........""",
topo2="\n".join(["........"]*8),
cab2="""........|.88..88.|........|........
........|8yz88yz8|........|........
pppppppp|8xy77xy8|pppppppp|pppppppp
........|.66..66.|........|........
........|........|........|........
........|........|........|........
........|........|........|........
........|........|........|........""",
ctopo="""deqddqed
eeqeeqee
eeqeeqee
deqddqed""",
corpo="""ddee|esefeese|eedd|esefeese
ddee|eseeeese|eedd|eesffsee
cdde|e9rrrr9e|eddc|eeesseee
cdde|rrr89rrr|eddc|eeesseee
cddd|rr9889rr|dddc|deseesed
ccdd|r981189r|ddcc|dseeeesd
ccdr|r871178r|rdcc|dseeeesd
rrrr|rr7887rr|rrrr|qrrrrrrq
9sss|rrr77rrr|sss9|qrrrrrrq
ccrs|rqqqqqqr|srcc|cddddddc
ccrs|rrsssrrr|srcc|ccddddcc
bbqr|qrrrrrrq|rqbb|bccccccb""",
btopo="deed\neffe\neffe\ndeed",
braco="""deee|eeee|dddd|eeee
deee|eeee|dddd|eeee
cdee|deed|ccdd|deed
cdde|cddc|ccdc|cddc
bccc|cccc|bccb|cccc
ffff|ffff|eeee|ffff
cddd|dddd|cccc|dddd""",
perna="""qrrq|rssr|pqqp|qrrq
qrsq|rsrq|pqrp|qrrq
prrq|qrsr|pqqp|prrq
pqrq|qrrq|pqqp|pqrq
pqrp|8998|pqpp|pqrp
pqqp|7667|ppqp|pqqp
pqrp|5665|pqpp|pqqp
pqqp|qrrq|ppqp|pqqp
ppqp|pqqp|pppp|pqqp""",
cint="""qrrq|rssrrssr|qrrq|qrrrrrrq
pqqp|qrrqqrrq|pqqp|pqqqqqqp""",cinty=10,
bota=(7,"""rstr|rttr|qrrq|rstr
9qqq|q99q|qqq9|qqqq
qrsr|rssr|rsrq|qrrq
qrs7|7887|7srq|qrrq
ppp5|5665|5ppp|pppp"""),sola='pqqp\nqqqq\nqqqq\npqqp')
def veste(op,seed=3):
    r=np.random.default_rng(seed+op); p=P[op]; a,b=np.zeros((32,64,4)),np.zeros((32,64,4))
    poe(a,8,0,p['topo'],r);poe(a,0,8,p['cab'],r);poe(a,40,0,p['topo2'],r);poe(a,32,8,p['cab2'],r)
    poe(a,20,16,p['ctopo'],r);poe(a,16,20,p['corpo'],r);poe(a,44,16,p['btopo'],r);poe(a,40,20,p['braco'],r)
    y,m=p['bota'];poe(a,0,20+y,m,r);poe(a,8,16,p['sola'],r)
    poe(b,0,20,p['perna'],r);poe(b,16,20+p['cinty'],p['cint'],r); return a,b
def gente(a,b,pele):
    G=np.zeros((128,64,4)); G[:32]=a; G[32:64]=b; G[64:128]=np.array(pele.convert('RGBA').crop((0,0,64,64))); return Image.fromarray(np.clip(np.rint(G),0,255).astype(np.uint8),'RGBA')
def salva(op):
    a,b=veste(op)
    for t,k in((a,'humanoid'),(b,'humanoid_leggings')): Image.fromarray(t.astype(np.uint8),'RGBA').save(f'{OUT}{k}-{op}.png')
    return a,b
def prancha(ops,arq,pele):
    F=lambda s:ImageFont.truetype(FONTE,s); n=len(ops); W=620*n; o=Image.new('RGB',(W,1130),(134,158,104)); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for i,op in enumerate(ops):
        if i%2: d.rectangle((i*620,0,i*620+619,1130),fill=(122,142,92))
        im=gente(*salva(op),pele); cx=310+i*620
        d.text((cx,40),f'{op}  {P[op]["nome"]}',font=F(34),fill='white',anchor='mm')
        s=17
        while F(s).getlength(P[op]['sub'])>590: s-=1
        d.text((cx,76),P[op]['sub'],font=F(s),fill='white',anchor='mm')
        cola(render(im,ADULTO_V,30,14,17.5),cx,750)
        for x,yw in((-200,0),(0,90),(200,205)): cola(render(im,ADULTO_V,yw,8,9.5),cx+x,1110)
    o.save(OUT+arq)
if __name__=='__main__':
    import glob
    for k,v in PAL.items(): print(k,len(v),v[0],v[-1])
    prancha([1,2,3],'armadura-rodada1.png',Image.open(sys.argv[1]))
