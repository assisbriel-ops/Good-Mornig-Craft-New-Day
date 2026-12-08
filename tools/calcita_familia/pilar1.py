exec(open('/tmp/calscripts/tijolos1.py').read().split("m16=")[0])
G=0.57
lado=calcitar(ld('experimentos/pilar_quartzo/quartz_pillar_2_canelado_largo.png'),G,0.75)
qt=ld('assets/minecraft/textures/block/quartz_pillar_top.png')
topo1=calcitar(qt,G,0.75)
topo2=pol.copy()
# 3: anel externo do topo do quartzo + miolo liso da calcita polida
L=oklab(qt[...,:3])[...,0]; m=np.zeros((16,16),bool); m[4:12,4:12]=True
qt3=qt.copy(); qt3[m]=qt[1,1] if False else qt3[m]
topo3=calcitar(qt,G,0.75); topo3[m]=pol[m]
f18=np.array(Image.open('/tmp/cal/final18.png').convert('RGBA'),float)
def par(s,t): return np.concatenate([s,t],1)
ops=[par(lado,t) for t in (topo1,topo2,topo3)]
for n,a in [('lado',lado),('t1',topo1),('t3',topo3)]: print(n,medir(a))
tex={'o':ld('assets/minecraft/textures/block/orange_glazed_terracotta.png'),'b':ld('assets/minecraft/textures/block/light_blue_glazed_terracotta.png'),'k':f18}
def extra(a):
    s,t=a[:,:16],a[:,16:]
    T=dict(tex); T['s']=s; T['t']=t
    return cena(['kkkkkkk','kskokbk','kskkkbk','kskokbk','kkktkkk'] if False else ['kkkkk','sktks','sobos','skkks','kkkkk'],T,escala=4)
im=prancha_revisao(par(lado,lado)*0+par(lado,pol) ,ops,['topo anel do quartzo','topo liso com aro','anel + miolo liso'],extra=extra,escala=8)
im.save('/tmp/cal/pilar-rodada1.png')
for i,t in enumerate((topo1,topo2,topo3)): Image.fromarray(np.uint8(np.rint(np.clip(t,0,255)))).save(f'/tmp/cal/pilar_topo{i+1}.png')
Image.fromarray(np.uint8(np.rint(np.clip(lado,0,255)))).save('/tmp/cal/pilar_lado.png')
