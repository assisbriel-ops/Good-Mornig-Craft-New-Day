"""Zumbi congelado (frostbite, 26.4), adulto: 1 zumbi da GM congelado, 2 explorador polar, 3 homem das cavernas.
Rodar de dentro do repositorio. Pinta direto na faixa do atlas: lado direito, frente, lado esquerdo, costas."""
import sys; sys.path[:0]=['/mnt/project-files/bebes/piglins-zumbis','tools']; sys.dont_write_bytecode=True
from moldes import *
OUT='/mnt/project-files/gelo/zumbi-congelado/'; T_='assets/minecraft/textures/'; Z_=T_+'entity/zombie/'
def pal(arq,*ret,f=None):
    p=abrir(arq); ret=ret or[(0,0,p.shape[1],p.shape[0])]
    q=np.concatenate([p[y:y+h,x:x+w].reshape(-1,4) for x,y,w,h in ret]); q=np.unique(q[q[:,3]>128][:,:3],axis=0)
    if f:
        o=oklab(q); q=q[f(o[:,0],np.hypot(o[:,1],o[:,2]),np.degrees(np.arctan2(o[:,2],o[:,1]))%360)]
    return oklab(q)
zc=[(0,8,32,8),(8,0,8,8)]
ICE=pal(T_+'block/packed_ice.png'); SN=pal(T_+'block/snow.png'); GL=pal(T_+'block/ice.png')
SANG=pal(Z_+'zombie.png',*zc,f=lambda L,C,h:(h<40)&(C>.1))
JEANS=pal(Z_+'zombie.png',(16,20,24,12),f=lambda L,C,h:(h>200)&(h<260))
CALCA=pal(Z_+'zombie.png',(0,20,16,9)); SAP=pal(Z_+'zombie.png',(0,29,16,3))
CAB=pal(Z_+'drowned.png',*zc,f=lambda L,C,h:(h>60)&(h<100)&(C<.06)&(L<.62))
LV=pal(T_+'block/orange_wool.png'); LB=pal(T_+'block/white_wool.png'); LP=pal(T_+'block/black_wool.png'); LC=pal(T_+'block/gray_wool.png')
PELO=pal(T_+'entity/sheep/sheep_fur.png') if os.path.exists(T_+'entity/sheep/sheep_fur.png') else LB
AMB=pal(T_+'block/honey_block_top.png') if os.path.exists(T_+'block/honey_block_top.png') else pal(T_+'block/gold_block.png')
ONCA=pal(T_+'entity/cat/ocelot.png'); OCL=ONCA[(ONCA[:,0]>.6)&(ONCA[:,2]>.05)]*[1,.85,.85]; OES=ONCA[ONCA[:,0]<.45]
COURO=pal(Z_+'husk.png',f=lambda L,C,h:(L<.6)&(L>.3)&(C<.085)&(h>40)&(h<70))
NAR=SANG.mean(0)[None]*.5+ICE.mean(0)[None]*.5                # nariz de frio: meio sangue, meio gelo
# letra: (cores GM, claridade alvo, grao)
M=dict(P=(ICE,.745,.012),p=(ICE,.65,.012),d=(ICE,.50,.01),D=(ICE,.36,.008),N=(SN,.955,.010),n=(SN,.89,.010),G=(GL,.945,.010),g=(ICE,.85,.010),
 W=(None,.99,0),R=(SANG,.50,.015),r=(SANG,.42,.012),J=(JEANS,.50,.012),K=(CALCA,.29,.012),S=(SAP,.38,.012),H=(CAB,.43,.018),h=(CAB,.35,.015),
 V=(LV,.60,.013),v=(LV,.52,.012),X=(NAR,.62,.008),F=(PELO,.86,.02),f=(PELO,.76,.02),B=(LP,.30,.008),A=(AMB,.76,.012),a=(AMB,.66,.012),C=(LC,.42,.014),c=(LC,.36,.012),
 O=(OCL,.70,.018),o=(OES,.36,.012),E=(COURO,.42,.012))
UV=dict(cabeca=(0,0,8,8,8),chapeu=(32,0,8,8,8),corpo=(16,16,8,12,4),bracoD=(40,16,4,12,4),bracoE=(32,48,4,12,4),pernaD=(0,16,4,12,4),pernaE=(16,48,4,12,4))
class Pele:
    def __init__(s,seed): s.k=np.full((64,64),'.'); s.dL=np.zeros((64,64)); s.R=np.random.default_rng(seed)
    def faixa(s,p,linhas,y0=0):                          # linhas da volta toda (ponto = deixa como esta)
        u,v,w,h,d=UV[p]
        for j,l in enumerate(linhas):
            l=l.replace(' ',''); assert len(l)==2*(w+d),(p,j,len(l))
            for i,c in enumerate(l):
                if c!='.': s.k[v+d+y0+j,u+i]=c
    def tampa(s,p,linhas,baixo=False):
        u,v,w,h,d=UV[p]; assert len(linhas)==d
        for j,l in enumerate(linhas):
            assert len(l)==w,(p,l)
            for i,c in enumerate(l):
                if c!='.': s.k[v+j,u+d+(w if baixo else 0)+i]=c
    def cai(s,p,hs,c,ponta=None,y0=0):                   # escorre de cima para baixo
        u,v,w,h,d=UV[p]; assert len(hs)==2*(w+d),(p,len(hs))
        for i,n in enumerate(hs):
            for j in range(n): s.k[v+d+y0+j,u+i]=ponta if ponta and j==n-1 else c
    def sobe(s,p,hs,c,ponta=None):
        u,v,w,h,d=UV[p]; assert len(hs)==2*(w+d),(p,len(hs))
        for i,n in enumerate(hs):
            for j in range(n): s.k[v+d+h-1-j,u+i]=ponta if ponta and j==n-1 else c
    def pinta(s):
        t=np.zeros((64,64,4))
        for p,(u,v,w,h,d) in UV.items():
            for x0,y0,ww,hh,tp in((u,v+d,d,h,'l'),(u+d,v+d,w,h,'f'),(u+d+w,v+d,d,h,'l'),(u+2*d+w,v+d,w,h,'t'),(u+d,v,w,d,'c'),(u+d+w,v,w,d,'b')):
                for j in range(hh):
                    for i in range(ww):
                        y,x=y0+j,x0+i; c=s.k[y,x]
                        if c=='.': continue
                        pal_,L,g=M[c]
                        if pal_ is None: t[y,x]=(252,252,252,255); continue
                        neve=c in'NnGg'; q=.35 if neve else 1
                        if tp in'lft': L+=q*(.025-.065*j/max(hh-1,1)); L+=q*(.012-.03*abs((i+.5)/ww-.5)*2); L-=q*{'l':.012,'f':0,'t':.018}[tp]
                        elif tp=='c': L+=q*.03
                        else: L-=q*.07
                        if tp in'lft' and j and not neve and s.k[y-1,x] in 'NHFf' and c!=s.k[y-1,x] and c not in'WAa': L-=.035   # sombra de contato
                        L+=s.R.normal(0,g); o=np.argsort(abs(pal_[:,0]-L))[:4]; lab=pal_[s.R.choice(o)].copy(); lab[0]=L
                        t[y,x]=[*np.clip(rgb(lab[None])[0],0,255),255]
        return t
def img(t): return Image.fromarray(np.rint(t).astype('uint8'),'RGBA')
sai=lambda p,q:(img(p.pinta()),img(q.pinta()))
def tudo(s,p,c,y0=0,y1=99):
    u,v,w,h,d=UV[p]; s.faixa(p,[c*(2*(w+d))]*(min(h,y1)-y0),y0)
def inteiro(s,p,c): tudo(s,p,c); u,v,w,h,d=UV[p]; s.tampa(p,[c*w]*d); s.tampa(p,[c*w]*d,True)
# ---------------------------------------------------------------- 1: o zumbi da GM, congelado
def gelado():
    a=abrir(Z_+'zombie.png').astype(float); base=np.zeros((64,64,4)); base[:32]=a[:32]
    for (sx,sy),(dx,dy) in(((40,16),(32,48)),((0,16),(16,48))):   # braco e perna do outro lado: espelho, como no zumbi da GM
        q=a[sy:sy+16,sx:sx+16].copy(); lado=q[4:,:].copy(); n=q.copy()
        n[4:,0:4]=lado[:,8:12][:,::-1]; n[4:,8:12]=lado[:,0:4][:,::-1]; n[4:,4:8]=lado[:,4:8][:,::-1]; n[4:,12:16]=lado[:,12:16][:,::-1]
        n[:4,4:8]=q[:4,4:8][:,::-1]; n[:4,8:12]=q[:4,8:12][:,::-1]; base[dy:dy+16,dx:dx+16]=n
    o=oklab(base[...,:3].reshape(-1,3)).reshape(64,64,3); C=np.hypot(o[...,1],o[...,2]); h=np.degrees(np.arctan2(o[...,2],o[...,1]))%360; op=base[...,3]>128
    pele=op&(h>85)&(h<130)&(C>.035); m=o[pele][:,0].mean(); ice=ICE.mean(0)
    o[pele]=np.c_[.74+(o[pele][:,0]-m)*.95,np.tile(ice[1:]*1.15,(pele.sum(),1))]
    sg=op&(h<40)&(C>.08); o[sg,1:]*=.8
    rp=op&~pele&~sg&(o[...,0]<.95); o[rp,0]+=.03; o[rp,1:]*=.85
    base[...,:3]=np.clip(rgb(o.reshape(-1,3)).reshape(64,64,3),0,255)
    s=Pele(3)
    s.tampa('cabeca',['NNNNNNNN']*8)
    s.cai('cabeca',[3,2,2,3,1,2,1,2, 2,1,1,2,1,1,1,2, 1,2,3,2,2,3,4,3, 3,4,3,2,3,4,3,3],'N','n')
    s.faixa('cabeca',['.'*8+'PPPPPPPP'+'.'*16,'.'*8+'PddPPddP'+'.'*16,'.'*8+'PWdPPdWP'+'.'*16,'.'*8+'PppXXppP'+'.'*16,'.'*8+'PPPPPPPP'+'.'*16,'.'*8+'PRRRRRRP'+'.'*16,'.'*8+'pPrrrrPp'+'.'*16],1)
    s.cai('cabeca',[0]*8+[2,1,1,2,1,1,1,2]+[0]*16,'N','n')
    s.tampa('corpo',['NNNNNNNN']*4); s.cai('corpo',[2,3,2,2, 3,2,1,0,0,1,2,3, 2,2,3,2, 3,2,3,4,3,2,3,2],'N','n')
    for p in('bracoD','bracoE'):
        s.tampa(p,['NNNN']*4); s.cai(p,[3,2,3,2, 4,6,5,3, 2,1,1,2, 2,3,2,3],'N','n')
    for p in('pernaD','pernaE'): s.sobe(p,[3,2,4,3, 2,3,2,4, 3,2,3,2, 4,3,2,3],'N','n')
    c=s.pinta(); mk=c[...,3]>0; base[mk]=c[mk]
    q=Pele(4)
    q.cai('cabeca',[0]*9+[1,2,1,0,2,1,0]+[0]*16,'G','g',y0=6)              # barbinha de pingentes
    q.tampa('chapeu',['.NNNNNN.','NNNNNNNN','NNNNNNNN','NNNNNNNN','NNNNNNNN','NNNNNNNN','NNNNNNNN','.NNNNNN.']); q.cai('chapeu',[1,1,2,1,1,1,1,0, 0,1,2,1,1,1,1,0, 0,1,1,1,2,1,1,1, 1,2,1,1,1,2,1,1],'N','n')
    for p in('bracoD','bracoE'):
        q.tampa(p,['NNNN']*4); q.cai(p,[2,3,1,2, 2,4,3,1, 0,0,0,0, 1,2,1,2],'N','n'); q.cai(p,[0]*12+[2,4,1,3],'G','g',y0=7)
    for p in('pernaD','pernaE'): q.sobe(p,[2,3,1,2, 1,2,3,1, 2,1,2,1, 2,3,1,2],'N','n')
    return img(base),img(q.pinta())
# ---------------------------------------------------------------- 2: explorador polar
def explorador():
    s=Pele(5)
    for p in('cabeca',): inteiro(s,p,'P')
    s.tampa('cabeca',['VVVVVVVV']*8)
    s.faixa('cabeca',['V'*7+'P'+'PPPPPPPP'+'P'+'V'*7+'V'*8]*8)
    s.faixa('cabeca',['.'*7+'B'+'BBBBBBBB'+'B'+'.'*15,'.'*7+'B'+'BAABBWpB'+'B'+'.'*15,'.'*7+'B'+'BaaBBppB'+'B'+'.'*15,'.'*8+'.BBXXBB.'+'.'*16,'.'*8+'pggGgggp'+'.'*16,'.'*8+'gGDDDDGg'+'.'*16],2)
    inteiro(s,'corpo','V')
    s.faixa('corpo',['VVVV FFFfFFfF VVVV fFFfFFFf','VVVV VVFffFVV VVVV VVVVVVVV','VVVV VVVEVVVV VVVV VVVVVVVV','vvvv vvvEvvvv vvvv vvvvvvvv','VVVV VVVEVVVV VVVV VVVVVVVV','VVVV VVVEVVVV VVVV VVVVVVVV',
      'vvvv vvvEvvvv vvvv vvvvvvvv','VVVV VVVEVVVV VVVV VVVVVVVV','VVVV EEVEVEEV VVVV VVVVVVVV','vvvv vvvEvvvv vvvv vvvvvvvv','VVVV VVVEVVVV VVVV VVVVVVVV','fFFf FFfFFfFF fFFf FFfFFfFF'])
    s.tampa('corpo',['NNNNNNNN']*4); s.tampa('corpo',['CCCCCCCC']*4,True); s.cai('corpo',[1,2,1,1, 0,0,0,0,0,0,0,0, 1,2,1,1, 0]+[0]*7,'N','n')
    for p in('bracoD','bracoE'):
        inteiro(s,p,'V'); tudo(s,p,'v',4,5); tudo(s,p,'v',7,8); tudo(s,p,'f',8,9); tudo(s,p,'E',9,12); s.tampa(p,['EEEE']*4,True)
        s.tampa(p,['NNNN']*4); s.cai(p,[1,2,1,2, 3,5,4,2, 1,1,2,1, 1,2,1,1],'N','n')
    for p in('pernaD','pernaE'):
        inteiro(s,p,'C'); tudo(s,p,'f',7,8); tudo(s,p,'E',8,12); s.tampa(p,['EEEE']*4,True); s.sobe(p,[2,1,2,1, 2,3,1,2, 1,2,1,2, 2,1,2,2],'N','n')
    q=Pele(6)
    q.tampa('chapeu',['VVVVVVVV','VVVVVVVV','VVNNNNVV','VNNNNNNV','NNNNNNNN','NNNNNNNN','FNNNNNNF','FFfFFfFF'])
    q.faixa('chapeu',['VVVVVVfF FFFfFFfF FfVVVVVV VVVVVVVV','VVVVVVFf f......F fFVVVVVV VVVVVVVV']+['VVVVVVfF F......f FfVVVVVV VVVVVVVV','VVVVVVFF f......F FFVVVVVV VVVVVVVV']*3)
    q.cai('chapeu',[1,2,1,2,2,3,0,0]+[0]*8+[0,0,3,2,1,2,1,1]+[1,0,1,1,0,1,0,1],'N','n')
    q.tampa('chapeu',['VVVVVVVV']*7+['FfFFFFfF'],True)
    q.cai('cabeca',[0]*9+[2,1,3,1,2,1]+[0]*17,'G','g',y0=5)
    for p in('bracoD','bracoE'):
        tudo(q,p,'F',8,9); q.tampa(p,['NNNN']*4); q.cai(p,[0,1,0,1, 1,3,2,1, 0,0,1,0, 1,0,1,0],'N','n'); q.cai(p,[0]*12+[1,3,2,1],'G','g',y0=9)
    q.faixa('corpo',['fFFf FFfFFfFF fFFf FFfFFfFF'],11)
    for p in('pernaD','pernaE'): tudo(q,p,'F',7,8); q.sobe(p,[1,2,1,0, 1,2,1,1, 0,1,2,1, 1,0,1,2],'N','n')
    return sai(s,q)
# ---------------------------------------------------------------- 3: homem das cavernas
def caverna():
    s=Pele(7); inteiro(s,'cabeca','P'); s.tampa('cabeca',['HHHHHHHH']*8)
    s.faixa('cabeca',['HHHHHHHH HHHHHHHH HHHHHHHH HHHHHHHH','HHHHHHHH HhHHHhHH HHHHHHHH HHHHHHHH','HHHHHHHh hhhhhhhh hHHHHHHH HHHHHHHH','HHHHHPPP pWdPPdWp PPPHHHHH HHHHHHHH',
      'HHHHPPPH PddXXddP HPPPHHHH HHHHHHHH','HHHHHHHH HhHXXHhH HHHHHHHH HHHHHHHH','HHHHHHHH HHDDDDHH HHHHHHHH HHHHHHHH','pHhHHHHH HHhHHhHH HHHHHhHp HhHHhHHh'])
    s.faixa('cabeca',['.'*32,'.'*8+'.hNhHNhH'+'.'*16],6)
    inteiro(s,'corpo','P')
    s.faixa('corpo',['PPPP PPPPOOOO OOOO OOOOPPPP','PPPP PPPOOOoO OOOO OOoOOPPP','PPPP PPOoOOOO OoOO OOOOoOPP','PpPP POOOOOoO OOOO OoOOOOOP','pPPP OOOoOOOO OOOo OOOoOOOP','OOOO OoOOOOoO OOOO OOOOOoOO',
      'EEEE EEEEEEEE EEEE EEEEEEEE','OOoO OOOoOOOO oOOO OoOOOOoO','OOOO OoOOOOoO OOOO OOOoOOOO','oOOO OOOOoOOO OOoO OOOOOoOO','OOOO oOOOOOOo OOOO oOOOOOOO','OOoO OOOoOOOO OoOO OOOoOOoO'])
    s.tampa('corpo',['PPPPOOOO']*4); s.tampa('corpo',['OOOOOOOO']*4,True)
    for p in('bracoD','bracoE'):
        inteiro(s,p,'P'); tudo(s,p,'p',10,12); s.cai(p,[2,1,2,2, 3,5,3,2, 1,0,1,1, 1,2,1,2],'N','n')
        s.tampa(p,['NNNN']*4); s.tampa(p,['dddd']*4,True); s.faixa(p,['EEEE'*4],8)
    for p in('pernaD','pernaE'): inteiro(s,p,'P'); s.cai(p,[3,4,3,2, 3,2,4,3, 2,3,3,4, 3,4,2,3],'O'); s.faixa(p,['.o..'+'...o'+'..o.'+'o...'],1); s.tampa(p,['OOOO']*4); s.sobe(p,[5,6,5,6, 6,5,5,6, 5,5,6,5, 6,5,6,5],'g')
    q=Pele(8)
    q.tampa('chapeu',['HHHHHHHH','HHNNNNHH','HNNNNNNH','NNNNNNNN','NNNNNNNN','NNNNNNNH','HNNNNNHH','HHHNHHHH'])
    q.cai('chapeu',[8,7,8,6,4,3,2,2, 2,1,2,2,1,2,1,2, 2,2,3,4,6,8,7,8, 7,8,8,7,8,7,8,8],'H','h'); q.cai('chapeu',[1,1,0,1,2,1,1,0, 0,0,1,0,0,1,0,0, 0,1,2,1,0,1,1,0, 1,1,2,1,0,1,1,0],'N','n')
    q.faixa('cabeca',['.......H H......H H.......'+'.'*8,'......HH HHH..HHH HH......'+'.'*8,'.....HHH HGHHHHGH HHH.....'+'.'*8],5)
    q.cai('corpo',[0]*16+[0]*8,'N')
    q.sobe('corpo',[1,0,1,1, 0,1,0,1,1,0,1,0, 1,1,0,1, 0,1,1,0,1,0,1,1],'O')
    for p in('bracoD','bracoE'):
        q.tampa(p,['NNNN']*4); q.cai(p,[1,0,1,1, 1,3,2,1, 0,0,0,0, 0,1,0,1],'N','n'); q.cai(p,[0]*12+[2,3,1,2],'G','g',y0=8)
    for p in('pernaD','pernaE'):                          # blocos de gelo nos pes
        q.sobe(p,[5,6,6,5, 6,7,5,6, 5,5,6,6, 6,5,7,6],'g','G'); q.faixa(p,['.G..'+'..G.'+'.G..'+'..G.','G...'+'.G..'+'G...'+'.G..'],8); q.tampa(p,['gggg']*4,True)
    # manto no ombro esquerdo
    q.tampa('bracoE',['OOOO','OONN','OoNN','OOOO']); q.cai('bracoE',[2,3,2,3, 3,2,3,4, 3,4,3,2, 3,2,3,3],'O'); q.faixa('bracoE',['.o..'+'..o.'+'o..o'+'.o..'],1)
    return sai(s,q)
OPS={1:('o zumbi da GM, congelado',gelado),2:('explorador polar',explorador),3:('homem das cavernas',caverna)}
J='/tmp/mc/jar/assets/minecraft/textures/entity/zombie/'
def V(par,br,y,p,e): return render(junta_(*par),AA(br),y,p,e)
def junta_(t,f): o=Image.new('RGBA',(64,128)); o.paste(t,(0,0)); o.paste(f,(0,64)); return o
def AA(br=0): return AFOGADO(br)+[dict(c,uv=(c['uv'][0],c['uv'][1]+64)) for c in AFOGADO(br,.25)]
if __name__=='__main__':
    ft=lambda s:ImageFont.truetype(FONTE,s); W,H=2000,1070; o=Image.new('RGB',(W,H),(74,96,112)); d=ImageDraw.Draw(o); d.rectangle((0,0,350,H),fill=(62,82,97))
    cola=lambda m,x,b:o.paste(m,(int(x-m.width/2),int(b-m.height)),m)
    van=tuple(Image.open(J+n).convert('RGBA') for n in('frostbite.png','frostbite_outer_layer.png')); gm=Image.open(Z_+'zombie.png').convert('RGBA')
    d.text((22,24),'o do jogo (26.4)',font=ft(26),fill='white'); cola(V(van,0,32,15,13),175,560)
    d.text((22,585),'zumbi da GM, hoje',font=ft(26),fill='white'); cola(render(gm,ZUMBI(0),32,15,11),175,1035)
    for n,(tx,f) in OPS.items():
        par=f(); par[0].save(f'{OUT}frostbite-{n}.png'); par[1].save(f'{OUT}frostbite_outer_layer-{n}.png'); x=350+(n-1)*550
        d.text((x+24,8),str(n),font=ft(48),fill='white'); d.text((x+70,26),tx,font=ft(26),fill='white')
        cola(V(par,0,32,15,17.5),x+275,690)
        cola(V(par,0,0,6,8.5),x+95,1035); cola(V(par,-1.45,40,15,8.5),x+280,1035); cola(V(par,0,212,15,8.5),x+455,1035)
    o.save(OUT+'zumbi-congelado-rodada1.png')
