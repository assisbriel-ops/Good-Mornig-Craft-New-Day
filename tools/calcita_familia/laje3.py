exec(open('/tmp/calscripts/tijolos1.py').read().split("m16=")[0])
pil=np.array(Image.open('/tmp/cal/pilar_ladoA.png').convert('RGBA'),float)
Lpil=oklab(pil[...,:3])[...,0]; P=np.percentile(Lpil,[3,50,97])
def casar(a):
    lab=oklab(a[...,:3]); L=lab[...,0]; Q=np.percentile(L,[3,50,97])
    lab[...,0]=np.interp(L,[0,*Q,1],[0+(P[0]-Q[0]),*P,P[2]+(1-Q[2])*0.3]); o=a.copy(); o[...,:3]=rgb(lab); return o
t18=casar(np.array(Image.open('/tmp/cal/final18.png').convert('RGBA'),float))
t16=casar(np.array(Image.open('/tmp/cal/final16.png').convert('RGBA'),float))
print('pilar',medir(pil)); print('t18',medir(t18)); print('t16',medir(t16))
topo=np.rot90(np.array(Image.open('/tmp/cal/calcite_pillar_top.png').convert('RGBA'),float),2).copy()
# laje: estrutura da pedra lisa GM, grao e cor da calcita polida
st=ld('assets/minecraft/textures/block/smooth_stone_slab_side.png'); Ls=oklab(st[...,:3])[...,0]
lp0=lp[...,0]; yy,xx=np.mgrid[:16,:16]; dp=np.minimum.reduce([yy,xx,15-yy,15-xx])
grao=lp0-np.median(lp0[dp>2]); grao=np.where(dp<2, grao-np.median(grao[dp<2]) if False else 0, grao)  # tira o aro da polida, fica o grao
grao=np.where(dp<2, np.roll(np.roll(grao,3,1),3,0), grao)
prof=np.median(Ls[:, 2:14],1); prof=(prof[:8]+prof[8:])/2; prof=np.tile(prof,2); face=np.median(prof[3:7])
S=np.broadcast_to((prof-face)[:,None],(16,16)).copy()
col=np.median(Ls[:,0])-face; yh=np.arange(16)%8; fr=(yh>=3)
S[fr,0]=col; S[fr,15]=col
def laje(gesc,gcla):
    Ln=Lp+np.where(S<0,S*gesc,S*gcla)+grao*0.8
    lab=lp.copy(); lab[...,0]=Ln; o=pol.copy(); o[...,:3]=rgb(lab); return o
l1=laje(0.75,0.45); l2=laje(0.55,0.35)
for n,a in [('l1',l1),('l2',l2)]: print(n,medir(a))
sv=lambda a,p: Image.fromarray(np.uint8(np.rint(np.clip(a,0,255)))).save(p)
for n,a in [('t18',t18),('t16',t16),('topo_girado',topo),('laje1',l1),('laje2',l2)]: sv(a,f'/tmp/cal/{n}.png')
def meia(a,baixo=True):
    o=a.copy(); o[(slice(0,8) if baixo else slice(8,16)),:,3]=0; return o
tex={'p':pol,'k':t18,'s':pil,'o':ld('assets/minecraft/textures/block/orange_glazed_terracotta.png')}
def extra(a):
    T=dict(tex); T['d']=a; T['h']=meia(a); T['t']=meia(a,False)
    G=['.......','..h..t.','.hd..d.','dddhddd','ppppppp']; return cena([[c if c!='.' else '' for c in r] for r in G],T,escala=4)
l3=laje(0.55,0.35); l4=laje(0.7,0.35)
for n,a in [('l3',l3),('l4',l4)]: print(n,medir(a)); sv(a,f'/tmp/cal/{n}.png')
prancha_revisao(st,[l2,l3,l4],['rodada anterior','bordas da pedra','bordas + sulco mais fundo'],extra=extra,escala=12).save('/tmp/cal/laje-lado-rodada3.png')
