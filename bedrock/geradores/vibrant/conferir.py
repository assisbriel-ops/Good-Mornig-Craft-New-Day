"""Confere a entrega. uso: python3 conferir.py <pasta pacote/> <entrega>"""
import sys,os,json,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tga import ler
from concurrent.futures import ThreadPoolExecutor
P,S=sys.argv[1:3];er=[];n=0
def acha(b):
    for e in('.tga','.png'):
        if os.path.exists(b+e):return b+e
fs=[os.path.relpath(d+'/'+f,S) for d,_,x in os.walk(S) for f in x]
for f in fs:
    if len(f)>80:er.append('caminho longo '+f)
    if f.endswith('_mers.tga') and acha(P+'/'+f[:-4]) and not os.path.exists(S+'/'+f[:-9]+'.texture_set.json'):er.append('nome ja usado '+f)
    if not f.endswith('.json'):continue
    j=json.load(open(S+'/'+f))
    if not f.endswith('.texture_set.json'):continue
    n+=1;t=j['minecraft:texture_set'];d=os.path.dirname(f)+'/'
    c=acha(P+'/'+d+t['color']);m=S+'/'+d+t['metalness_emissive_roughness_subsurface']+'.tga'
    if t['color']!=os.path.basename(f)[:-17]:er.append('nome '+f)
    if not c or not os.path.exists(m):er.append('falta imagem '+f);continue
    a,b=ler(c),ler(m)
    if a.shape!=b.shape:er.append(f'tamanho {f} {a.shape} {b.shape}')
falta=[]
for q in('blocks','entity','items','models','painting','particle','particles','trims'):
    for d,_,x in os.walk(P+'/textures/'+q):
        for f in x:
            b,e=os.path.splitext(os.path.relpath(d+'/'+f,P))
            if e in('.png','.tga') and not b.endswith('_mers') and not os.path.exists(S+'/'+b+'.texture_set.json'):falta.append(b)
print(n,'materiais,',len(fs),'arquivos; sem material:',falta[:20]);print('\n'.join(er) or 'sem erros');sys.exit(bool(er or falta))
