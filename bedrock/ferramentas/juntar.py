"""Copia <frente>/para-a-base/ para pacote/. uso: python3 juntar.py FRENTE [--trocar]
Para se um arquivo ja existir com outro conteudo; --trocar so depois de conferir de quem e."""
import os,sys,shutil,filecmp
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));S=f'{B}/{sys.argv[1]}/para-a-base';P=B+'/pacote'
if not os.path.isdir(S):sys.exit('nao existe: '+S)
fs=[os.path.relpath(os.path.join(d,f),S) for d,_,x in os.walk(S) for f in x]
c=[f for f in fs if os.path.exists(P+'/'+f) and not filecmp.cmp(S+'/'+f,P+'/'+f,False)]
if c and '--trocar' not in sys.argv:sys.exit('JA EXISTEM, diferentes:\n'+'\n'.join(sorted(c)))
for f in fs:os.makedirs(os.path.dirname(P+'/'+f),exist_ok=True);shutil.copyfile(S+'/'+f,P+'/'+f)
print('copiados',len(fs),'trocados',len(c))
