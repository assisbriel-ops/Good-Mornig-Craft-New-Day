"""Desenhos novos no estilo GM: o que o Bedrock tem e o Java 1.21.1 (ou a pasta proximas/) não tinha. Toda cor sai de pixel da GM."""
from base import *
W=lambda c:{k:v for k,v in dict(white='BABABA D5D5D5 EEEEEE',light_gray='777777 959595 B0B0B0',gray='444444 626262 7C7C7C',black='1D1D1D 343434 4E4E4E',brown='59340D 84531F A57037',red='701818 A22C2C C64343',orange='864719 BD6C30 DF8A4C',yellow='CE8601 D89F11 E0B32A',lime='566510 7F9521 9FB736',green='2C4E0C 48751D 629533',cyan='246A4A 3D9C71 56BF8F',light_blue='2862AD 5188CF 73A5E5',blue='2C4885 4B6CB2 6B8BD0',purple='532DA6 7752C7 9373DE',magenta='A64FAF C873D0 DD90E6',pink='E36F6F ED9494 F5B4B4').items()}[c].split()
CORES='white light_gray gray black brown red orange yellow lime green cyan light_blue blue purple magenta pink'.split()
def h(c):return '%02X%02X%02X'%tuple(int(round(float(v))) for v in c[:3])
def rh(r):return [h(c) for c in rgb(r)]
COBRE=rampa_de(gm('item/copper_ingot'),gm('block/copper_block'),n=9)

# ---------- armadura de cobre: o inventor (touca, óculos, avental e engrenagem), nas cores da armadura vestida ----------
def pal_inventor():
    v=gm('entity/equipment/humanoid/copper')
    f=lambda lo,hi,c0,c1:(lambda p:(lambda o:(o[:,0]>lo)&(o[:,0]<hi)&(np.hypot(o[:,1],o[:,2])>c0)&(np.hypot(o[:,1],o[:,2])<c1))(oklab(p)))
    couro=rh(rampa_de(v[:32],n=6,f=lambda p:(lambda L,C,H:(L<.6)&(H>45)&(H<95))(oklab(p)[:,0],0,np.degrees(np.arctan2(oklab(p)[:,2],oklab(p)[:,1])))))
    pano=rh(rampa_de(v[16:],n=6,f=lambda p:(oklab(p)[:,0]>.72)&(np.degrees(np.arctan2(oklab(p)[:,2],oklab(p)[:,1]))>65)))
    c=rh(COBRE);vid=rh(rampa_de(v[:16],n=3,f=lambda p:(p[:,2]>p[:,0]+15)))
    return dict(D=couro[0],d=couro[1],m=couro[2],b=couro[3],l=couro[5],t=pano[0],S=pano[3],s=pano[5],k=c[1],c=c[5],C=c[8],h=couro[0],g=vid[1],G=vid[2])
INV=dict(copper_helmet='''
................
................
................
.....lbbbbm.....
....lbbbbbbm....
...lbbbbbbbbm...
...bCCcmmCCcm...
..DCGgcDDCGgcD..
..DCggkDDCggkD..
...mckkddckkm...
...bbd....dbb...
...bmd....dbm...
...mc......cm...
................
................
................''',copper_chestplate='''
................
................
..sSd......dSt..
.sSSdSt..tSdSSt.
.sSSdSSttSSdSSt.
.sStdbbbbbbdtSt.
.ttt.lbCCbm.ttt.
....slCkkCmt....
....sCkhhkCt....
....SlCkkCmt....
....SlbCCbmt....
....dddccddd....
....tlbbbbmt....
.....bbmmmm.....
................
................''',copper_leggings='''
................
................
....dddccddd....
....lbbbbbbm....
....lbbbbbbm....
....lbbmbbbm....
....lbmddbbm....
....lbm..lbm....
....cCk..cCk....
....cck..cck....
....lbm..lbm....
....lbm..lbm....
....bmm..bmm....
................
................
................''',copper_boots='''
................
................
................
................
................
................
..lbbm....lbbm..
..cCck....cCck..
..lbbm....lbbm..
..bbbm....bbbm..
.lbbbbm..lbbbbm.
.bbbbmm..bbbbmm.
.DDDDDD..DDDDDD.
................
................
................''')
def inventor():
    p=pal_inventor();return {n:grao(grade(t,p),.008,i) for i,(n,t) in enumerate(INV.items())}

# ---------- cavalo de cobre: o cavalete da GM, com manta de couro e medalhão ----------
def cavalo_cobre():
    a=gm('item/diamond_horse_armor');o=a.astype(float);L,C,H=lch(a.astype(float));m=a[...,3]>0
    azul=m&(H>170)&(H<290)&(C>.02);verm=m&((H<35)|(H>340))&(C>.05)
    p=pal_inventor();o=repinta(a,COBRE[2:],azul);o=repinta(o,oklab(np.array([hx(p[k]) for k in'Ddmbl'])),verm)
    y,x=np.nonzero(verm);cy,cx=int(round(y.mean())),int(round(x.mean()))
    for dy,dx,k in((0,0,'C'),(0,1,'c'),(1,0,'c'),(1,1,'k')):o[cy+dy-1,cx+dx,:3]=hx(p[k])
    return o

# ---------- madeira ----------
def de_madeira(nome,mad,escuro=.0):
    a=gm('item/oak_'+nome);L,C,H=lch(a.astype(float));m=(a[...,3]>0)&(C>.025)&(H>40)&(H<100)
    r=rampa_de(gm(f'block/{mad}_planks'),n=9);txt=m&(L<.40) if 'sign' in nome else np.zeros_like(m)
    o=repinta(a,r,m&~txt)
    if txt.any():                                    # letras: a casca da madeira, só mais escura
        e=r[:3].copy();e[:,0]=[.36,.40,.44];e[:,1:]*=1.2;o=repinta(o,e,txt)
    if 'boat' in nome:                               # barco: casco com sombra, para não virar um bloco branco só
        y=np.arange(16)[:,None]*np.ones(16);s=m&(y>=10);l=oklab(o[s][:,:3]);l[:,0]-=.10;o[s,:3]=rgb(l)
    return o

# ---------- mapas ----------
N='29221AD9';S='00000066'
DEC=dict(abandoned_camp=('''
........
...nn...
..nwsn..
.nwwssn.
.nwkkson
nwwkkssn
nwskkstn
.nnnnnno''','block/white_wool'),ancient_city=('''
........
.nnnnnn.
naaaaabn
nakkkkbn
nakeekbn
nckkkkcn
naabbbbn
.nnnnnno''',0),desert_pyramid=('''
........
nnn..nnn
npqnnpqn
nrqpprqn
npppqqqn
nppkkqqn
nppkkqqn
.nnnnnno''',0),mineshaft=('''
........
.nnnnnn.
nkikkikn
nvivvivn
nkikkikn
nuiuuiun
nkikkikn
.nnnnnno''',0),warm_ocean_ruins=('''
........
..nnn...
.npqqn..
.npqqnnn
npqqqrqn
npkkqrqn
nakkxaxn
.nnnnnno''',0))
def decoracoes():
    sand=rh(rampa_de(gm('block/sandstone_top'),n=5));ver=W('orange');ard=rh(rampa_de(gm('block/deepslate_tiles'),n=5));sk=rh(rampa_de(gm('particle/soul_fire_flame'),n=3))
    mad=rh(rampa_de(gm('block/oak_planks'),n=5));fer=rh(rampa_de(gm('item/iron_ingot'),n=3));aq=W('light_blue');lona=rh(rampa_de(gm('block/white_wool'),n=5));sc=rh(rampa_de(q1(gm('block/sculk')),n=5))
    P=dict(abandoned_camp=dict(w=lona[4],s=lona[1],t='B0B0B0',k=mad[0]),ancient_city=dict(a=ard[4],b=ard[2],k=ard[0],c=W('cyan')[2],e=W('cyan')[1]),desert_pyramid=dict(p=sand[4],q=sand[1],r=ver[2],k='968072'),mineshaft=dict(v=mad[4],u=mad[1],k='4A3A2A',i=fer[2]),warm_ocean_ruins=dict(p=sand[4],q=sand[1],r='ED9494',k='968072',a=aq[2],x=aq[1]))
    o={}
    for n,(t,_) in DEC.items():
        t=t.replace('son','sno')if n=='abandoned_camp' else t
        o[n]=grade(t,dict(P[n],n=N,o=S),8,8)
    return o
def papel():
    """filled_map sem o X: cada pixel de nanquim vira o papel vizinho."""
    a=gm('item/filled_map').astype(float);m=a[...,3]>0;esc=m&(oklab(a[...,:3])[...,0]<.42);esc[:3]=esc[13:]=False
    b=a.copy();livres=m&~esc
    for y,x in zip(*np.nonzero(esc)):
        c=[(abs(y-j)+abs(x-i),j,i) for j,i in zip(*np.nonzero(livres[4:12])) for j in[j+4]];b[y,x]=a[min(c)[1:]]
    return b
def mapa_com(dec):
    return cola(papel(),dec,4,5)
def mapa_trancado():
    a=gm('item/filled_map').astype(float);m=a[...,3]>0;v=np.pad(m,1);b=m&~(v[:-2,1:-1]&v[2:,1:-1]&v[1:-1,:-2]&v[1:-1,2:])
    return repinta(a,oklab(np.array([hx(c) for c in rh(rampa_de(gm('item/diamond'),n=5))])),b)

# ---------- padrões de estandarte ----------
def padrao(txt):
    a=gm('item/creeper_banner_pattern').astype(float);l=oklab(a[...,:3])[...,0];y=np.arange(16)[:,None]*np.ones(16)
    m=(a[...,3]>0)&(y>=3)&(y<=11);L,C,H=lch(a);tinta=m&((l<.72)|(C>.09));cor=a[tinta&(l<.5)][:,:3];cor=cor[np.argsort(oklab(cor)[:,0])]
    limpo=m&~tinta
    for j,i in zip(*np.nonzero(tinta)):
        c=[(abs(j-q)*1.0+abs(i-p)*1.01,q,p) for q,p in zip(*np.nonzero(limpo))];a[j,i]=a[min(c)[1:]]
    ls=txt.strip('\n').split('\n')
    for j,r in enumerate(ls):
        for i,c in enumerate(r):
            if c!='.':a[4+j,5+i,:3]=cor[{'x':len(cor)//4,'o':len(cor)*3//4}[c]]
    return a
ALVEN='''
xx.xxx
xo.xxo
......
xxxx.x
oxxo.x
......
xx.xxx'''
BORDA='''
xxxxxx
xx.x.x
x....x
xx..xx
x....x
x.x.xx
xxxxxx'''

# ---------- camas: a cama da GM vista de cima, com o travesseiro, a estrela e a moldura ----------
CAMA='''
................
..wWWWWWWWWWWw..
..WppppppppppW..
..WpqqqqqqqqpW..
..WpqqqqqqqrpW..
..WprrrrrrrrpW..
..WaaaaaaaaaaW..
..WbbbbbbbbbcW..
..Wbx*xbbbbbcW..
..Wb*!*bbbbbcW..
..Wbx*xbbbbbcW..
..WbbbbbbbbbcW..
..WcccccccccdW..
..wddddddddddw..
..ww........ww..
................'''
def cama(cor):
    e=gm('entity/bed/'+cor);man=e[29:43,8:22].copy();lm=oklab(man[...,:3].astype(float));md0=np.median(lm.reshape(-1,3),0);man[np.hypot(*(np.moveaxis(lm-md0,-1,0)[1:]))>.045]=0;man[abs(lm[...,0]-md0[0])>.16]=0;r=rh(rampa_de(man,n=7));tr=rh(rampa_de(e[7:13,9:20],n=5))
    md=rh(rampa_de(e[6:22,0:3],n=5,f=lambda p:p[:,0]>p[:,2]+25));est=e[33:41,8:15]
    if cor=='white':r=['A9A9A9','B9B9B9','C6C6C6','D2D2D2','DADADA','E4E4E4','EEEEEE']
    return grao(grade(CAMA,{'W':md[3],'w':md[1],'p':tr[0],'q':tr[4],'r':tr[2],'a':r[6],'b':r[4],'c':r[2],'d':r[0],'x':'FFFFFF' if cor!='white' else 'B0B0B0','*':'EFEFEF' if cor!='white' else 'C4C4C4','!':'C64343' if cor!='red' else '701818'}),.008,CORES.index(cor))
PALHA='''
................
................
...ssssssssss...
..sppppppppppk..
..spqqqqqqqqpk..
..sprrrrrrrrpk..
..sHhshHhshHhk..
.shhHhkhhHhkhks.
..kHhshHhshHhk..
..shkhhHhkhhHk..
.shHhshhHhshhks.
..shhHhkhhHhkk..
..khHhshHhshks..
...kkskkskkkk...
..k...k..k...k..
................'''
def cama_palha():
    s=rh(rampa_de(gm('block/straw_bed_particle')[1:15,3:13],n=9));s[0],s[2]=[h(rgb(oklab(hx(s[0]))-np.array([d,0,0]))) for d in(.16,.08)];e=gm('block/straw_bed');t=rh(rampa_de(e[0:7],n=5))
    return grade(PALHA,dict(k=s[0],s=s[2],h=s[5],H=s[8],p=t[1],q=t[4],r=t[2]))

# ---------- arreios do ghast: cada chapéu da GM de frente ----------
def arreio(cor):
    e=gm(f'entity/equipment/happy_ghast_body/{cor}_harness').astype(float);o=np.zeros((16,16,4))
    def red(b,hh,ww):                               # redução por área em oklab, só com o que é opaco
        H,Wd=b.shape[:2];r=np.zeros((hh,ww,4))
        for y in range(hh):
            for x in range(ww):
                c=b[H*y//hh:max(H*(y+1)//hh,H*y//hh+1),Wd*x//ww:max(Wd*(x+1)//ww,Wd*x//ww+1)].reshape(-1,4);op=c[c[:,3]>127]
                if len(op)*2>=len(c):r[y,x,:3]=rgb(oklab(op[:,:3]).mean(0));r[y,x,3]=255
        return r
    topo=red(e[0:32,32:64],4,12);fr=red(e[32:62,32:64],8,14);lat=e[32:62,0:32]
    for y in range(4):                               # tampo em perspectiva: estreita para cima
        rec=max(0,2-y);o[2+y,2+rec:14-rec]=topo[y,rec:12-rec]
    o[6:14,1:15]=fr
    ab=red(lat,8,8)                                  # abas de orelha
    for y in range(3,8):
        if ab[y,:,3].any():
            for k,x in enumerate(range(1,4)):
                q=ab[y,[2,3,5][k]]
                if q[3] and not o[6+y,x,3]:o[6+y,x]=q;o[6+y,15-x]=q
    t=o[2:6];s=t[...,3]>0
    if s.any():l=oklab(t[s][:,:3]);l[:,0]+=.03;t[s,:3]=rgb(l)
    oc=e[70:85,2:46] if e[70:85].any() else e[32:41,36:60];ys,xs=np.nonzero(oc[...,3]);oc=oc[ys.min():ys.max()+1,xs.min():xs.max()+1]
    return o,oc
OCULOS=dict(                                         # lente (L,l), aro (A), desenhados na forma de cada par da GM
 redondo=['.AAA..AAA.','ALlAAAALlA','AllA..AllA','.AAA..AAA.'],quadrado=['AAAAAAAAAA','ALlAAAALlA','AllA..AllA','AAAA..AAAA'],mascara=['AAAAAAAAAA','ALLllllllA','AllllllllA','.AAl..lAA.'],
 coracao=['A.A.AA.A.A','ALAlAAlALA','.AlA..AlA.','..A....A..'],meia=['AAAAAAAAAA','ALlA..ALlA','.AA....AA.'],monoculo=['.AAA......','ALLA......','AllA......','.AAA.A....','....A.....'])
FORMA=dict(black='quadrado',blue='redondo',brown='redondo',cyan='redondo',gray='monoculo',green='quadrado',light_blue='redondo',light_gray='quadrado',lime='mascara',magenta='redondo',orange='mascara',pink='coracao',purple='meia',red='redondo',white='redondo',yellow='mascara')
def arreio_pronto(cor):
    o,oc=arreio(cor);p=oc[oc[...,3]>0][:,:3];l=oklab(p);i=np.argsort(l[:,0]);H,Wd=oc.shape[:2]
    if cor=='gray':aro=hx('D9A83A');len1,len2=hx('F0F0F0'),hx('DCE4EA')
    else:
        cen=oc[H//3:H-H//3,Wd//2-Wd//4-3:Wd//2-Wd//4+4].reshape(-1,4) if cor not in('lime','orange','yellow') else oc[H//4:H//2,Wd//4:Wd*3//4].reshape(-1,4)
        cen=cen[cen[:,3]>0][:,:3];aro=np.median(p[i[:max(3,len(i)//4)]],0)
        if len(cen)<4:len1=len2=None                 # aro vazado
        else:cl=cen[np.argsort(oklab(cen)[:,0])];len1,len2=cl[int(len(cl)*.9)],cl[int(len(cl)*.4)]
        if cor in('red','light_blue'):len1=len2=None;aro=np.median(p,0)
        if cor in('red','purple'):aro=hx('D9A83A')
        if cor=='white':aro=hx('C48A18')
        if cor=='blue':aro,len1,len2=hx('B37A14'),hx('FAD079'),hx('E59F2A')
        if cor=='brown':aro=hx('A97B2B')
        if cor=='pink':aro=hx('C64343')
    f=OCULOS[FORMA[cor]]
    y0=9 if cor!='white' else 10
    for y,r in enumerate(f):
        for x,c in enumerate(r):
            if c=='.':continue
            v=aro if c=='A' else (len1 if c=='L' else len2)
            if v is None:continue
            o[y0+y,3+x,:3]=v;o[y0+y,3+x,3]=255
    if cor=='red':                                   # o pompom do gorro
        for y,x,c in((8,13,'EDE6D6'),(8,14,'E2DAC8'),(9,12,'F2ECDE'),(9,13,'F2ECDE'),(9,14,'E2DAC8'),(9,15,'CFC5AE'),(10,13,'E2DAC8'),(10,14,'CFC5AE')):o[y,x]=[*hx(c),255]
    return o

# ---------- educação e sobras ----------
def lousa(w,hh,pe):
    a=vazio();md=rh(rampa_de(gm('block/oak_planks'),n=5));ar=rh(rampa_de(gm('block/deepslate'),n=5));x0=(16-w)//2;y0=(16-hh-pe)//2
    for y in range(hh):
        for x in range(w):
            bd=y in(0,hh-1) or x in(0,w-1);c=(md[4] if y==0 else md[1] if y==hh-1 else md[3]) if bd else ar[2 if (y+x)%5 else 3];a[y0+y,x0+x]=[*hx(c),255]
    for y in range(2,hh-2,2):
        for x in range(2,w-2):
            if (x*3+y*5)%7 not in(0,1):a[y0+y,x0+x,:3]=hx('D5D5D5' if (x+y)%3 else 'B0B0B0')
    for y in range(pe):
        for x in(7,8):a[y0+hh+y,x,:]=[*hx(md[1] if x==7 else md[2]),255]
    return a
def portfolio():
    a=gm('item/book').astype(float)
    for y,r in enumerate(['wwwwww','wggGGw','wgyGGw','wnnnnw','wwwwww','wwwwww']):
        for x,c in enumerate(r):a[4+y,3+x,:3]=hx({'w':'EEE8D8','g':'73A5E5','G':'8FBBF0','y':'E0B32A','n':'629533'}[c])
    return a
ALJAVA='''
................
............f...
.........f.fFf..
........fFfFFf..
.........FfFf...
........aFFAf...
.......abbAAc...
......abbbAc....
.....abbbbc.....
....abbbbc......
...abtbbc.......
...bbbbc........
..abbbc.........
...ccc..........
................
................'''
def aljava():
    c=rh(rampa_de(gm('item/saddle'),n=6,f=lambda p:p[:,0]>p[:,2]+20));return grade(ALJAVA,dict(a=c[5],b=c[3],c=c[1],A=c[2],t='D9A83A',f='D5D5D5',F='EEEEEE'))
def rubi():return repinta(gm('item/emerald'),rampa_de(gm('block/red_wool'),gm('particle/heart'),n=9,f=lambda p:(p[:,0]>p[:,1]*1.7)))
DIG={'0':'757','1':'262','2':'0','3':'0'}
NUM={'0':['###','#.#','#.#','#.#','###'],'1':['.#.','##.','.#.','.#.','###'],'2':['###','..#','###','#..','###'],'3':['###','..#','.##','..#','###'],'4':['#.#','#.#','###','..#','..#'],'5':['###','#..','###','..#','###'],'6':['###','#..','###','#.#','###'],'7':['###','..#','..#','.#.','.#.'],'8':['###','#.#','###','#.#','###'],'9':['###','#.#','###','..#','###']}
def luz(i):
    a=np.kron(gm(f'item/light_{i:02d}'),np.ones((2,2,1))).astype(float)
    for sx,sy,c in((1,1,hx('3B3428')),(0,0,hx('FFF4D6'))):
        for k,d in enumerate(str(i)):
            for y,r in enumerate(NUM[d]):
                for x,t in enumerate(r):
                    if t=='#':a[1+y+sy,1+k*4+x+sx]=[*c,255]
    return a
def flores_do_campo():
    """pink_petals GM com cada tufo na cor de uma flor do campo: amarela e branca."""
    a=gm('item/pink_petals');m=a[...,3]>0;o=a.astype(float);vis=np.zeros_like(m);k=0
    am=rampa_de(gm('item/yellow_dye'),gm('block/yellow_wool'),n=7,f=lambda p:p[:,0]>p[:,2]*1.8);br=rampa_de(gm('block/white_wool'),n=7)
    for y,x in zip(*np.nonzero(m)):
        if vis[y,x]:continue
        f=[(y,x)];g=np.zeros_like(m)
        while f:
            j,i=f.pop()
            if 0<=j<16 and 0<=i<16 and m[j,i] and not vis[j,i]:vis[j,i]=g[j,i]=True;f+=[(j+dj,i+di) for dj in(-1,0,1) for di in(-1,0,1)]
        o=repinta(o,am if k%2==0 else br,g)
        if g.sum()>6:
            yy,xx=np.nonzero(g);o[int(round(yy.mean())),int(round(xx.mean())),:3]=hx('E0B32A') if k%2 else hx('BD6C30')
        k+=1
    return o

# ---------- armadura de bebê no cobre: a mesma fantasia do adulto, face por face, no molde do bebê ----------
def faces(uv,w,hh,d):
    u,v=uv;return dict(cima=(u+d,v,w,d),baixo=(u+d+w,v,w,d),dir=(u,v+d,d,hh),frente=(u+d,v+d,w,hh),esq=(u+d+w,v+d,d,hh),tras=(u+d+w+d,v+d,w,hh))
def cobre_bebe():
    c1=gm('entity/equipment/humanoid/copper').astype(float);c2=gm('entity/equipment/humanoid_leggings/copper').astype(float);o=np.zeros((64,64,4));p=pal_inventor()
    def passa(src,fa,fb,lin=None):
        for k in fa:
            x,y,w,hh=fa[k];X,Y,WW,HH=fb[k];s=src[y:y+hh,x:x+w]
            for j in range(HH):
                jj=lin[j] if lin and k not in('cima','baixo') else int((j+.5)*hh/HH)
                for i in range(WW):
                    q=s[jj,int((i+.5)*w/WW)]
                    if q[3]>127:o[Y+j,X+i]=q
    hf=faces((0,0),9,8,8)
    passa(c1,faces((0,0),8,8,8),hf);passa(c1,faces((32,0),8,8,8),hf)
    b=faces((0,17),6,5,3);passa(c1,faces((16,16),8,12,4),b,[0,2,4,6,9])
    x,y,_,_=b['frente']                              # peito: engrenagem pequena no avental, centrada
    for j,r in enumerate(('sdSSds','SbbbbS','SbCcbS','SbckbS','dddddd')):
        for i,c in enumerate(r):o[y+j,x+i]=[*hx(p[c]),255]
    for uv in((30,25),(30,17)):passa(c1,faces((40,16),4,12,4),faces(uv,2,5,3),[0,1,2,3,4])
    passa(c2,faces((16,16),8,12,4),faces((0,33),6,5,3),[3,5,7,9,11])
    for uv in((18,17),(18,24)):passa(c2,faces((0,16),4,12,4),faces(uv,3,4,3),[1,4,6,8])
    for uv in((0,25),(0,29)):
        f=faces(uv,3,1,3)
        for k in('dir','frente','esq','tras'):
            X,Y,WW,HH=f[k];o[Y:Y+HH,X:X+WW]=[*hx(p['k' if k=='frente' else 'd']),255]
        X,Y,WW,HH=f['baixo'];o[Y:Y+HH,X:X+WW]=[*hx(p['D']),255]
    return o
