import sys;sys.dont_write_bytecode=True
sys.path[:0]=['/home/user/assisbriel-ops/good-mornig-craft-new-day/tools','/mnt/project-files/filhotes']
from gm_tools import *
from render3d import faces,render
# molde oficial (NautilusModel, 26.4), y para cima; a boca aponta para +z no arquivo
G=dict
NAUTILO=[G(n='casco',o=(-7,8,-8),s=(14,10,16),uv=(0,0),aberto=1),G(n='saia',o=(-7,0,-8),s=(14,8,20),uv=(0,26),aberto=1),
 G(n='fundo',o=(-7,0,5),s=(14,8,0),uv=(48,26)),G(n='corpo',o=(-5,.01,3.3),s=(10,8,14),uv=(0,54),aberto=1),
 G(n='cara',o=(-5,.01,13.3),s=(10,8,0),uv=(0,76)),
 G(n='cima',o=(-5,4.01,13.3),s=(10,4,4),uv=(54,54),aberto=1),G(n='dentro',o=(-3,2.01,13.8),s=(6,4,4),uv=(54,70),aberto=1),
 G(n='baixo',o=(-5,-.01,13.3),s=(10,4,4),uv=(54,62),aberto=1)]
V='/home/user/assisbriel-ops/good-mornig-craft-new-day/vanilla/1.21.11/textures/entity/nautilus/nautilus.png'
