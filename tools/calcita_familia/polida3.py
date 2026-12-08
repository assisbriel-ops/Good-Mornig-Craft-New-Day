exec(open('/tmp/calscripts/laje2.py').read().split("l1=laje")[0])
# topo no padrao da pedra lisa GM (aro) com os mesmos ganhos e grao da laje aprovada (0.55 escuro, 0.35 claro, grao x0.8)
sm=ld('assets/minecraft/textures/block/smooth_stone.png'); Lsm=oklab(sm[...,:3])[...,0]
fsm=np.median(Lsm[dp>2]); T=np.zeros((16,16))
for k in (0,1): T[dp==k]=np.median(Lsm[dp==k])-fsm
T[dp==0]=-0.065/0.55; Ln=Lp+np.where(T<0,T*0.55,T*0.35)+grao*0.8
lab=lp.copy(); lab[...,0]=Ln; nova=pol.copy(); nova[...,:3]=rgb(lab)
laje=np.array(Image.open('/tmp/cal/laje2.png').convert('RGBA'),float)
print('anel0 %.3f anel1 %.3f'%(T[0,5]*0.55 if T[0,5]<0 else T[0,5]*0.35, T[1,5]*0.55 if T[1,5]<0 else T[1,5]*0.35))
print('nova',medir(nova)); print('laje',medir(laje))
Image.fromarray(np.uint8(np.rint(np.clip(nova,0,255)))).save('/tmp/cal/polished_calcite_nova.png')
def meia(a): o=a.copy(); o[0:8,:,3]=0; return o
gl={c:ld(f'assets/minecraft/textures/block/{c}_glazed_terracotta.png') for c in ['orange','light_blue']}
def extra(a):
    T2={'c':a,'h':meia(laje),'d':laje,'o':gl['orange'],'b':gl['light_blue']}
    G=['.....','.h.d.','ccocb','ccccc']
    return cena([[x if x!='.' else '' for x in r] for r in G],T2,escala=4)
prancha_revisao(pol,[nova],['no padrão da laje'],extra=extra,escala=15).save('/tmp/cal/polida-final.png')
