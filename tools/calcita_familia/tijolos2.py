exec(open('/tmp/calscripts/tijolos1.py').read().split("m16=")[0])
src18=ld('experimentos/gm_gostei/04_calcita_rustica/calcita_rustica_4_lajes.png')
ops=[calcitar(src18,g,0.75) for g in (0.45,0.32,0.22)]
for g,a in zip((0.45,0.32,0.22),ops):
    L=oklab(a[...,:3])[...,0]; print(g,medir(a), 'rejunte', round(np.percentile(L,5),3))
print('calcite',medir(cal))
tex={'o':ld('assets/minecraft/textures/block/orange_glazed_terracotta.png'),'b':ld('assets/minecraft/textures/block/light_blue_glazed_terracotta.png'),
     'g':ld('assets/minecraft/textures/block/lime_glazed_terracotta.png'),'r':ld('assets/minecraft/textures/block/red_glazed_terracotta.png'),'k':cal}
grade=['ccccc','cocbc','ckckc','cgcrc','ccccc']
def extra(a):
    t=dict(tex); t['c']=a; return cena(grade,t,escala=3)
im=prancha_revisao(calcitar(src18,0.7,0.75),ops,['rejunte 10% mais escuro','rejunte 7%','rejunte 5%'],extra=extra,escala=15)
im.save('/tmp/cal/lajes-rodada2.png')
for i,a in enumerate(ops): Image.fromarray(np.uint8(np.rint(np.clip(a,0,255)))).save(f'/tmp/cal/lajes_op{i+1}.png')
