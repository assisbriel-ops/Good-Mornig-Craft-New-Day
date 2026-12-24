"""Filhote aprovado (8): concha do 6 com o bicho do 7 (filhote1.py)."""
from moldeb import *
def filhote():
    a,b=np.array(Image.open('nautilo-6.png')),np.array(Image.open('nautilo-7.png'));o=a.copy()
    for c in FILHOTE[3:]:
        for ((u,v),(w,h),*_r) in faces(c): o[v:v+h,u:u+w]=b[v:v+h,u:u+w]
    return o
if __name__=='__main__': Image.fromarray(filhote()).save('nautilo-8.png')
