exec(open('/tmp/calscripts/tijolos1.py').read().split("m16=")[0])
G=0.57
f18=calcitar(ld('experimentos/gm_gostei/04_calcita_rustica/calcita_rustica_4_lajes.png'),G,0.75)
f16=calcitar(ld('experimentos/gm_gostei/04_calcita_rustica/calcita_rustica_1_irregular.png'),G,0.75)
for n,a in [('18',f18),('16',f16)]:
    L=oklab(a[...,:3])[...,0]; print(n,medir(a),'rejunte',round(np.percentile(L,5),3))
    Image.fromarray(np.uint8(np.rint(np.clip(a,0,255)))).save(f'/tmp/cal/final{n}.png')
