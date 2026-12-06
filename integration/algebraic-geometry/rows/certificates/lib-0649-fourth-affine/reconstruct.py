"""Reconstruct a mod-16 cochain for twice the cup-square on the fourth affine graph."""
from itertools import product
from collections import deque
from pathlib import Path
import numpy as np
import json
q=8
actors=sorted((c,a,b) for c,a,b in product(range(q),repeat=3) if c%2==0 or b==(c*a+4*(c in (5,7)))%q)
ei=actors.index((1,0,0))
ix={g:i for i,g in enumerate(actors)}
prod=np.array([[ix[c*d%8,(a+c*s)%8,(t+d*b)%8] for d,s,t in actors] for c,a,b in actors])
even=[i for i,(c,a,b) in enumerate(actors) if c%2==0 and c]
units=[i for i,(c,a,b) in enumerate(actors) if c%2]
band={i for i,(c,a,b) in enumerate(actors) if c==0}
def generate(gens):
    tree={ei:None}; todo=[ei]
    for a in todo:
        for j,b in enumerate(gens):
            t=prod[a,b]
            if t not in tree and t not in band:tree[t]=(a,j);todo.append(t)
    return tree
gens=[];tree=generate(gens)
for i in units+even:
    if i not in tree:
        gens.append(i);tree=generate(gens)
print('generators',len(gens),'outside',len(tree),flush=True)
assert len(tree)==224
n=49*len(gens)
ar=np.array(actors)
R=(ar[:,0,None]*np.arange(8)+ar[:,1,None])%8
L=(ar[:,0,None]*np.arange(8)+ar[:,2,None])%8
F=np.outer(np.arange(8),np.arange(8))
def correction(r,s):return -2*actors[r][1]*actors[s][2]*F
# Coefficients and affine constant of every cochain entry on a Cayley spanning tree.
def make(X, unit):
    V=np.zeros((len(actors),8,8,*X.shape[3:]),dtype=np.uint8)
    for i in band:
        V[i,...,unit]=(-2*actors[i][1]*actors[i][2]*F)%16
    for t,pair in tree.items():
        if pair is None:continue
        r,j=pair;s=gens[j]
        value=X[j][L[r]]-X[j][L[r,0]]+V[r][:,R[s]]-V[r][:,R[s,0],None]
        value[...,unit]+=correction(r,s).astype(np.uint8)
        V[t]=value%16
    return V
X=np.zeros((len(gens),8,8,n+1),np.uint8)
for j in range(len(gens)):
 for a,b in product(range(1,8),repeat=2):X[j,a,b,49*j+7*(a-1)+b-1]=1
V=make(X,-1)
def rel(r,j,a,b):
 s=gens[j];z=prod[r,s]
 v=(X[j,L[r,a],b]-X[j,L[r,0],b]-V[z,a,b]+V[r,a,R[s,b]]-V[r,a,R[s,0]])%16
 v[-1]=(int(v[-1])+int(correction(r,s)[a,b]))%16
 return v
piv={}
def insert(row):
 todo=[row.copy()]
 while todo:
  w=todo.pop()
  for j in np.flatnonzero(w[:-1]):
   if not w[j]:continue
   # Earlier elimination can create a new first nonzero pivot to the right,
   # so the loop restarts after each elimination.
   break
  j=0
  while True:
   nz=np.flatnonzero(w[j:n])
   if not len(nz):
    if w[-1]:raise RuntimeError('inconsistent modular equations')
    break
   j+=int(nz[0]); val=int(w[j]);d=val&-val
   if j in piv and d>=piv[j][0]:
    e,old=piv[j];w[j:]=(w[j:]-(val//e)*old[j:])%16;j+=1;continue
   w=(w*pow(val//d,-1,16))%16
   if j in piv:todo.append(piv[j][1])
   piv[j]=(d,w)
   if d>1:todo.append((w*(16//d))%16)
   break
def solution():
 x=np.zeros(n+1,np.uint8);x[-1]=1
 for j in sorted(piv,reverse=True):
  d,w=piv[j]; v=(-int(w@x))%16
  assert v%d==0
  x[j]=v//d
 return x
def residuals(x):
 H=(V@x)%16; G=(X@x)%16
 for j,s in enumerate(gens):
  for r in tree:
   z=prod[r,s];v=(G[j][L[r]]-G[j][L[r,0]]-H[z]+H[r][:,R[s]]-H[r][:,R[s,0],None]+correction(r,s))%16
   for a,b in np.argwhere(v!=0):yield (r,j,int(a),int(b))
rng=np.random.default_rng(237)
for i in range(16):
 x=solution();fails=list(residuals(x))
 print('round',i,'pivots',len(piv),'violations',len(fails),flush=True)
 if not fails:break
 for k in rng.choice(len(fails),min(len(fails),n+60),replace=False):insert(rel(*fails[k]))
else:raise RuntimeError('round limit')
H=(V@x)%16
checks=0
for r in range(len(actors)):
 for s in range(len(actors)):
  z=prod[r,s];v=(H[s][L[r]]-H[s][L[r,0]]-H[z]+H[r][:,R[s]]-H[r][:,R[s,0],None]+correction(r,s))%16
  assert not np.any(v)
  checks+=v.size
print('verified all',checks,'identities',flush=True)
dst=Path(__file__).parent
(dst/'cochain.json').write_text(json.dumps({'actors':actors,'generators':gens,'cochain':H.tolist(),'checks':checks},separators=(',',':'))+'\n')
