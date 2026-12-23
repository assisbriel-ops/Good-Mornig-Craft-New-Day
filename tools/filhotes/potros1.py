from potro import *
def px(arq,Lm,Cm):
    v=abrir('assets/minecraft/textures/entity/'+arq); p=v[opaco(v)][:,:3]; l=oklab(p); C=np.hypot(l[:,1],l[:,2]); return np.unique(p[(l[:,0]>Lm[0])&(l[:,0]<Lm[1])&(C>=Cm[0])&(C<Cm[1])],axis=0)
if __name__=='__main__':
    o=adulto('white')[0]['O']; cz=np.unique(o[(lum(o)<.70)],axis=0);          # cinza quente da barriga do adulto
    lt=px('llama/creamy.png',(.72,.92),(.02,.09)); print(len(cz),len(lt))
    ops={1:('white',base(),{}),2:('white',base(cinza=True),dict(C=cz)),3:('creamy',base(),{}),4:('creamy',base(leite=True),dict(L=lt))}
    for n,(c,m,e) in ops.items(): salvar(pinta(c,m,e),f'{OUT}potro-{c}-{n}.png')
    prancha([(H+'horse_white.png','branco, adulto atual',[(1,OUT+'potro-white-1.png','igual à mãe'),(2,OUT+'potro-white-2.png','ainda clareando')]),
             (H+'horse_creamy.png','creme, adulto atual',[(3,OUT+'potro-creamy-3.png','igual à mãe'),(4,OUT+'potro-creamy-4.png','barriga de leite')])],'potros-rodada1.png')
