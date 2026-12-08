exec(open('/tmp/calscripts/tijolos1.py').read().split("m16=")[0])
yy,xx=np.mgrid[:16,:16]; d=np.minimum.reduce([yy,xx,15-yy,15-xx]); L0=lp[...,0]; mi=np.median(L0[d>2])
miolo=L0-np.where(d==0,np.median(L0[d==0])-mi,np.where(d==1,np.median(L0[d==1])-mi,0))
def polida(esc,cla):
    lab=lp.copy(); lab[...,0]=miolo+np.where(d==0,esc,np.where(d==1,cla,0)); o=pol.copy(); o[...,:3]=rgb(lab); return o
o1=polida(-0.053,0.030); o2=polida(-0.09,0.045)
for n,a in [('o1',o1),('o2',o2)]: print(n,medir(a))
gl={c:ld(f'assets/minecraft/textures/block/{c}_glazed_terracotta.png') for c in ['orange','light_blue','lime','red','magenta','yellow']}
tex={'o':gl['orange'],'b':gl['light_blue'],'g':gl['lime'],'r':gl['red'],'m':gl['magenta'],'y':gl['yellow']}
def extra(a):
    T=dict(tex); T['c']=a; return cena(['ccccc','cocbc','cmcyc','cgcrc','ccccc'],T,escala=3)
prancha_revisao(pol,[o1,o2],['jeito da ardósia','jeito do tufo'],extra=extra,escala=15).save('/tmp/cal/polida-padrao-rodada1.png')
for n,a in [('o1',o1),('o2',o2)]: Image.fromarray(np.uint8(np.rint(np.clip(a,0,255)))).save(f'/tmp/cal/polida_{n}.png')
