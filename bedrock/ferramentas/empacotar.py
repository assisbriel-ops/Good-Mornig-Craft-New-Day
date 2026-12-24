"""Confere pacote/ e monta GM-interface-bedrock.mcpack. uso: python3 empacotar.py"""
import json,os,re,sys,zipfile,shutil,tempfile
from concurrent.futures import ThreadPoolExecutor
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));P=B+'/pacote';V='/tmp/bedrock-samples/resource_pack/'
fs=sorted(os.path.relpath(os.path.join(d,f),P) for d,_,x in os.walk(P) for f in x);erros=[]
with ThreadPoolExecutor(32) as ex:DADOS=dict(zip(fs,ex.map(lambda f:open(P+'/'+f,'rb').read(),fs)))
TEM=set(fs)
for f in fs:
    if not f.endswith(('.json','.png','.tga')):erros.append('arquivo estranho: '+f)
    if f.endswith('.json'):
        try:t=DADOS[f].decode('utf-8');json.loads(t)
        except Exception as e:erros.append(f'{f}: {e}');continue
        if f.startswith('textures/') and f.endswith(('terrain_texture.json','item_texture.json','flipbook_textures.json')):
            for r in set(re.findall(r'"(textures/[\w/.-]+)"',t)):
                if not any((r+e in TEM or os.path.exists(V+r+e)) for e in('','.png','.tga')):erros.append(f'{f}: sem textura {r}')
        if f.startswith('ui/'):
            for r in set(re.findall(r'"(textures/[\w/.-]+)"',t)):
                r2=r if r.endswith('.png') else r+'.png'
                if not any((q in TEM or os.path.exists(V+q)) for q in(r2,r+'.tga')):erros.append(f'{f}: sem textura {r}')
            if os.path.isdir(V+'ui') and not os.path.exists(V+f) and f!='ui/_ui_defs.json' and f not in json.loads(DADOS['ui/_ui_defs.json'])['ui_defs']:erros.append('tela fora do _ui_defs: '+f)
if erros:print('\n'.join(erros));sys.exit(1)
o=B+'/GM-interface-bedrock.mcpack'
tmp=os.path.join(tempfile.mkdtemp(),'p.mcpack')
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
    for f in fs:z.writestr(f,DADOS[f])
shutil.copyfile(tmp,o)
print('ok',len(fs),'arquivos',os.path.getsize(o)//1024,'KB')
