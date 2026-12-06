"""Recompute the ternary Gale-colouring census, including stabilizer signs."""
from collections import deque
from itertools import permutations, product
from math import prod
import numpy as np
import sympy as sp

B=[
[(0,0,1),(0,1,0),(1,0,-1),(1,0,0),(1,1,-1),(1,1,0)],
[(0,0,1),(0,1,0),(0,1,1),(1,0,0),(1,0,1)],
[(0,0,1),(0,1,0),(0,1,1),(1,0,0)],
[(0,0,1),(0,1,0),(1,-1,-1),(1,0,0)],
[(0,0,1),(0,1,0),(1,0,0)]]
TABLE=[
[('113777','-'),('131377','1'),('131637','01'),('131657','01'),('131673','01'),
 ('131675','01'),('131677','0'),('131677','1'),('131737','1'),('131756','01'),
 ('131757','1'),('131773','1'),('131775','1'),('131777','-'),('133337','1'),
 ('133537','1'),('133557','1'),('133567','1'),('133577','-'),('173537','-')],
[('31737','01'),('33337','01'),('71337','01'),('71733','01'),('71737','0'),('71737','1')],[],[],[]]
COUNT=[(63450,21978,24300,17172,20),(2310,1410,0,900,6),(14,14,0,0,0),(14,14,0,0,0),(0,0,0,0,0)]

def masks(m):
    return [i for i in range(3) if m>>i&1]
def inversion_parity(a):
    return sum(x>y for j,x in enumerate(a) for y in a[j+1:])%2
def maps(cols):
    k=len(cols)
    signed=[(tuple(t*x for x in b),(i,t)) for i,b in enumerate(cols) for t in [-1,1]]
    lookup=dict(signed)
    basis=[cols.index(tuple(int(j==i) for j in range(3))) for i in range(3)]
    # Images of the coordinate basis determine the integral map.
    V=np.array(cols,dtype=int).T; maps=set()
    for items in permutations(signed,3):
        U=np.array([t[0] for t in items],dtype=int).T
        a,b,c=U.T
        if abs(a@np.cross(b,c))!=1: continue
        w=[lookup.get(tuple(z)) for z in (U@V).T]
        if all(t is not None for t in w):
            maps.add(tuple((j+1)*sig for j,sig in w))
    def compose(f,g):
        return tuple((1 if b>0 else -1)*f[abs(b)-1] for b in g)
    ident=tuple(range(1,k+1)); subgroup={ident}; generators=[]
    for u in sorted(maps):
        if u in subgroup:continue
        generators.append(u);stack=list(subgroup)
        while stack:
            x=stack.pop()
            for g in generators:
                y=compose(g,x)
                if y not in subgroup:
                    stack.append(y);subgroup.add(y)
    assert subgroup==maps
    return [(u,[0]*k) for u in generators]+[(ident,[b[d] for b in cols]) for d in range(3)]
def compile_generator(m,p):
    b=[];perm=[abs(x)-1 for x in m]
    for j,x in enumerate(m):
        sign=1 if x>0 else -1;tab=[None]
        for s in range(1,8):
            colors=[(sign*c+p[perm[j]])%3 for c in masks(s)]
            tab.append((sum(1<<c for c in colors),inversion_parity(colors)))
        b.append(tab)
    inv=[(a,z) for a in range(len(m)) for z in range(a+1,len(m)) if perm[a]>perm[z]]
    return perm,b,inv
def apply(gen,state):
    perm,b,inv=gen;res=[0]*len(state);odd=0
    for j,m in enumerate(state):
        res[perm[j]],o=b[j][m];odd^=o
    odd^=sum((state[a].bit_count()%2)*(state[z].bit_count()%2) for a,z in inv)%2
    return tuple(res),odd
def min_support(cols,state,zero):
    return min(sum(sum((c+sum(v*w for v,w in zip(t,b)))%3!=0 for c in masks(m))
                   for b,m in zip(cols,state))+(1 if '1'in zero else 0)
               for t in product(range(3),repeat=3))

def verify():
    for i,cols in enumerate(B):
        autom=[compile_generator(*g) for g in maps(cols)]
        nc=odd=short=surv=orbits=0;seen_templates=set()
        tpl={(tuple(map(int,s)),z) for s,z in TABLE[i]}
        for z in ['-','0','1','01']:
            valid={q for q in product(range(1,8),repeat=len(cols))
                   if sum(v.bit_count() for v in q)+(0 if z=='-' else len(z))==13}
            nc+=len(valid)
            while valid:
                root=valid.pop();stack=[root];parity={root:0};rev=False
                while stack:
                    s=stack.pop()
                    for g in autom:
                        t,change=apply(g,s);o=change^parity[s]
                        if t in parity:rev|=o!=parity[t]
                        else:
                            valid.remove(t);parity[t]=o;stack.append(t)
                size=len(parity)
                if rev:odd+=size
                elif min_support(cols,root,z)<=6:short+=size
                else:
                    surv+=size;orbits+=1
                    hits={t for t in tpl if t[1]==z and t[0] in parity}
                    assert len(hits)==1
                    seen_templates.update(hits)
        assert seen_templates==tpl
        assert (nc,odd,short,surv,orbits)==COUNT[i]
        print(i+1,nc,odd,short,surv,orbits,flush=True)
if __name__=='__main__':
    verify()
