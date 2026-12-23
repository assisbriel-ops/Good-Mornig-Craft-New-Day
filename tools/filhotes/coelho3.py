from coelho2 import *
def cinzas(q0,q1):
    v=velho('white_splotched'); p=v[opaco(v)][:,:3]; l=oklab(p); L=l[:,0]; return np.unique(p[(L>q0)&(L<q1)&(np.hypot(l[:,1],l[:,2])<.02)],axis=0)
def cinzinha(r):                                        # orelhas e patas cinza claro, em degrade
    o=dict(frente=['99','70','50','30'],tras=['99','88','55','22'],dir=['9','7','5','2'],cima=['99'],baixo=['00']); oe=dict(o,frente=[s[::-1] for s in o['frente']])
    return nariz(mescla(filhote(r),COELHINHO,dict(orelhaD=o,orelhaE=oe,mao=[0,4,8],pe=dict(cima=['88','66','33'],frente=['88'],dir=['863'],tras=['33'],baixo=['88']*3)),cinzas(.70,.76)),r)
Z=lambda n,w:['0'*w]*n
def manchas(t,molde,arte,olhos):                        # manchas feitas a mao, continuas entre as faces, com um tom do meio na beira
    def beira(m):
        h,w=len(m),len(m[0]); g=lambda j,i:0<=j<h and 0<=i<w and m[j][i]=='9'
        return [''.join('3' if m[j][i]=='0' and (g(j-1,i)+g(j+1,i)+g(j,i-1)+g(j,i+1))>1 else m[j][i] for i in range(w)) for j in range(h)]
    n=mescla(t,molde,{k:{f:beira(m) for f,m in v.items()} for k,v in arte.items()},cinzas(.70,.76))
    for y,x in olhos.values(): n[y,x]=t[y,x]
    return n
ORE=dict(frente=['99','90','90','90'],tras=['99']*4,dir=['9']*4,cima=['99'],baixo=['99']); OREe=dict(ORE,frente=[x[::-1] for x in ORE['frente']])
def adulto_malhado(r):                                  # as manchas do adulto GM, agora emendando no molde novo
    t=rabo_suave(adulto('white'),'white',COELHO); m=adulto(r)
    for c in COELHO:
        if c['n'][:-1] in('orelha','mao','pe'):
            for (u,v),(w,h),*_ in faces(c): t[v:v+h,u:u+w]=m[v:v+h,u:u+w]
    return manchas(t,COELHO,dict(cabeca=dict(cima=['99000','99900','99900','99900','99000'],frente=['99000','99000','99000','90000','00000'],dir=['99999','99999','99990','99900','00000'],esq=Z(5,5),tras=['00099','00009']+Z(3,5)),
      corpo=dict(cima=['99999999','99999999','99999990','09999900','00999000']+Z(5,8),dir=['0000000999','0000000999','0000009999','0000009999','0000000999','0000000099'],
        esq=['0000000099','0000000099','0000000999','0000000009']+Z(2,10),tras=['99999999']*4+['00999999','00009999'])),{0:(23,5)})
def malhado(r):                                         # filhote com as mesmas manchas do adulto
    return manchas(filhote('white'),COELHINHO,dict(orelhaD=ORE,cabeca=dict(cima=['99000','99900','99900','99000'],frente=['99000','99000','90000','00000'],dir=['9999','9990','9900','0000'],esq=Z(4,4),tras=['00099']+Z(3,5)),
      corpo=dict(cima=['9999','9999','9990','0900','0000','0000'],dir=['000999','000999','000099'],esq=['000099','000009','000000'],tras=['9999','9999','0999'])),{0:(5,4)})
def fraque(r):                                          # as duas orelhas, bochechas e o bumbum cinza, frente branca
    return manchas(filhote('white'),COELHINHO,dict(orelhaD=ORE,orelhaE=OREe,cabeca=dict(cima=['99099']*4,frente=['99099','99099','90009','00000'],dir=['9999','9999','9990','0000'],tras=['99099','99099']+Z(2,5)),
      corpo=dict(cima=['9999','9999','9999','0990','0000','0000'],dir=['000999','000999','000099'],tras=['9999']*3,baixo=['9999','0990']+Z(4,4))),{0:(5,4),1:(5,8)})
c2_ad=ad
import coelho2; coelho2.ad=lambda r:adulto_malhado(r) if r=='white_splotched' else c2_ad(r)
if __name__=='__main__':
    monta({15:('white',filhote,'igual ao adulto'),16:('white',cinzinha,'orelhas e patas cinza claro'),17:('white_splotched',malhado,'igual ao adulto'),18:('white_splotched',fraque,'duas orelhas e bumbum cinza')},[('white',15,16),('white_splotched',17,18)],'coelho-rodada5.png')
