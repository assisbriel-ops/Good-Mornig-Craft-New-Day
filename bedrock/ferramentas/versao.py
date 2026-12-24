"""Muda a versao do pacote. uso: python3 versao.py 0.3.0"""
import json,sys,os
p=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'pacote/manifest.json');m=json.load(open(p,encoding='utf-8'));v=[int(x) for x in sys.argv[1].split('.')]
m['header']['version']=v;m['modules'][0]['version']=v;json.dump(m,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False);print(v)
