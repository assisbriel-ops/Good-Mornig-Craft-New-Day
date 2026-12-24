import sys,os,math,numpy as np
REPO=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','')

from kit import *
TEXD=REPO+'assets/minecraft/textures/'
def ramp(n,k=7,lo=.06,hi=.96):
    a=np.array(Image.open(TEXD+n+'.png').convert('RGBA')); w=a.shape[1]; a=a[:w].reshape(-1,4)
    L=oklab(a[a[:,3]>127][:,:3].astype(float)); L=L[np.argsort(L[:,0])]
    q=[int((lo+(hi-lo)*i/(k-1))*(len(L)-1)) for i in range(k)]; r=max(2,len(L)//40)
    return np.array([L[max(0,i-r):i+r].mean(0) for i in q])
def P(r,t):
    t=np.clip(t,0,1)*(len(r)-1); i=np.clip(np.floor(t).astype(int),0,len(r)-2); f=np.asarray(t-i)[...,None]
    return r[i]*(1-f)+r[i+1]*f
def fim(t,arq,g=.011):
    t.grao(g); t.moldura()
    a=np.rint(t.img()).clip(0,255).astype(int)
    for y in range(1,t.h-1):
        for x in range(1,t.w-1):
            for d in (1,-1,2,-2,3):
                v=a[y,x,:3]
                if (v==a[y,x-1,:3]).all() or (v==a[y-1,x,:3]).all(): a[y,x,:3]=np.clip(v+d,0,255)
                else: break
    Image.fromarray(a.astype(np.uint8)).convert('RGB').save(arq)
