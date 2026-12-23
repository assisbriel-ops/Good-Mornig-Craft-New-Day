"""Zoglin 23 e 24: o 21 com o rosto do nosso hoglin, pixel por pixel, so trocando a cor (pedido do Gabriel, 23/12)."""
import sys; sys.path.insert(0,'/mnt/project-files/filhotes/nether/hoglin'); sys.dont_write_bytecode=True
from zoglin1 import *
def zoglin_rosto(risca=False):                          # risca=True: 24, com a risca do dorso e o rabinho do hoglin, e o pelo escuro mais suave
    t=zoglin(0,risca); ho=abrir(B_+'entity/hoglin/hoglin.png'); v=abrir(JAV); R=np.random.default_rng(5)
    p=np.r_[v[16:32,28:64].reshape(-1,4),v[0:8,8:16].reshape(-1,4),v[8:16,0:32].reshape(-1,4)]; p=p[p[:,3]>128][:,:3]; k=oklab(p); p=np.unique(p[(np.hypot(k[:,1],k[:,2])>.045)&(k[:,0]>.27)&(k[:,0]<.56)],axis=0); lp=oklab(p)[:,0]
    j=np.r_[v[20:26,0:16].reshape(-1,4)]; j=j[j[:,3]>128][:,:3]; j=np.unique(j[np.ptp(j,axis=1)<18],axis=0); lj=oklab(j)[:,0]
    c=[c for c in HOGLIN if c['n']=='cabeca'][0]; kp=oklab(p); esc=p[np.hypot(kp[:,1],kp[:,2])<np.percentile(np.hypot(kp[:,1],kp[:,2]),45)]; le=oklab(esc)[:,0]   # marrons menos alaranjados
    for nf,((a,b),(w,h),*_) in zip(NF,faces(c)):
        f=ho[b:b+h,a:a+w,:3]; L=oklab(f.reshape(-1,3)).reshape(h,w,3)[...,0]
        for y in range(h):
            for x in range(w):
                if np.ptp(f[y,x])<6 and L[y,x]<.4: t[b+y,a+x,:3]=f[y,x]; continue          # olho: o mesmo
                topete=nf=='cima' and y<5 and 3<x<10 and L[y,x]<np.median(L)-.045
                pal,lab,alvo=(esc,le,.405) if topete and risca else (j,lj,L[y,x]-.14) if topete or (nf=='frente' and L[y,x]<.3) else (p,lp,L[y,x]-.025)
                s=np.argsort(abs(lab-alvo))[:6]; viz=[t[b+y,a+x-1,:3] if x else None,t[b+y-1,a+x,:3] if y else None]
                q=[i for i in s if not any(z is not None and (pal[i]==z).all() for z in viz)] or list(s); t[b+y,a+x,:3]=pal[q[R.integers(min(3,len(q)))]]
    if risca:
        for nf,((a,b),(w,h),*_) in zip(NF,faces(HOGLIN[0])):
            if nf not in('cima','tras'): continue
            L=oklab(ho[b:b+h,a:a+w,:3].reshape(-1,3)).reshape(h,w,3)[...,0]; m=(L-np.median(L,axis=1)[:,None]<-.044); m[:,:4]=0; m[:,11:]=0
            B=oklab(t[b:b+h,a:a+w,:3].reshape(-1,3)).reshape(h,w,3)[...,0]; base_=np.median(B,axis=1)
            for y,x in zip(*np.where(m)):
                s=np.argsort(abs(le-(base_[y]-(.11 if nf=='tras' else .08))))[:6]; viz=[t[b+y,a+x-1,:3],t[b+y-1,a+x,:3]]; q=[i for i in s if not any((esc[i]==z).all() for z in viz)] or list(s); t[b+y,a+x,:3]=esc[q[R.integers(min(3,len(q)))]]
    return t
if __name__=='__main__':
    salvar(zoglin_rosto(),OUT+'zoglin-23.png'); salvar(zoglin_rosto(True),OUT+'zoglin-24.png'); im=Image.open(OUT+'zoglin-24.png'); ho=Image.open(B_+'entity/hoglin/hoglin.png')
    o=Image.new('RGB',(1500,820),(124,146,110)); d=ImageDraw.Draw(o); F=lambda s:ImageFont.truetype(FONTE,s); cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for m,cx,n,tx in((ho,375,'','o nosso hoglin'),(im,1125,'24','porco zumbi, o javali')):
        d.text((cx,36),(n+'   ' if n else '')+tx,font=F(28),fill='white',anchor='mm'); cola(render(m,HOGLIN,30,30,12),cx,500)
        for dx,(y,p,e) in zip((-220,0,220),((0,25,7.5),(90,12,6),(195,24,7))): cola(render(m,HOGLIN,y,p,e),cx+dx,800)
    o.save(OUT+'zoglin-rodada9.png')
