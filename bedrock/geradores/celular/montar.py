"""Remonta a entrega do celular inteira: pinturas (arte.py), telas (telas.py) e a prancha de previa. uso: python3 montar.py"""
import os,subprocess,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for c in(['arte.py'],['telas.py'],['previa.py','../previas/celular.png','480','216'],['conferir.py']):subprocess.run([sys.executable,*c],check=True,stdout=None if c[0]!='arte.py' else subprocess.DEVNULL)
