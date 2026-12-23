"""Rodada 2 (Gabriel, 23/12): pelucia rosa (rosa claro da la e da cerejeira GM), olho de 1 px no brincalhao e no dengoso, 1 px branco no preocupado, comum sem a mancha do rosto."""
import sys; sys.path.insert(0,'/mnt/project-files/filhotes/ursinhos'); sys.dont_write_bytecode=True
import ursinhos1 as u; from ursinhos1 import *
O='.......'; T2=dict(T)
def rosto(r,l): T2[r]=(l,*T[r][1:])
rosto('panda',[O,O,O,'.K...K.',O,O])
rosto('worried_panda',[O,'.CC.CC.','DHDCDHD','DDDCDDD','eCCCCCe','eCCCCCe'])
rosto('playful_panda',[O,O,O,'.K...K.','.dAAAd.','.dAAAd.'])
rosto('weak_panda',[O,O,'.e...e.','eKe.eKe','.eCCCe.','.eCCCe.'])
def rosa(t):                                             # so o pelo laranja vira rosa; claridade e costuras ficam
    w=np.concatenate([(lambda a:a[opaco(a)][:,:3])(abrir(f'assets/minecraft/textures/block/{b}.png')) for b in('pink_wool','stripped_cherry_log')]); w=np.unique(w,axis=0); kw=oklab(w); w=w[(kw[:,0]>.7)&(np.hypot(kw[:,1],kw[:,2])<.105)]; lw=oklab(w); t=t.copy(); R=np.random.default_rng(3); m=t[...,3]>0; k=np.zeros(t.shape[:2]+(3,)); k[m]=oklab(t[m][:,:3])
    h=np.degrees(np.arctan2(k[...,2],k[...,1])); C=np.hypot(k[...,1],k[...,2]); m&=(h>40)&(h<75)&(C>.055); L=k[...,0]; q=np.median(L[m]); alvo=.785; info=[]
    for y,x in zip(*np.where(m)):
        l=alvo+(L[y,x]-q)*.7; s=np.argsort(abs(lw[:,0]-l))[:5]; viz=[t[y,x-1,:3],t[y-1,x,:3]]; b=[i for i in s if not any((w[i]==z).all() for z in viz)] or list(s); i=b[0]
        # abaixo da faixa da la, desce so a claridade da cor mais escura dela
        t[y,x,:3]=w[i] if l>lw[:,0].min()-.02 else np.round(rgb(np.array([[l,*lw[lw[:,0].argmin(),1:]]]))[0])
    return t
if __name__=='__main__':
    im={}
    for n,r in enumerate(('panda','worried_panda','playful_panda','weak_panda','brown_panda'),12):
        t=urso(r,*T2[r]); t=rosa(t) if r=='brown_panda' else t; salvar(t,f'{OUT}{r}-{n}.png'); im[n]=(r,Image.open(f'{OUT}{r}-{n}.png'))
    F=lambda s:ImageFont.truetype(FONTE,s); hl=275; o=Image.new('RGB',(1500,hl*5),(134,158,104)); d=ImageDraw.Draw(o); cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for k,(n,(r,m)) in enumerate(im.items()):
        y=k*hl
        if k%2: d.rectangle((0,y,1500,y+hl),fill=(122,142,92))
        d.text((16,y+8),str(n),font=F(40),fill='white'); d.text((78,y+22),NOME[r],font=F(22),fill='white')
        cola(render(Image.open(A+r+'.png'),PANDA,38,20,6.4),160,y+hl-12)
        for cx,(yw,p,e) in zip((450,690,880,1060,1250,1420),((38,20,13.5),(0,8,13.5),(90,8,10),(270,8,10),(215,28,10),(0,-62,10.5))): cola(render(m,PANDINHA,yw,p,e),cx,y+hl-12)
    o.save(OUT+'ursinhos-rodada2.png')
