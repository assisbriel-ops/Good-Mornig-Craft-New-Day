from base import *
J=vanilla_java();amb=[]
for f in sorted(glob.glob(V+'**/*',recursive=True)):
    n=f[len(V):]
    if n.split('/')[0] not in('items','models','map','trims','particle') or not f.endswith('.png'):continue
    if n.startswith('items/bundle'):continue
    c=sorted(x for x in J.get(chave(abre(f)),()) if x in GM)
    if len({chave(gm(x)) for x in c})>1:amb.append((n,c))
print(len(amb));[print(*x) for x in amb]
