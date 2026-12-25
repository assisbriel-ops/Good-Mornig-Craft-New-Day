# Junta o pacote atual + proximas/ (na ordem das versoes) num pacote de teste da 26.4.1.
# Uso: python3 tools/pacote_teste_26_4.py <pasta de saida nova>
import sys
import os,shutil,json
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';P=os.path.join(sys.argv[1],'')
if os.path.exists(P):sys.exit('a pasta de saida ja existe')
shutil.copytree(R+'assets',P+'assets');shutil.copy(R+'pack.png',P)
for v in ['1.21.2','1.21.4','1.21.5','1.21.6','1.21.7','1.21.9','1.21.11','26.1','26.2','26.3','26.4']:
    if os.path.isdir(f'{R}proximas/{v}/assets'):shutil.copytree(f'{R}proximas/{v}/assets',P+'assets',dirs_exist_ok=True)
json.dump({"pack":{"description":"Good Morning Craft: New Day\nTeste para Minecraft 26.4.1","min_format":104,"max_format":104}},open(P+'pack.mcmeta','w'),indent=2,ensure_ascii=False)
