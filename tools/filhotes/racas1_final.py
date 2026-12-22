from racas1 import *                                    # 46 aprovado; 49 = corpo do 47 com a cabeca do 48
def bravo(t,raca):                                      # so troca olhos e boca, como no adulto bravo
    v,a=abrir(P+f'wolf_{raca}.png'),abrir(P+f'wolf_{raca}_angry.png'); b=t.copy()
    m=abs(v-a).max(-1)>12; print(raca,sorted(zip(*map(lambda q:q.tolist(),np.where(m)))))
    for x,xa in((6,5),(9,8)): b[19,x,:3]=a[6,xa,:3]
    b[12:14,22:25,:3]=a[16,3:6,:3]
    return b
def grava(t,raca):
    for s,x in(('_baby',t),('_tame_baby',veste(t)),('_angry_baby',bravo(t,raca))): salvar(x,f'{T}wolf_{raca}{s}.png')
def mistura(corpo,cabeca):
    o=corpo.copy()
    for c in LOBINHO:
        if c['n'] in('cabeca','focinho','orelha'):
            for (u,v),(w,h),*_ in faces(c): o[v:v+h,u:u+w]=cabeca[v:v+h,u:u+w]
    return o
if __name__=='__main__':
    b=abrir(OUT+'woods-46.png'); d=mistura(abrir(OUT+'spotted-47.png'),abrir(OUT+'spotted-48.png')); salvar(d,OUT+'spotted-49.png'); salvar(veste(d),OUT+'spotted-49-manso.png')
    grava(b,'woods'); grava(d,'spotted')
