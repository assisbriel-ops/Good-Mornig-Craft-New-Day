"""Icones das 5 armaduras do nautilo (item/*_nautilus_armor, 16x16). 14 bichinho de madeira no cavalete (como as do cavalo GM), 15 so o chapeu, de frente."""
from familia2 import *
import familia1
_f=lambda h:lab(h)
def nums(r,a=.12,b=.98): return {str(i+1):tom(r,a+(b-a)*i/4) for i in range(5)}
K_=lab('#2F2F2F');MAD=[lab(h) for h in('#7C5C36','#977240','#9C7545','#A37B47')]
def pal(R_,O_,**k): return dict(q=tom(R_,.22),r=tom(R_,.50),R=tom(R_,.80),o=tom(O_,.30),O=tom(O_,.58),Y=tom(O_,.95),k=K_,**k)
PAL=dict(iron={**nums(FERRO),**pal(VERM,OUR)},
 copper={**nums(COB),**pal(VERM,OUR),'b':tom(VID,.45),'w':tom(VID,1)},
 golden={**pal(VEL,OUR),'c':tom(CRE,.75),'b':tom(VID,.7)},
 diamond={**nums(CRI),**pal(CORT,FAIXA),'w':tom(CRI,1),'g':tom(ACO,.25),'G':tom(ACO,.60)},
 netherite={**pal(LACA,ORO),'g':tom(LAM,.45),'G':tom(LAM,.80),'d':tom(LAM,.35)})
LADO=dict(
 iron='.rrrrrrrr.|4555555554|3444r44435|3344r44435|33rrrrr435|3333r33435|3333r33435|5454545454|2222222222|3333333323|2222222212',
 copper='...4554...|4444444444|4445555444|445bbww544|435bwwb534|335wwbb533|335wbbb533|3335555333|5454545454|1111111111|3322222233',
 golden='....YY....|RRRrYORRRR|rRrrOOrrRr|OrrOrrOrrO|OOrOOOOrOO|YYYYYYYYYY|OrrObbOrrO|OOOOOOOOOO|qrqqrqqrqr|qqrqqrqqrq|cckcckcckc',
 diamond='..GGGGGG..|gGGGGGGGGg|OOOOOOOOOO|44333354w5|333335w533|33335w5334|3335w53344|oooooooooo|rqrrqrrqrr|rqrrqrrqrr|oooooooooo',
 netherite='...ROOR...|.RRrRRrRR.|RRrRRrRRrR|RrrRrrRrrR|rrqrrqrrqr|OOOOOOOOOO|GGGGGGGGGG|grggrggrgg|GGGGGGGGGG|grggrggrgg|dddddddddd')
FRENTE=dict(
 iron='.....rr.....|344445544443|344445544443|555555555555|4kkkk55kkkk4|555555555555|344445544443|34k4k55k4k43|344445544443|33k3k55k3k33|222233332222',
 copper='....4554....|344444444443|344555555443|345bbbwwb543|445bbwwbb544|345bwwbbb543|335wwbbbb533|335wbbbbb533|333555555333|545454454545|222222222222',
 golden='.....cc.....|.RRRRYYRRRR.|RRrrrOOrrrRR|OrrrrOOrrrrO|OrrOrOOrOrrO|OOrOOOOOOrOO|YYYYYYYYYYYY|ObbOrrrrObbO|OOOOOOOOOOOO|qrqqrqqrqqrq|cckcccccckcc',
 diamond='..GGGGGGGG..|.GGGGGGGGGG.|gggggwwggggg|OOOOwwwwOOOO|ooooowwooooo|433334433334|4kkk4554kkk4|3kkk4554kkk3|3kkk3443kkk3|oooooooooooo|rqrrqrrqrrqr',
 netherite='.O...RR...O.|OO.RRRRRR.OO|OORRrRRrRROO|rOOrRRRRrOOr|rrOOrOOrOOrr|qrrOOOOOOrrq|OOOOOOOOOOOO|GGGGGGGGGGGG|grggrggrggrg|GGGGGGGGGGGG|grggrggrggrg')
CABECA=['MMMm.','MkMmm','MMMm.','lMmmm','ll.m.']
def icone(op,mat):
    r=np.random.default_rng(3);o=np.zeros((16,16,4),np.uint8);P=PAL[mat]
    def poe(x,y,L):
        L=np.array(L,float).copy()
        if tuple(L)!=tuple(K_): L[0]+=.018*(6-y)/6+r.normal(0,.007)
        L[0]=max(L[0],.305);o[y,x]=[*np.clip(np.rint(rgb(L.reshape(1,3))[0]),0,255),255]
    des=(LADO if op==14 else FRENTE)[mat].split('|');x0=0 if op==14 else 2;c=5 if op==14 else 8
    for y in(12,13):
        for x in(c-1,c): poe(x,y,MAD[0])
    for x in range(c-3,c+3): poe(x,14,MAD[0])
    for j,l in enumerate(des):
        for i,ch in enumerate(l):
            if ch!='.': poe(x0+i,1+j,P[ch])
    if op==14:
        for j,l in enumerate(CABECA):
            for i,ch in enumerate(l):
                if ch!='.': poe(10+i,7+j,K_ if ch=='k' else {'M':MAD[2],'m':MAD[3],'l':MAD[1]}[ch])
        if mat=='netherite':
            for x,y in((10,4),(11,3),(11,2)): poe(x,y,P['Y'])
    return o
MATS=['copper','iron','golden','diamond','netherite']
if __name__=='__main__':
    for op in(14,15):
        for m in MATS: Image.fromarray(icone(op,m)).save(f'icone-{op}-{m}.png')
    F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1560,1080;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    G_='/home/user/good-mornig-craft-new-day/'+A_
    inv=Image.open(G_+'gui/container/inventory.png').convert('RGBA')
    def linha(y,ims,k):
        s=inv.crop((6,82,6+18*len(ims)+2,102)).copy();s=s.resize((s.width*k,20*k),0);x0=(W-s.width)//2;o.paste(s,(x0,y),s)
        for i,m in enumerate(ims):
            m=m.convert('RGBA').resize((16*k,16*k),0);o.paste(m,(x0+(2+18*i)*k,y+2*k),m)
    ic=lambda op:[Image.open(f'icone-{op}-{m}.png') for m in MATS]
    for y,op,t in((30,14,'14  bichinho no cavalete'),(440,15,'15  só o chapéu')):
        d.text((W//2,y+20),t,font=F(27),fill='white',anchor='mm');linha(y+50,ic(op),15)
    d.text((W//2,870),'tamanho menor, com as nossas armaduras de cavalo ao lado',font=F(17,0),fill='#E4EEF0',anchor='mm')
    cav=[Image.open(G_+f'item/{m}_horse_armor.png') for m in('iron','golden','diamond')]
    def mini(x,ims,k=4):
        s=inv.crop((6,82,6+18*len(ims)+2,102)).resize(((18*len(ims)+2)*k,20*k),0);o.paste(s,(x,920),s)
        for i,m in enumerate(ims): m=m.convert('RGBA').resize((16*k,16*k),0);o.paste(m,(x+(2+18*i)*k,920+2*k),m)
    mini(180,ic(14)+cav);mini(800,ic(15)+cav)
    o.save('icones-rodada1.png')
