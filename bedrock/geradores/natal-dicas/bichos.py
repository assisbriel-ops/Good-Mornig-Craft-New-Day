from motor import *
E=T+'entity/'
def cx(cn,t,uv,b,piv=(0,0,0),rx=0,inf=0,yaw=0,pos=(0,0,0),e=1,TW=64,root=None):
    x,y,z,w,h,d=b; k=t.shape[1]/TW; u,v=uv
    c=lambda X,Y,W,H:t[int(Y*k):int((Y+H)*k),int(X*k):int((X+W)*k)]
    f=dict(topo=c(u+d,v,w,d),base=c(u+d+w,v,w,d),dir=c(u,v+d,d,h),frente=c(u+d,v+d,w,h),esq=c(u+d+w,v+d,d,h),tras=c(u+2*d+w,v+d,w,h))
    if w==0:   # barbatana: a pintura da GM fica num lado so
        a,b_=f['dir'],f['esq']
        if (a[...,3]>0).sum()>(b_[...,3]>0).sum(): f['esq']=a[:,::-1]
        else: f['dir']=b_[:,::-1]
    f={a:(g if g.size else None) for a,g in f.items()}
    M=(root if root is not None else Ry(yaw))*e; p=np.array([piv[0],24-piv[1],-piv[2]],float)
    lo=np.array([x,-(y+h),-(z+d)],float)-inf; hi=np.array([x+w,-y,-z],float)+inf
    cn.caixa(lo,hi,f,M@Rx(rx),np.array(pos,float)+M@p)
def lhama(cn,pos=(0,0,0),yaw=0,e=1,passo=0,cab=0,cor='creamy',manto=True):
    for n,i in((f'llama/{cor}',0),('llama/decor/trader_llama',.5)):
        if i and not manto: continue
        t=ab(E+n+'.png'); k=dict(inf=i,yaw=yaw,pos=pos,e=e,TW=128); P=(0,7,-6)
        for uv,b in(((0,0),(-2,-14,-10,4,4,9)),((0,14),(-4,-16,-6,8,18,6)),((17,0),(-4,-19,-4,3,3,2)),((17,0),(1,-19,-4,3,3,2))): cx(cn,t,uv,b,P,cab,**k)
        cx(cn,t,(29,0),(-6,-10,-7,12,18,10),(0,5,2),90,**k)
        for x,z,s in((-3.5,6,1),(3.5,6,-1),(-3.5,-5,-1),(3.5,-5,1)): cx(cn,t,(29,29),(-2,0,-2,4,14,4),(x,10,z),s*passo,**k)
def vendedor(cn,pos=(0,0,0),yaw=0,e=1,cab=0,passo=0):
    t=ab(E+'wandering_trader.png'); k=dict(yaw=yaw,pos=pos,e=e); h=dict(k,yaw=yaw+cab)
    cx(cn,t,(0,0),(-4,-10,-4,8,10,8),**h);cx(cn,t,(32,0),(-4,-10,-4,8,10,8),inf=.5,**h);cx(cn,t,(24,0),(-1,-1,-6,2,4,2),(0,-2,0),**h)
    cx(cn,t,(30,47),(-8,-8,-6,16,16,1),rx=-90,**h)
    cx(cn,t,(16,20),(-4,0,-3,8,12,6),**k);cx(cn,t,(0,38),(-4,0,-3,8,20,6),inf=.5,**k)
    for uv,b in(((44,22),(-8,-2,-2,4,8,4)),((44,22),(4,-2,-2,4,8,4)),((40,38),(-4,2,-2,8,4,4))): cx(cn,t,uv,b,(0,3,-1),-43,**k)
    for x,s in((-2,1),(2,-1)): cx(cn,t,(0,22),(-2,0,-2,4,12,4),(x,12,0),s*passo,**k)
def porco(cn,pos=(0,0,0),yaw=0,e=1,passo=0,arq=None):
    t=ab(arq or E+'pig/pig.png'); k=dict(yaw=yaw,pos=pos,e=e)
    cx(cn,t,(0,0),(-4,-4,-8,8,8,8),(0,12,-6),**k);cx(cn,t,(16,16),(-2,0,-9,4,3,1),(0,12,-6),**k);cx(cn,t,(28,8),(-5,-10,-7,10,16,8),(0,11,2),90,**k)
    for x,z,s in((-3,7,1),(3,7,-1),(-3,-5,-1),(3,-5,1)): cx(cn,t,(0,16),(-2,0,-2,4,6,4),(x,18,z),s*passo,**k)
def salmao(cn,pos=(0,0,0),yaw=0,e=1):
    t=ab(E+'fish/salmon.png'); k=dict(yaw=yaw,pos=pos,e=e,TW=32)
    for uv,b,p in(((0,0),(-1.5,-2.5,0,3,5,8),(0,20,0)),((0,13),(-1.5,-2.5,0,3,5,8),(0,20,8)),((22,0),(-1,-2,-3,2,4,3),(0,20,0)),((20,10),(0,-2.5,0,0,5,6),(0,20,16)),((2,1),(0,0,0,0,2,3),(0,15.5,5)),((0,2),(0,0,0,0,2,4),(0,15.5,7))): cx(cn,t,uv,b,p,**k)
def tropical(cn,c1,c2,pos=(0,0,0),yaw=0,e=1):
    k=dict(yaw=yaw,pos=pos,e=e,TW=32)
    for n,c in(('tropical_a',c1),('tropical_a_pattern_1',c2)):
        t=tint(ab(E+f'fish/{n}.png'),c); i=0 if c is c1 else .04
        for uv,b,p in(((0,0),(-1,-1.5,-3,2,3,6),(0,22,0)),((22,-6),(0,-1.5,0,0,3,6),(0,22,3)),((10,-5),(0,-3,0,0,3,6),(0,20.5,-3))): cx(cn,t,uv,b,p,inf=i,**k)
def tartaruga(cn,pos=(0,0,0),yaw=0,e=1,nada=0):
    t=ab(E+'turtle/big_sea_turtle.png'); k=dict(yaw=yaw,pos=pos,e=e,TW=128)
    cx(cn,t,(3,0),(-3,-1,-3,6,5,6),(0,19,-10),**k);cx(cn,t,(7,37),(-9.5,3,-10,19,20,6),(0,11,-10),90,**k);cx(cn,t,(31,1),(-5.5,3,-13,11,18,3),(0,11,-10),90,**k)
    for uv,b,p in(((1,23),(-2,0,0,4,1,10),(-3.5,22,11)),((1,12),(-2,0,0,4,1,10),(3.5,22,11)),((27,30),(-13,0,-2,13,1,5),(-5,21,-4)),((27,24),(0,0,-2,13,1,5),(5,21,-4))): cx(cn,t,uv,b,p,nada,**k)
if __name__=='__main__':
    print(os.listdir(E+'fish'),os.listdir(E+'pig'),os.listdir(E+'turtle'))
    c=Image.new('RGB',(1500,640),(120,130,140))
    def s(fn,k,yaw=45,pitch=30,**a):
        cn=Cena(60,60,30,48,S=2,yaw=yaw,pitch=pitch); fn(cn,**a); i=cn.sai().resize((300,300),0); c.paste(i,(k%5*300,k//5*310),i)
    s(lhama,0);s(vendedor,1,yaw=-15);s(porco,2);s(salmao,3,e=2);s(lambda cn,**a:tropical(cn,(60,120,220),(240,150,40),**a),4,e=3)
    s(tartaruga,5,yaw=90);s(lhama,6,yaw=0,pitch=8);
    def al(cn): lhama(cn,yaw=-65,passo=15)
    s(al,7,yaw=0,pitch=8); s(lambda cn:vendedor(cn,yaw=-25),8,yaw=0,pitch=8); s(lambda cn:boneco(cn,pele('wide/steve'),slim=False,yaw=-20),9,yaw=0,pitch=8)
    c.save('/home/user/w/b.png')
