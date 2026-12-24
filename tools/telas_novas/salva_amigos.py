import sys,json,os
from icones_centro import *
from musica import B as MB
D=sys.argv[1]+'/proximas/%s/assets/minecraft/textures/gui/sprites/friends/'
def sv(v,n,a,sc=None):
  p=D%v+n+'.png';os.makedirs(os.path.dirname(p),exist_ok=True);(a if isinstance(a,Image.Image) else im(a)).save(p)
  if sc:json.dump({'gui':{'scaling':sc}},open(p+'.mcmeta','w'),indent=2)
def ns(a,b):return dict(type='nine_slice',width=a.shape[1],height=a.shape[0],border=b)
mural,bd=FD[21];BT=dict(left=5,top=3,right=5,bottom=3)
bo=g('gui/sprites/widget/button');hi=g('gui/sprites/widget/button_highlighted');di=g('gui/sprites/widget/button_disabled');es=aba(0)
rem=np.zeros((13,14,4));p=pes2(-3)[2:15,:14];rem[p[...,3]>0]=p[p[...,3]>0]
for y,c in((8,'c'),(9,'d')):rem[y,8:14]=PC[c]
for y in(7,10):rem[y,8:14]=0
for v in('26.2','26.4'):
  sv(v,'background',mural,ns(mural,bd));sv(v,'background_dark',mural,ns(mural,bd));sv(v,'list_separator_top',SEP)
  sv(v,'toast_background',MB[10],ns(MB[10],4));sv(v,'illustrations_00',cena_vazia())
  for k in('accept','accept_highlighted','reject','reject_highlighted','cancel','send_request','friends'):sv(v,k,IC[k])
sv('26.2','remove',rem)
for n,a in(('button',bo),('button_highlighted',hi),('button_disabled',di)):sv('26.2',n,a,ns(a,BT))
v='26.4';sv(v,'background_light',luz(21))
for k in('presence_all','presence_limited','presence_none','sort_alphabetical','sort_presence','profile','profile_highlighted'):sv(v,k,IC[k])
for n,a in(('tab',es),('tab_highlighted',hi),('tab_selected',bo),('tab_focused',bo)):sv(v,n,a,ns(a,BT))
