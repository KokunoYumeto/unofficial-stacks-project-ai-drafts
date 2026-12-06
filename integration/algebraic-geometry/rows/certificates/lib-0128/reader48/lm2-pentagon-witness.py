from functools import lru_cache
from collections import Counter
Q={'xxxyxyy':3,'xxxyyxy':3,'xxyxyxy':1,'xxyxyyy':-3,'xxyyxyy':-3,'xxyyyxy':-3,'xyxyxyy':-1}
V='abc'; mon=lambda x:{x:1}
def plus(*args):
 r=Counter()
 for sign,pg in args:
  for w,c in pg.items():r[w]+=sign*c
 return {w:c for w,c in r.items() if c}
def triv():return {v:{} for v in V}
def gen(i,j):
 d=triv();x=V[i-1]
 if j==4:
  for y in V:d[y]=plus((1,mon(x+y)),(-1,mon(y+x)))
 else:
  y=V[j-1];d[x]=plus((1,mon(x+y)),(-1,mon(y+x)));d[y]=plus((-1,d[x]))
 return d
def sumder(*ds):return {w:plus(*[(sg,d[w]) for sg,d in ds]) for w in V}
def apply(d,F):
 r=Counter()
 for w,c in F.items():
  for i,v in enumerate(w):
   for u,e in d[v].items():r[w[:i]+u+w[i+1:]]+=c*e
 return {w:c for w,c in r.items() if c}
def comm(d,b):return {s:plus((1,apply(d,b[s])),(-1,apply(b,d[s]))) for s in V}
def val(x,y):
 @lru_cache(None)
 def b(w):
  if len(w)==1:return x if w=='x' else y
  k=next(i for i in range(1,len(w)) if all(w[i:]<w[j:] for j in range(i+1,len(w))));return comm(b(w[:k]),b(w[k:]))
 return sumder(*[(c,b(w)) for w,c in Q.items()])
t12,t13,t23,t24,t34=map(lambda z:gen(*z),[(1,2),(1,3),(2,3),(2,4),(3,4)])
add=lambda x,y:sumder((1,x),(1,y))
P=sumder((1,val(t12,add(t23,t24))),(1,val(add(t13,t23),t34)),(-1,val(t23,t34)),(-1,val(add(t12,t13),add(t24,t34))),(-1,val(t12,t23)))
print('coefficient for aaaaa'+'bcb in P(q7)(a):',P['a']['aaaaabcb']);assert P['a']['aaaaabcb']==16
