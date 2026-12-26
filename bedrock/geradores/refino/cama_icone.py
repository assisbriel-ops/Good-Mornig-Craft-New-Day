"""Icone da cama em pe, montado com a propria cama da GM (entity/bed do Java), na pose do jogo.
uso: python3 cama_icone.py PASTA_DAS_CAMAS_DO_JAVA SAIDA [TAMANHO=32]"""
import sys,os
import numpy as np
from PIL import Image
CORES='white orange magenta light_blue yellow lime pink gray silver cyan purple blue brown green red black'.split()
def desenha(tex,N,S=12,yaw=40,pitch=33):
    t=np.array(tex.convert('RGBA')).astype(float);M=N*S
    cy,sy,cp,sp=[f(np.radians(v)) for v in(yaw,pitch) for f in(np.cos,np.sin)]
    proj=lambda L,W,H:(L*cy+W*sy,-(L*sy-W*cy)*sp-H*cp,(L*sy-W*cy)*cp-H*sp)   # x, y, fundura
    cs=[proj(L,W,H) for L in(0,32) for W in(0,16) for H in(0,9)]
    x0,x1=min(c[0] for c in cs),max(c[0] for c in cs);y0,y1=min(c[1] for c in cs),max(c[1] for c in cs)
    e=(M-(1.0*S if N>16 else 0))/max(x1-x0,y1-y0);ox=(M-(x1-x0)*e)/2-x0*e;oy=(M-(y1-y0)*e)/2-y0*e
    cor=np.zeros((M,M,4));z=np.full((M,M),1e9);X,Y=np.meshgrid(np.arange(M)+.5,np.arange(M)+.5)
    def face(o,u,v,nu,nv,busca,luz):
        # o + a*u + b*v ; a em 0..nu, b em 0..nv
        p0=np.array(proj(*o));pu=np.array(proj(*u))-np.array(proj(0,0,0));pv=np.array(proj(*v))-np.array(proj(0,0,0))
        A=np.array([[pu[0],pv[0]],[pu[1],pv[1]]])*e;I=np.linalg.inv(A);dx=X-(p0[0]*e+ox);dy=Y-(p0[1]*e+oy)
        a=I[0,0]*dx+I[0,1]*dy;b=I[1,0]*dx+I[1,1]*dy;m=(a>=0)&(a<nu)&(b>=0)&(b<nv)
        f=p0[2]+a*pu[2]+b*pv[2];m&=f<z;ty,tx=busca(a[m].astype(int),b[m].astype(int));c=t[ty,tx].copy();c[:,:3]*=luz
        ok=c[:,3]>0;iy,ix=np.where(m);cor[iy[ok],ix[ok]]=c[ok];z[iy[ok],ix[ok]]=f[m][ok]
    linha=lambda L:np.where(L<16,43-L,21-(L-16))                       # comprimento -> linha na folha (pe embaixo)
    face((0,0,9),(1,0,0),(0,1,0),32,16,lambda a,b:(linha(a),6+b),1.0)          # cima
    face((0,16,3),(1,0,0),(0,0,1),32,6,lambda a,b:(linha(a),27-b),.86)         # lado
    face((0,0,3),(0,1,0),(0,0,1),16,6,lambda a,b:(22+b,22+a),1.0)              # pe da cama
    for L in(0,29):
        for W in(0,13):
            face((L,W+3,0),(1,0,0),(0,0,1),3,3,lambda a,b:(5-b,50+a),.86)
            face((L,W,0),(0,1,0),(0,0,1),3,3,lambda a,b:(5-b,53+a),.72)
    al=cor[...,3:]/255;q=(cor[...,:3]*al).reshape(N,S,N,S,3).sum((1,3));w=al.reshape(N,S,N,S,1).sum((1,3))
    s=np.zeros((N,N,4));on=w[...,0]>S*S*.45;s[on,:3]=(q/np.maximum(w,1e-6))[on];s[on,3]=255
    return Image.fromarray(np.clip(s.round(),0,255).astype('uint8'),'RGBA')
if __name__=='__main__':
    B,O=sys.argv[1:3];N=int(sys.argv[3]) if len(sys.argv)>3 else 32
    for c in CORES:desenha(Image.open(os.path.join(B,('light_gray' if c=='silver' else c)+'.png')),N).save(os.path.join(O,f'bed_{c}.png'))
