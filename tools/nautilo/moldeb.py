from molde import *
# molde oficial do filhote (createBabyBodyLayer, 26.4)
FILHOTE=[G(n='casco',o=(-3.5,4,-3.5),s=(7,4,7),uv=(0,0),aberto=1),G(n='saia',o=(-3.5,0,-3.5),s=(7,4,9),uv=(0,11),aberto=1),
 G(n='fundo',o=(-3.5,0,2.5),s=(7,4,0),uv=(23,11)),G(n='corpo',o=(-2.5,.01,1.5),s=(5,4,7),uv=(0,24),aberto=1),
 G(n='cara',o=(-2.5,.01,6.6),s=(5,4,0),uv=(0,35)),G(n='cima',o=(-2.5,2.01,6.4),s=(5,2,2),uv=(24,24),aberto=1),
 G(n='dentro',o=(-1.5,1.01,6.4),s=(3,2,2),uv=(24,32),aberto=1),G(n='baixo',o=(-2.5,.01,6.4),s=(5,2,2),uv=(24,28),aberto=1)]
VB=V.replace('nautilus.png','nautilus_baby.png')
