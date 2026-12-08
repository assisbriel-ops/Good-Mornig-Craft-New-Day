exec(open('/tmp/calscripts/tijolos1.py').read().split("m16=")[0])
lab0=oklab(pol[...,:3]); yy,xx=np.mgrid[:16,:16]
d=np.minimum.reduce([yy,xx,15-yy,15-xx]); miolo=lab0[...,0]-np.where(d==0,np.median(lab0[...,0][d==0])-np.median(lab0[...,0][d>2]),np.where(d==1,np.median(lab0[...,0][d==1])-np.median(lab0[...,0][d>2]),0))
def metade(a1,a2,divisao=True):
    yh=yy%8; dh=np.minimum.reduce([yh,xx,7-yh,15-xx]) if divisao else d
    L=miolo+np.where(dh==0,a1,np.where(dh==1,a2,0))
    lab=lab0.copy(); lab[...,0]=L; o=pol.copy(); o[...,:3]=rgb(lab); return o
s1=metade(-0.032,-0.018)              # duas metades, aro do pilar
s2=metade(-0.016,-0.009)              # duas metades, aro da polida
# 3: aro so por fora + linha divisoria no meio
L=miolo+np.where(d==0,-0.032,np.where(d==1,-0.018,0)); L[7,1:15]=miolo[7,1:15]-0.032; L[8,1:15]=miolo[8,1:15]+0.012
lab=lab0.copy(); lab[...,0]=L; s3=pol.copy(); s3[...,:3]=rgb(lab)
topo=np.array(Image.open('/tmp/cal/calcite_pillar_top.png').convert('RGBA'),float)
f18=np.array(Image.open('/tmp/cal/final18.png').convert('RGBA'),float)
tex={'p':pol,'k':f18,'o':ld('assets/minecraft/textures/block/orange_glazed_terracotta.png')}
def extra(a):
    T=dict(tex); T['s']=a; return cena(['kkkkk','sssss','kokok','sssss','ppppp'],T,escala=4)
prancha_revisao(pol,[s1,s2,s3],['metades, aro do pilar','metades, aro da polida','aro fora + divisão'],extra=extra,escala=15).save('/tmp/cal/laje-lado-rodada1.png')
for i,a in enumerate((s1,s2,s3)): Image.fromarray(np.uint8(np.rint(np.clip(a,0,255)))).save(f'/tmp/cal/laje_lado{i+1}.png')
