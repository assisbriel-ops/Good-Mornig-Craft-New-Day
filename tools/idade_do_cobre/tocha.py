import sys, numpy as np
sys.path.insert(0,'/home/user/assisbriel-ops/good-mornig-craft-new-day/tools')
import gm_tools as g; from gm_tools import *
from PIL import Image, ImageDraw
P=dict(a='#94523F',b='#A85E49',c='#BB6850',d='#D07257',e='#DB9888',f='#E3A494',w='#6F5533',x='#81643E',y='#97774C',g='#5B9F83',h='#77B99D',k='#483326')
hl=ajustar(np.concatenate([de_hex(['#77B99D'])[0],[255]])[None,None],dL=0.12,kC=0.6)[0,0,:3]
def tex(rows):
    t=np.zeros((16,16,4))
    for r,s in rows.items():
        for i,ch in enumerate(s):
            if ch=='.': continue
            t[r,5+i,:3]=hl if ch=='i' else de_hex([P[ch]])[0]; t[r,5+i,3]=255
    return t
O1={5:"..h...",6:"..ih..",7:"..gh..",8:".efdc.",9:".edcb.",10:"..ec..",11:"..ec..",12:".eedb.",13:"..ec..",14:"..ec..",15:"..db.."}
O2={5:"..h...",6:"..ih..",7:".eghb.",8:".fedb.",9:"..ec..",10:"..yx..",11:"..yx..",12:"..ec..",13:"..yx..",14:"..ec..",15:"..yw.."}
O3={5:"..h...",6:"..ih..",7:"..kk..",8:"..ed..",9:".fedc.",10:"efeddb",11:"eeddcb",12:".dccb.",13:"..dc..",14:"..dc..",15:".edcb."}
ops=[tex(O1),tex(O2),tex(O3)]
atual=vanilla('block/copper_torch','1.21.9')
def extra(a):
    t=g._img(a); W=Image.new('RGBA',(48,48),(150,190,230,255))
    st=g._img(abrir(caminho('block/stone_bricks')))
    for c in range(3): W.paste(st,(c*16,32))
    W.paste(t,(16,16),t)
    W=W.resize((48*4,48*4),Image.NEAREST); d=ImageDraw.Draw(W)
    cy=(16+4.8)*4; d.ellipse([24*4-6,cy-6,24*4+6,cy+6],outline=(255,255,255),width=2)
    return W
prancha_revisao(atual,ops,['bico de gás','tocha GM','lamparina'],extra=extra).save('/tmp/w/tocha1.png')
np.save('/tmp/w/tocha_ops.npy',np.stack(ops))
