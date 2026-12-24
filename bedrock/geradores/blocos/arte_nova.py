"""Arte nova: blocos que so o Bedrock tem ou que a GM ainda nao tinha. Toda cor sai de pixels da GM."""
from gm_tools import rampa as _r
def rampa(a,n=7):return _r(a.astype(float),n)
import numpy as np
def criar(M):
    b,q,tex,van,vazio,cola,rmp,pinta,cor,fechar,tinta=[M[k] for k in 'b q tex van vazio cola rmp pinta cor fechar tinta'.split()]
    S={}
    def des(linhas,pal,x=0,y=0,base=None):
        """desenho por letras; '.' = nada"""
        a=vazio() if base is None else base
        for j,l in enumerate(linhas):
            for i,c in enumerate(l):
                if c in pal and 0<=y+j<a.shape[0] and 0<=x+i<a.shape[1]:a[y+j,x+i]=pal[c]
        return a
    def moldura(base,arte,w=2):
        o=base.copy();o[w:-w,w:-w]=arte[w:-w,w:-w];return o
    lima,verm,azul,ouro,ferro=rmp('lime_wool'),rmp('red_wool'),rmp('light_blue_wool'),rmp('gold_block'),rmp('iron_block')
    aur=rmp('yellow_wool')
    # --- jardim ---
    f=q('fern')                       # arbusto: trevos da samambaia em moita, cinza (o jogo tinge)
    a=vazio();topo=f[:9]
    for x,y in((-4,6),(4,6),(0,2)):
        for j in range(9):
            for i in range(16):
                if topo[j,i,3] and 0<=x+i<16 and y+j<16:a[y+j,x+i]=topo[j,i]
    a[14:,7:9]=f[14:,7:9]
    m=a[...,3]>0;a[m,:3]=np.repeat(a[m][:,:3].mean(-1,keepdims=True).astype(np.uint8),3,1);S['bush']=a
    d=q('dandelion').copy();lab=d[...,:3].astype(int);m=(d[...,3]>0)&(np.arange(16)[:,None]<13)
    S['golden_dandelion']=d.copy();S['golden_dandelion'][m]=pinta(d,ouro,1.3)[m]
    folha=q('dark_oak_leaves');S['pale_oak_leaves']=pinta(folha,rmp('pale_moss_block'),1.1);S['pale_oak_leaves_opaque']=fechar(S['pale_oak_leaves'])
    pp=q('pink_petals');w=pinta(pp,aur,1.);br=pinta(pp,rmp('white_wool'),1.)
    w[:8,8:]=br[:8,8:];w[8:,:8]=br[8:,:8]                 # flores amarelas e brancas alternadas, miolo ambar
    S['wildflowers']=w;S['wildflowers_stem']=b('pink_petals_stem')
    t=q('allium').copy();m=(t[...,3]>0)&(t[...,2].astype(int)>t[...,1]);S['flower_paeonia']=t.copy();S['flower_paeonia'][m]=pinta(t,rmp('pink_wool'))[m]
    t=q('poppy').copy();v=t[...,:3].astype(int);m=(t[...,3]>0)&(v[...,0]>v[...,1]*1.6)
    r=t.copy();r[~m,3]=0;S['flower_rose_blue']=t.copy();S['flower_rose_blue'][m]=pinta(r,azul,1.)[m]
    # --- madeira ---
    p=b('poplar_shelf').copy();L=p[...,:3].astype(int);marrom=(L[...,0]-L[...,2])>25
    def parte(m,rp):
        z=p.copy();z[~m,3]=0;return pinta(z,rp,1.1)
    s=parte(~marrom,rmp('pale_oak_planks'));esc=parte(marrom,rmp('pale_oak_log'));s[marrom]=esc[marrom];s[...,3]=255;tr=cor(rmp('pale_oak_door_top'),1);tc=cor(rmp('pale_oak_door_top'),4)
    for y,x0,x1 in((7,0,16),(20,0,32),(28,0,32)):         # travessa: vira a janelinha da porta de vitrine
        s[y,x0:x1]=np.where(marrom[y,x0:x1,None],tr,s[y,x0:x1]);s[y-1,x0:x1]=np.where(marrom[y-1,x0:x1,None],tc,s[y-1,x0:x1])
    S['pale_oak_shelf']=s
    por=q('poplar_door_top');a=q('poplar_door_bottom').copy()   # alcapao do choupo: a folha vazada da porta
    a=por.copy();lim=q('poplar_door_bottom');a[:, :2]=lim[8:9,2:3];a[:,14:]=lim[8:9,2:3]
    a[13:]=lim[13:];a[13:,:1]=lim[14,3];a[0:2]=lim[8:10];a[:2,:1]=lim[8,3];S['poplar_trapdoor']=a
    # --- Bedrock: criativo e educacao ---
    S['border']=moldura(pinta(q('polished_andesite'),verm,1.5),pinta(q('smooth_stone'),verm,.6))
    tab=pinta(q('oak_planks'),rmp('oak_planks'),.6)
    V={'a':cor(lima,1),'b':cor(lima,3),'c':cor(lima,5)}
    S['build_allow']=des(['........cb','.......cbb','......cbb.','cb...cbba.','bbb.cbba..','.bbbbba...','..bbba....','...ba.....'],V,3,4,moldura(q('stripped_oak_log'),tab))
    X={'a':cor(verm,1),'b':cor(verm,3),'c':cor(verm,5)}
    S['build_deny']=des(['cb.....cb.','bbb...cbb.','.bbb.cbb..','..bbbbb...','...bbb....','..cbbbb...','.cbb.bbb..','cbb...bbb.','bb.....ba.'],X,3,4,moldura(q('polished_andesite'),q('smooth_stone')))
    dk=q('dark_oak_planks');pr=rmp('black_concrete');cz=rmp('smooth_stone');cour=rmp('brown_wool')
    P={'0':cor(pr,1),'1':cor(pr,4),'2':cor(cz,3),'3':cor(cz,6),'g':cor(ouro,3),'G':cor(ouro,5),'z':cor(azul,2),'Z':cor(azul,5),'v':cor(verm,3)}
    corpo=moldura(q('stripped_dark_oak_log'),dk,1)
    S['camera_front']=des(['..gGGGg..','.g11111g.','g1zzzzz1g','G1zZZzz1G','G1zZzzz1G','G1zzzzz1G','g1zzzzz1g','.g11111g.','..gGGGg..'],P,3,4,corpo.copy())
    S['camera_front'][1:3,2:5]=P['3'];S['camera_front'][1:3,12:14]=P['v']
    S['camera_back']=des(['gGGGGGGGGg','g11111111g','g1zzzzzZ1g','g1zzzzZZ1g','g1zzzzzz1g','g11111111g','gGGGGGGGGg'],P,3,2,corpo.copy())
    S['camera_back'][11:14,7:9]=P['3'];S['camera_back'][13,7:9]=P['2']
    fole=pinta(q('black_wool'),rmp('black_wool'),.5)     # fole de couro em pregas
    for x in range(16):fole[:,x,:3]=np.clip(fole[:,x,:3]*([.82,1.,1.22,1.05][x%4]),0,255)
    S['camera_side']=moldura(corpo,fole,2);S['camera_side'][7:9,6:10]=P['g']
    S['camera_top']=moldura(corpo,np.rot90(fole).copy(),2);S['camera_top'][3:6,6:10]=P['3'];S['camera_top'][5,6:10]=P['2'];S['camera_top'][4,7:9]=P['v']
    lava=rampa(q('magma'));S['glowing_obsidian']=pinta(q('obsidian'),lava,2.6)
    base=q('iron_block')
    def reator(r,c,g):
        a=moldura(base,pinta(q('diamond_block'),r,.9),2);o=pinta(q('gold_block'),c,.8);a[5:11,5:11]=o[5:11,5:11];return a
    S['reactor_core_stage_0']=reator(rmp('diamond_block'),ouro,1);S['reactor_core_stage_1']=reator(verm,lava,1);S['reactor_core_stage_2']=reator(rmp('obsidian'),rmp('crying_obsidian'),1)
    ped=q('stonecutter_bottom');sr=q('stonecutter_saw');S['stonecutter_bottom']=ped
    ys=np.where(sr[...,3].any(1))[0];h=sr[ys[0]:ys[-1]+1];n=len(h)
    d2=np.concatenate([h,h[::-1]]);S['stonecutter_top']=q('stonecutter_top')
    lado=ped.copy();lado[9:]=q('stonecutter_side')[9:];S['stonecutter_other_side']=lado
    k=(16-len(d2))//2;S['stonecutter_side']=cola(ped.copy(),d2,0,max(0,k));S['stonecutter_side'][7:9,7:9]=cor(cz,0)
    carv=q('chiseled_tuff');sc=pinta(carv,rmp('warped_nylium'),1.2)   # rosto entalhado, primo do rosto da areia das almas
    pal=rmp('warped_nylium');E={'e':cor(pal,0),'c':cor(pal,6),'m':cor(pal,3)}
    liso=pinta(q('smooth_stone'),pal,.7);sc=moldura(sc,liso,2)
    S['chiseled_soulshale']=des(['.cccccccc.','eeee..eeee','.eee..eee.','..e.cc.e..','....cm....','....em....','..........','.eeeeeeee.','..cccccc..'],E,3,4,sc)
    S['missing_tile']=b('dirt_worm1')
    a=vazio();c=cor(azul,4);c2=cor(azul,6)                 # ar: cantinhos de bolha
    for x,y in((5,5),(10,5),(5,10),(10,10)):a[y,x]=c
    for x,y in((6,4),(9,4),(6,11),(9,11),(4,6),(4,9),(11,6),(11,9)):a[y,x]=c
    a[6,6]=c2;S['structure_air']=a
    # --- coluna de bolhas: as bolhinhas das particulas GM subindo ---
    part=lambda n:tex('particle/'+n)
    def corta(a):
        ys,xs=np.where(a[...,3]>0);return a[ys.min():ys.max()+1,xs.min():xs.max()+1]
    bg,bp,es=corta(part('gm_bolha_m')),corta(part('gm_bolha_p')),[corta(part(f'gm_estouro_{i}')) for i in range(3)]
    def meia(a,t):
        i=(np.arange(t)*a.shape[0]/t).astype(int);j=(np.arange(t)*a.shape[1]/t).astype(int);return a[i][:,j]
    def enrola(a,s,x,y):
        for j in range(s.shape[0]):
            for i in range(s.shape[1]):
                if s[j,i,3]:a[(y+j)%a.shape[0],(x+i)%a.shape[1]]=s[j,i]
    for k,l in enumerate('abcdefgh'):
        g=np.random.default_rng(40+k);bol=[(bg if g.random()<.5 else bp,int(g.integers(0,32)),int(g.integers(0,32))) for _ in range(3)];qs=[]
        for t in range(32):
            a=vazio(32,32)
            for i,(s,x,y) in enumerate(bol):enrola(a,s,x+round(np.sin((t/32+i/3)*2*np.pi)),y-t)
            qs.append(a)
        S['bubble_column_outer_'+l]=np.concatenate(qs)
    for k,l in enumerate('ab'):
        g=np.random.default_rng(60+k);bol=[(int(g.integers(0,16)),int(g.integers(0,16))) for _ in range(2)];v=van('bubble_column_inner_'+l);N=v.shape[0]//16;qs=[]
        for t in range(N):
            a=vazio()
            for x,y in bol:enrola(a,bp,x,y-round(t*32/N))
            qs.append(a)
        S['bubble_column_inner_'+l]=np.concatenate(qs)
    for k,l in enumerate('abcd'):
        for nome,rev in(('up',False),('down',True)):
            v=van(f'bubble_column_{nome}_top_{l}');N=v.shape[0]//16;g=np.random.default_rng(80+k+10*rev);bol=[(int(g.integers(3,13)),int(g.integers(3,13)),int(g.integers(0,N))) for _ in range(4)];qs=[]
            for t in range(N):
                a=vazio()
                for x,y,f0 in bol:                       # nasce pequena, cresce e estoura (descendo: ao contrario)
                    e=((t+f0)%N)/N;e=1-e if rev else e
                    s=bp if e<.35 else meia(bg,5) if e<.7 else meia(es[0],7) if e<.88 else None
                    if s is not None:enrola(a,s,x-s.shape[1]//2,y-s.shape[0]//2)
                qs.append(a)
            S[f'bubble_column_{nome}_top_{l}']=np.concatenate(qs)
    return S
