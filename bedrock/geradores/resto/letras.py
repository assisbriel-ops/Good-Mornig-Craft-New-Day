"""font/default8.png do Bedrock: a letra da GM (font/ascii, accented, nonlatin_european) na ordem do Bedrock.
uso: python3 letras.py <repo da GM> <saida>. As casas tem 8x8, entao maiuscula com acento fica com o corpo mais baixo."""
import sys,os,shutil
import numpy as np
from PIL import Image
R,O=[x.rstrip('/')+'/' for x in sys.argv[1:3]];F=R+'assets/minecraft/textures/font/'
ab=lambda n:np.array(Image.open(F+n+'.png').convert('RGBA'))[...,3]>127
A,AC,NL=ab('ascii'),ab('accented'),ab('nonlatin_european')
asc=lambda c:A[ord(c)//16*8:ord(c)//16*8+8,ord(c)%16*8:ord(c)%16*8+8].copy()
ACL='ÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏ ÐÑÒÓÔÕÖÙÚÛÜÝàáâã äåæçìíîïñòóôõöùú ûüýÿĀāĂăĄąĆćĈĉĊċ ČčĎďĐđĒēĔĕĖėĘęĚě ĜĝḠḡĞğĠġĢģĤĥĦħĨĩ ĪīĬĭĮįİıĴĵĶķĹĺĻļ ĽľĿŀŁłŃńŅņŇňŊŋŌō ŎŏŐőŒœŔŕŖŗŘřŚśŜŝ ŞşŠšŢţŤťŦŧŨũŪūŬŭ'.split()
NLL={0:'¡‰\xad·₴≠¿×ØÞһðøþΑΒ',1:'ΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣ',2:'ΤΥΦΧΨΩαβγδεζηθικ',3:'λμνξοπρςστυφχψωЂ',11:'013456789+-=()i™',14:'          ¢¤¥©®µ'}
def ac(c):
    for r,l in enumerate(ACL):
        if c in l:return AC[r*12:r*12+12,l.index(c)*9:l.index(c)*9+9]
def nl(c):
    for r,l in NLL.items():
        if c in l:i=l.index(c);return NL[r*8:r*8+8,i*8:i*8+8].copy()
def marca(c,topo=5):
    a=ac(c)[:topo];l=np.where(a.any(1))[0];a=a[l[0]:l[-1]+1]
    if len(a)>2:a=a[:2]
    x=np.where(a.any(0))[0];return a[:,x[0]:x[-1]+1]
M=dict(g=marca('à'),a=marca('á'),c=marca('â'),t=marca('ã'),d=marca('ä'),r=marca('å'),b=marca('ğ'),k=marca('č'),p=marca('ċ'));M['i']=M['b'][::-1]
def corpo(c):
    if c=='i':a=np.zeros((8,8),bool);s=ac('ı')[3:11,:8];return s
    a=asc(c)
    if c.isupper():a=np.concatenate([np.zeros((2,8),bool),a[[0,2,3,4,6]],a[7:8]])
    a[:2]=0;return a
def junto(c,m):
    a=corpo(c);k=M[m]
    if c.isupper() and m in 'ga':k=np.array([[1,1,0]] if m=='g' else [[0,1,1]],bool)     # um risco solto: nao encosta na letra baixa
    x=np.where(a[2:7].any(0))[0];l=x[-1]-x[0]+1;d=k.shape[1]
    if d>l:a=np.roll(a,(d-l)//2-x[0],1);x0=0
    else:x0=x[0]+(l-d+(m=='a'))//2
    a[:len(k),x0:x0+d]|=k;return a
def estreita(a):
    a=a[3:11]
    if a[:,8].any():a=np.delete(a,min(range(1,8),key=lambda i:((a[:,i]!=a[:,i+1]).sum(),a[:,i].sum())),1)   # tira a coluna que menos faz falta
    return a[:,:8]
def des(t):
    a=np.zeros((8,8),bool)
    for y,l in enumerate(t.split('/')):
        for x,c in enumerate(l):a[y,x]=c=='#'
    return a
D={'ß':'.##../#..#./#.#../#..#./#..#./#.##.//','§':'.###/#.../.##./#..#/.##./...#/###.','½':'#...#/#..#./#.#../.#.##/#...#/#..#./...##','¼':'#...#/#..#./#.#../.#.#./#.###/#...#/....#','∞':'//.#.#./#.#.#/#.#.#/.#.#.','∩':'.##./#..#/#..#/#..#/#..#/#..#/#..#','‐':''}
P={}
for m,l in dict(g='ÀA ÈE èe ìi òo ùu àa',a='ÁA ÍI ÓO ÚU ÉE ée áa íi óo úu',c='ÂA ÊE ÔO ŴW ŵw êe âa îi ôo ûu',t='ÕO ãa õo ñn ÑN',d='ËE üu äa ëe ïi ÄA öo ÿy ÖO ÜU',r='åa ÅA',b='ğg',k='žz',p='İI',i='ȇe').items():
    for q in l.split():P[q[0]]=(q[1],m)
T={0:'ÀÁÂÈÊËÍÓÔÕÚßãõğİ',1:'ıŒœŞşŴŵžȇ§©™®',8:'ÇüéâäàåçêëèïîìÄÅ',9:'ÉæÆôöòûùÿÖÜø£Ø×ƒ',10:'áíóúñÑªº¿\0¬½¼¡«»',14:'αβΓπΣσμτΦΘΩδ∞∅∈∩'}
S=A.copy();falta=[]
S[:16]=0
for r,l in T.items():
    for i,c in enumerate(l):
        y,x=r*8,i*8
        if S[y:y+8,x:x+8].any() or c=='\0':continue
        if c in P:g=junto(*P[c])
        elif c in D:g=des(D[c])
        elif nl(c) is not None:g=nl(c)
        elif ac(c) is not None:g=estreita(ac(c))
        else:falta.append(c);continue
        S[y:y+8,x:x+8]=g
print('sem desenho:',falta)
o=np.zeros((128,128,4),np.uint8);o[S]=255
os.makedirs(O+'font',exist_ok=True);Image.fromarray(o,'RGBA').save(O+'font/default8.png');shutil.copyfile(F+'ascii_sga.png',O+'font/ascii_sga.png')
