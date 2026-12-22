from gatos1 import *
import gatos1
_f=gatos1.familias
def familias2(r):
    if r in('red','black'): return _f(r)
    v=abrir(A+r+'.png'); m=opaco(v).copy(); m[24:28,:8]=0; m[6,5:10]=0
    px=v[m][:,:3]; l=oklab(px); L=l[:,0]; C=np.hypot(l[:,1],l[:,2]); p=lambda *q:np.array([v[y,x,:3] for y,x in q]); f={}
    if r=='siamese':
        f['O']=px[(L>.74)]; f['W']=px[L>.86]; f['D']=f['F']=px[L<.40]; f['M']=px[(L>.40)&(L<.72)]
        f['E']=p((6,6),(6,8)); f['P']=p((26,3)); f['g']=p((26,2),(26,4)); f['G']=p((27,2),(27,4)); f['Q']=p((27,3))
    else:
        f['O']=px[(L>.62)&(C>.09)]; f['D']=px[(L<.52)&(C<.07)&(C>.03)]; f['F']=px[(L>.36)&(L<.60)&(C>.07)]; f['W']=px[(L>.90)&(C>.02)]
        f['E']=p((6,6),(6,8)); f['w']=p((6,5),(6,9)); f['P']=p((26,3)); f['g']=p((26,2),(26,4)); f['G']=p(*[(27,x) for x in range(1,6)]); f['Z']=p((2,7),(3,7),(4,7),(5,7),(6,7))
    return f
gatos1.familias=familias2
gatos1.BASE.update(siamese=dict(O=.875,W=.91,D=.335,F=.34,M=.56),ocelot=dict(O=.775,D=.43,F=.52,W=.95))
_p=gatos1.pinta
def pinta2(r,partes,seed=3):                            # cores contadas (olho, nariz, focinho) nao variam
    f=familias2(r); t=np.zeros((32,32,4)); R=np.random.default_rng(seed)
    for x,y,linhas,luz in partes:
        for j,s in enumerate(linhas):
            for i,k in enumerate(s):
                fam=f[k]
                if k not in BASE[r]: cor=fam[(i+j)%len(fam)]
                else:
                    a=BASE[r][k]+luz[min(j,len(luz)-1)]*dict(W=.4,D=.4).get(k,1)+R.normal(0,.008)
                    o=np.argsort(abs(oklab(fam)[:,0]-a))[:6]; viz=[t[y+j,x+i-1,:3] if x+i else None,t[y+j-1,x+i,:3] if y+j else None]
                    o=[q for q in o if not any(z is not None and (fam[q]==z).all() for z in viz)] or list(o); cor=fam[R.choice(o[:4])]
                t[y+j,x+i]=[*cor,255]
    return t
gatos1.pinta=lambda r,p,seed=3:(_p if r in('red','black') else pinta2)(r,p,seed)
CHs=dict(queixo=['WWWWW']*4,nuca=['OOOOO']*4)
cinco=gato(['OODOO','ODDDO','DDDDD','DDDDD'],(['OOOD','OOMD','OOOM','OOOO'],['OOOD','OOMD','OOOM','OOOO']),['DDDDD','DEDED','DDDDD','OMMMO'],CHs,
 ['DDDD','DDDD','MDDO','OMDO','OOMO','OOOO','OOOO'],(['DDMOOOO','DMOOOOO','MOOOOOO'],['DDDMOOO','DDMOOOO','MOOOOOO']),
 ['OOOO','OWWO','WWWW'],['DDDD','MDDM','OMMO'],['WWWW']*7,'DDDDD',[['OOOOOO','DDDDDD']]*4,['MDM','gPg','GQG','GGG'],'DM')
seis=gato(['OOOOO','OOOOO','OOOOO','OOMOO'],(['OOOO','OOOO','OOOO','OOOO'],)*2,['OMMMO','MEMEM','MMMMM','OOOOO'],CHs,
 pl(4,7),(pl(7,3),pl(7,3)),['OWWO','WWWW','WWWW'],pl(4,3),['WWWW']*7,'DDMOO',[['OOOOOO','MMMMMM']]*4,['OMO','gPg','WQW','WWW'],'MW')
CHo=dict(queixo=['WWWWW']*4,nuca=['OOOOO','OODOO','OOOOO','OOOOO'])
sete=gato(['OOOOO','DOOOO','OOZOO','OOZOD'],(['OOOO','ODOO','OOOO','DOOO'],['OOOO','OOOD','ODOO','OOOO']),['OOZOO','wEZEw','OOOOO','OOOOO'],CHo,
 ['OOOO','DOOO','OOOD','OOOO','ODOO','OOOO','OOOD'],(['OODOOOO','OOOOODO','ODOOOOO'],['ODOOOOO','OOOODOO','OODOOOD']),
 ['OOOO','OWWO','WWWW'],['OOOO','OOOD','OOOO'],['WWWW']*7,'DOOOO',[['OOOOOO','FFFFFF']]*4,['OZO','gPg','GGG','GGG'],'OW')
oito=gato(['ODOOO','ODODO','OOZDO','DOZOD'],(['OOOO','ODDO','OOOO','OODD'],['OOOO','ODDO','OOOO','OODD']),['DOZOD','wEZEw','OOOOO','OOOOO'],CHo,
 ['OOOO','DDOD','DOOD','OOOO','DODD','DOOD','OOOO'],(['ODDOODD','OOOOOOO','DDOODDO'],['ODDOODD','OOOOOOO','OODDOOD']),
 ['OOOO','OWWO','WWWW'],['OOOO','OOOO','OOOO'],['WWWW']*7,'DODOO',[['OOOOOO','FFFFFF']]*4,['OZO','gPg','GGG','GGG'],'DW')
ops2={5:('siamese',cinco,'siamês, igual ao adulto'),6:('siamese',seis,'siamês, recém-nascido'),7:('ocelot',sete,'jaguatirica, igual ao adulto'),8:('ocelot',oito,'jaguatirica, manchas em fileira')}
if __name__=='__main__': prancha(ops2,(('siamese',5,6),('ocelot',7,8)),'gatos-rodada2.png')
