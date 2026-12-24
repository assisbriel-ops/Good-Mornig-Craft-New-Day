# Botao de alerta (1.21.6), pontinhos de carregando (26.2 e 26.4) e caixinha de digitacao (26.1)
from icones_centro import *
bt,hi,ds=[g('gui/sprites/widget/button'+q) for q in('','_highlighted','_disabled')]
TA=dict(t=(235,194,90,255),T=(200,155,60,255),b=(107,74,30,255),h=(247,216,128,255),s=(0,0,0,62))
TRI='''
.....hT.....
....httT....
....httT....
...httttT...
...htbbtT...
..httbbttT..
..httbbttT..
.htttbbtttT.
.httttttttT.
httttbbttttT
tttttbbttttT
TTTTTTTTTTTT'''.split()
def alerta(q=''):
  a={'':bt,'_highlighted':hi,'_disabled':ds}[q];o=estica(a,20,20,5,5,3,3).copy();t=art(TRI,TA)
  if q=='_disabled':
    l=t[...,:3]@np.array([.3,.59,.11]);t[...,:3]=(l[...,None]*.75+t[...,:3]*.25)*.62
  m=t[...,3]>0
  for y in range(12):
    for x in range(12):
      if m[y,x] and (y==11):o[y+5,x+4,:3]*=.72
  r=o[4:16,4:16];r[m]=t[m];return o
C1,C2,C3=PC['c'],PC['d'],PC['e']
def pontos():
  # 3 quadros de 5x2: um pontinho sobe por vez
  o=np.zeros((6,5,4))
  for f in range(3):
    for i in range(3):
      if i==f:o[f*2,i*2]=C1;o[f*2+1,i*2]=C2
      else:o[f*2+1,i*2]=C3
  return o
def preedit():
  # papel GM com beirinha de madeira clara; o texto do jogo e preto
  p=g('item/paper').reshape(-1,4);p=p[p[:,3]>200][:,:3];p=p[np.argsort(p.sum(1))];c=p[int(len(p)*.85)];r=np.random.default_rng(2)
  o=np.zeros((20,200,4));o[...,3]=255;o[...,:3]=np.clip(c*(1+r.normal(0,.010,(20,200)))[...,None],0,255)
  b=g('gui/sprites/widget/button')[4:16,20:180,:3].mean((0,1))
  for y in range(20):
    for x in range(200):
      e=min(x,199-x,y,19-y)
      if e==0:o[y,x,:3]=b*(1.05 if y<19 else .8)
      elif y==18:o[y,x,:3]*=.93
  for y in(0,19):
    for x in(0,199):o[y,x]=0
  return o
