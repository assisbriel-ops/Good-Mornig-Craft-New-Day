import sys; sys.path.insert(0,'/home/user/assisbriel-ops/good-mornig-craft-new-day/tools'); from gm_tools import *
R='/home/user/assisbriel-ops/good-mornig-craft-new-day/'
ld=lambda p: np.array(Image.open(R+p).convert('RGBA'),float)
cal=ld('assets/minecraft/textures/block/calcite.png'); pol=ld('proximas/26.4/assets/minecraft/textures/block/polished_calcite.png')
lp=oklab(pol[...,:3]); A=np.median(lp[...,1]); B=np.median(lp[...,2]); Lp=np.median(lp[...,0])
def calcitar(mot, ganho, corte):
    L=oklab(mot[...,:3])[...,0]; face=L>corte
    Ln=np.clip(Lp+(L-np.median(L[face]))*ganho, 0.45, 0.95)
    out=mot.copy(); out[...,:3]=rgb(np.stack([Ln,np.full_like(Ln,A),np.full_like(Ln,B)],-1)); out[...,3]=255
    return out
m16=calcitar(ld('experimentos/gm_gostei/04_calcita_rustica/calcita_rustica_1_irregular.png'),0.7,0.75)
m18=calcitar(ld('experimentos/gm_gostei/04_calcita_rustica/calcita_rustica_4_lajes.png'),0.7,0.75)
m71=calcitar(ld('experimentos/laboratorio_tijolos/assets/minecraft/textures/block/laboratorio/37_limestone_bricks.png'),1.0,0.7)
for n,a in [('pol',pol),('16',m16),('18',m18),('71',m71)]: print(n,medir(a))
gl=['orange','light_blue','lime','red']
tex={'c':None,'o':ld('assets/minecraft/textures/block/orange_glazed_terracotta.png'),'b':ld('assets/minecraft/textures/block/light_blue_glazed_terracotta.png'),
     'g':ld('assets/minecraft/textures/block/lime_glazed_terracotta.png'),'r':ld('assets/minecraft/textures/block/red_glazed_terracotta.png'),'p':pol}
grade=['ccccc','cocbc','cpcpc','cgcrc','ccccc']
def extra(a):
    t=dict(tex); t['c']=a; return cena(grade,t,escala=3)
im=prancha_revisao(pol,[m16,m18,m71],['motivo 16, irregular','motivo 18, lajes','motivo 71, calcário'],extra=extra,escala=15)
im.save('/tmp/cal/tijolos-rodada1.png')
for n,a in [('16',m16),('18',m18),('71',m71)]: Image.fromarray(np.uint8(np.rint(np.clip(a,0,255)))).save(f'/tmp/cal/op{n}.png')
