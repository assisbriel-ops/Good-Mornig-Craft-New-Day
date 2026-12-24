"""Armadura de cobre, rodada 2. Hoplita com grao calmo e desenho limpo (4 crista azul, 5 crista creme); inventor leve (6 camisa curta, 7 so avental)."""
from armadura_cobre1 import *
import armadura_cobre1 as arm1
PAL['azul']=parelha(pal(['models/armor/chainmail_layer_1.png'],lambda r,g,b:b>r+40),26); GR['azul']=.05
_l=np.concatenate([pal([q],lambda r,g,b:12<=r-b<=64 and r>=g>=b and r-g<22,120) for q in('block/sandstone.png','models/armor/gold_layer_1.png','models/armor/iron_layer_1.png','models/armor/iron_layer_2.png')])
PAL['lona']=np.array([_l[(abs(lum(_l)-v)+1.5*abs(_l[:,0]-_l[:,2]-w)).argmin()] for v,w in zip(np.linspace(150,240,26),np.linspace(54,24,26))])  # creme de um matiz so, sem xadrez
S.update({c:('azul',(i+.5)/5) for i,c in enumerate('ABCDE')})
h=dict(P[2]); h['sub']='cobre mais liso, músculos e elmo bem marcados'
h['topo']="""66633666
66633666
66633666
66633666
66633666
66633666
66633666
66633666"""
h['cab']="""55555556|66633666|65555555|55533555
55555566|66633666|66555555|55533555
55555566|66666666|66555555|55533555
55555568|88888888|86555555|55533555
55555564|4..77..4|46555555|55533555
55555565|5..77..5|56555555|55533555
55555556|666..666|65555555|55555555
88888888|888..888|88888888|88888888"""
h['ctopo']="88888888\n8......8\n8......8\n88888888"
h['corpo']="""5555|88....88|5555|88888888
5555|66888866|5555|66633666
5555|67766776|5555|66633666
5555|67733776|5555|66633666
5555|66633666|5555|66633666
5555|54466445|5555|56633665
4555|56633665|5554|56633665
4555|53333335|5554|55633655
4555|56633665|5554|55633655
4444|45533554|4444|45533554
8888|88888888|8888|88888888
effq|effqqffe|qffe|effqqffe"""
h['btopo']='6666\n6666\n6666\n6666'
h['braco']="""6666|6666|5555|6666
8888|8888|7777|8888
ffqf|ffqf|eeqe|ffqf
ffqf|ffqf|eeqe|ffqf
eeqe|eeqe|ddqd|eeqe"""
h['perna']="""ffqf|ffqf|eeqe|ffqf
ffqf|ffqf|eeqe|ffqf
eeqe|eeqe|ddqd|eeqe
eeqe|eeqe|ddqd|eeqe"""
h['cint']="ffqf|ffqffqff|fqff|ffqffqff\n"*2
h['bota']=(5,""".555|8888|555.|....
.555|6776|555.|....
qrr5|3333|5rrq|rrrr
.555|6886|555.|....
.555|6886|555.|....
qrr5|6886|5rrq|rrrr
rstt|sttt|ttsr|sttr""")
def crista(p,cs,nome):
    p=dict(p,nome=nome); a,b,c=cs; L=lambda q:'...'+q+'...'
    p['topo2']='\n'.join(map(L,[b+c,c+b]*4))
    fr=['.'*8]*8; fr[0]=L(b+c); fr[1]=L(a+b); tr=[L(x) for x in(b+c,c+b,b+b,a+b,b+a,a+a)]+['.'*8]*2
    p['cab2']='\n'.join('........|'+f+'|........|'+t for f,t in zip(fr,tr)); return p
P[4]=crista(h,'BCD','hoplita, crista azul'); P[5]=crista(h,'def','hoplita, crista creme')
i=dict(P[3]); i['nome']='inventor, camisa curta'; i['sub']='touca pela metade, calça clara e botinha'
i['topo']="""rrssssrr
rrssssrr
rrssssrr
rrssssrr
rrssssrr
rrssssrr
rrssssrr
rrssssrr"""
i['cab']="""rrssssrr|rrssssrr|rrssssrr|rrssssrr
........|........|........|rrssssrr
........|........|........|qrrrrrrq
"""+'\n'.join(['........|........|........|........']*5)
i['cab2']="""........|.88..88.|........|........
qqqqqqqq|8yz88yz8|qqqqqqqq|qqqqqqqq
........|8xy77xy8|........|........
........|.66..66.|........|........
"""+'\n'.join(['........|........|........|........']*4)
fr=["s......s","s......s","9ssssss9","srr88rrs","sr8118rs","sr7117rs","srr77rrs","qqqqqqqq","rrrrrrrr","rrrrrrrr","qrrrrrrq","........"]
cs=["s......s",".s....s.","..s..s..","...ss...","..s..s..",".s....s.","s......s","qqqqqqqq"]+["........"]*4
def corpo(camisa):
    C=['ff','ee','ee','ee','ee','ee','dd','dd','dd','dd','cc','..']; out=[]
    for k in range(12):
        cor=(C[k][0] if camisa else '.'); f=fr[k].replace('.',cor if k<3 else '.'); t=cs[k].replace('.',cor if k<7 else '.')
        l=(cor*4) if k<7 else 'qqqq' if k==7 else '....'; out.append(f'{l}|{f}|{l}|{t}')
    return '\n'.join(out)
i['corpo']=corpo(1); i['ctopo']="sffffffs\nsffffffs\nsffffffs\nsffffffs"; i['btopo']="ffff\nffff\nffff\nffff"
i['braco']="""eeee|eeee|dddd|eeee
eeee|eeee|dddd|eeee
eeee|eeee|dddd|eeee
ffff|ffff|eeee|ffff"""
i['perna']="""dddd|dddd|cccc|dddd
dddd|dddd|cccc|dddd
dddd|dddd|cccc|dddd
dddd|cddc|cccc|dddd
qqqq|q88q|qqqq|qqqq
cccc|c77c|bbbb|cccc
cccc|cccc|bbbb|cccc
cccc|cccc|bbbb|cccc
bbbb|bbbb|bbbb|bbbb"""
i['cint']="dddd|dddddddd|dddd|dddddddd\ndddd|dddddddd|dddd|dddddddd"
i['bota']=(9,"""ssss|ssss|rrrr|ssss
rrrr|r99r|rrrr|rrrr
qqq7|7777|7qqq|qqqq""")
P[6]=i
j=dict(i,nome='inventor, só o avental',sub='o mais leve: a roupa do jogador aparece por baixo')
j['corpo']=corpo(0); j['ctopo']="s......s\n"*4; j['btopo']="....\n"*4
j['braco']="""....|....|....|....
....|....|....|....
....|....|....|....
....|....|....|....
....|....|....|....
....|....|....|....
....|....|....|....
8888|8888|7777|8888
6666|6666|5555|6666"""
P[7]=j
_v=arm1.veste
def veste(op,seed=3):
    g=dict(GR); GR.update(cob=.022,lona=.022,couro=.03); r=_v(op,seed); GR.update(g); return r
arm1.veste=veste
if __name__=='__main__': prancha([4,5,6,7],'armadura-rodada2.png',Image.open(sys.argv[1]))
