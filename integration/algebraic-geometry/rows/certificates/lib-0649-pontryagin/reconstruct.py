"""Reproduce the ordinary-bar chain in HOPF_MINORS.tex, lines 24447–24542."""
from collections import Counter
from functools import lru_cache,reduce
from itertools import product
from math import gcd
from pathlib import Path
import json

def features(m):
    x,a,b=m
    return tuple((a+x*i)%8 for i in range(8)),tuple((b+x*i)%8 for i in range(8))

one=(1,0,0)
acts=[one]+[(0,i,j) for i in range(8) for j in range(8)]
acts+=sorted(set(product(range(8),repeat=3))-set(acts),key=features)
ix={a:i for i,a in enumerate(acts)}
@lru_cache(None)
def mul(r,s):
    x,a,b=acts[r]; y,c,d=acts[s]
    return ix[(x*y%8,(a+x*c)%8,(d+y*b)%8)]

e=ix[0,0,0]
E=[ix[0,i,0] for i in range(8)]
D=[i for i in range(512) if i not in E]

def add(dst,src,scale):
    for k,v in src.items(): dst[k]+=scale*v
    return dst

def act(r,chain):
    out=Counter()
    for word,n in chain.items():out[(mul(r,word[0]),)+word[1:]]+=n
    return out

def contract(chain):
    return Counter({(0,)+w:n for w,n in chain.items() if w[0]!=0 and n})

def trivial(chain):return Counter({k:v for k,v in chain.items() if v})

def compare(vector,bases,images):
    out=Counter()
    for index,scalar in vector.items():
        for typ,img in zip(bases,images):
            basis=E if typ=='E' else D
            if index>=len(basis):
                index-=len(basis)
                continue
            actor=basis[index]
            add(out,act(actor,img),scalar)
            break
        else:raise IndexError(index)
    return out

def fmt(s):
    return dict(tuple(map(int,x.split(':'))) for x in s.split())

def image(vec,bases,images,typ):
    lifted=contract(compare(fmt(vec),bases,images))
    proj=act(e,lifted)
    return proj if typ=='E' else add(lifted,proj,-1)

f0=[Counter({(e,):1})]
f1=[image('0:-1 1:1','E',f0,'D')]
v2=['1:1','0:-1 1:-1 57:1','0:1 112:1','0:1 64:-1 120:1','0:1 72:-1 128:1']
f2=[image(v,'D',f1,typ) for v,typ in zip(v2,'EDDDD')]
v3=['0:7 1:-7 8:-1 9:1 10:1 11:1 12:1 13:1 14:1 120:-1 121:-1 122:-1 123:-1 124:-1 125:-1 126:-1 512:-1 513:-1 569:1','512:-1 624:1','0:1 1:-1 8:-1 9:-1 72:1 73:1 128:-1 1016:-1 1017:-1 1073:1','592:-1 1096:1','0:2 1:-2 8:-1 10:-1 80:1 81:1 82:1 136:-1 137:-1 1520:-1 1521:-1 1577:1','576:-1 1184:1 1584:1','640:-1 1520:1 1592:1']
f3=[image(v,'EDDDD',f2,'D') for v in v3]
yvals=['1:-1 4:1 5:1 6:1','1:-1','1:1 2:1 3:1 6:-2 7:-2','1:-1','1:1 2:-1','1:-2','1:1']
y=Counter()
for ys,img in zip(yvals,f3):
    for j,n in fmt(ys).items():add(y,act(ix[0,0,j],img),n)
z=trivial(Counter({word[1:]:-v for word,v in contract(y).items()}))
bd=Counter()
for (a,b,c,d),n in z.items():
    for w,sign in [((b,c,d),1),((mul(a,b),c,d),-1),((a,mul(b,c),d),1),((a,b,mul(c,d)),-1),((a,b,c),1)]:
        if 0 not in w:bd[w]+=n*sign
assert not trivial(bd) and len(z)==936 and reduce(gcd,z.values())==1
def evaluation(reduced):
    def f(r,s):
        v=acts[r][2]*acts[s][1]
        return v%8 if reduced else v
    def cob(r,s,t):
        return f(s,t)-f(mul(r,s),t)+f(r,mul(s,t))-f(r,s)
    return sum(n*(f(a,b)*f(c,d)+f(mul(mul(a,b),c),d)*cob(a,b,c)+f(a,mul(mul(b,c),d))*cob(b,c,d)) for (a,b,c,d),n in z.items())
values=[evaluation(False),evaluation(True)]
assert values==[-28,-28],values
out=Path(__file__).parent
(out/'bar-cycle.json').write_text(json.dumps([list(w)+[v] for w,v in sorted(z.items())],separators=(',',':'))+'\n')
print(json.dumps({'actors':len(acts),'normalized_words':len(z),'coefficient_gcd':reduce(gcd,z.values()),'boundary_terms':len(trivial(bd)),'two_integer_evaluations':values,'modulo_16':values[0]%16}))
