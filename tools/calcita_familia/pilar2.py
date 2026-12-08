exec(open('/tmp/calscripts/tijolos1.py').read().split("m16=")[0])
# topo = calcita polida com aro reforcado (aro ~2x)
lab=oklab(pol[...,:3]); yy,xx=np.mgrid[:16,:16]; d=np.minimum.reduce([yy,xx,15-yy,15-xx])
lab[...,0]+=np.where(d==0,-0.032,np.where(d==1,-0.018,0))
topo=pol.copy(); topo[...,:3]=rgb(lab)
src=ld('experimentos/pilar_quartzo/quartz_pillar_2_canelado_largo.png')
ladoA=calcitar(src,0.57,0.75); ladoB=calcitar(src,0.45,0.75)
f18=np.array(Image.open('/tmp/cal/final18.png').convert('RGBA'),float)
L=oklab(topo[...,:3])[...,0]; print('aro',round(np.median(L[d==0]),3),round(np.median(L[d==1]),3),'miolo',round(np.median(L[d>2]),3))
print('A',medir(ladoA)); print('B',medir(ladoB))
par=lambda s,t: np.concatenate([s,t],1)
tex={'o':ld('assets/minecraft/textures/block/orange_glazed_terracotta.png'),'b':ld('assets/minecraft/textures/block/light_blue_glazed_terracotta.png'),'k':f18}
def extra(a):
    T=dict(tex); T['s']=a[:,:16]; T['t']=a[:,16:]
    return cena(['kkkkk','sktks','sobos','skkks','kkkkk'],T,escala=4)
im=prancha_revisao(par(ladoA,pol),[par(ladoA,topo),par(ladoB,topo)],['aro reforçado','lado no contraste do ex. 1'],extra=extra,escala=8)
im.save('/tmp/cal/pilar-rodada2.png')
sv=lambda a,p: Image.fromarray(np.uint8(np.rint(np.clip(a,0,255)))).save(p)
sv(topo,'/tmp/cal/calcite_pillar_top.png'); sv(ladoA,'/tmp/cal/pilar_ladoA.png'); sv(ladoB,'/tmp/cal/pilar_ladoB.png')
