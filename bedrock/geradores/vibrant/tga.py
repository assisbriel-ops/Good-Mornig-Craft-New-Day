"""Le e grava TGA de 32 bits (o Pillow falha em alguns TGA comprimidos do original)."""
import numpy as np
from PIL import Image
def ler(p):
    if not p.endswith('.tga'):return np.array(Image.open(p).convert('RGBA'))
    b=open(p,'rb').read();t=b[2];w=b[12]|b[13]<<8;h=b[14]|b[15]<<8;n=b[16]//8;o=18+b[0]
    if n==1 or t not in(2,10):return np.array(Image.open(p).convert('RGBA'))
    if t==2:a=np.frombuffer(b,np.uint8,w*h*n,o)
    else:
        r=bytearray()
        while len(r)<w*h*n:
            c=b[o];o+=1;k=(c&127)+1
            if c&128:r+=b[o:o+n]*k;o+=n
            else:r+=b[o:o+n*k];o+=n*k
        a=np.frombuffer(bytes(r[:w*h*n]),np.uint8)
    a=a.reshape(h,w,n)
    if not b[17]&32:a=a[::-1]
    q=np.full((h,w,4),255,np.uint8);q[...,:3]=a[...,2::-1]
    if n==4:q[...,3]=a[...,3]
    return q
def gravar(p,a):
    h,w=a.shape[:2];c=bytearray(18);c[2]=2;c[12:16]=bytes([w&255,w>>8,h&255,h>>8]);c[16]=32;c[17]=8
    open(p,'wb').write(bytes(c)+a[::-1][...,[2,1,0,3]].tobytes())
