"""Enumerate the integrally liftable affine graphs on all eight residues."""
from check import coordinate_changes, closure, identity, multiply, orbit
from collections import Counter
from itertools import product
import json

def subgroups():
    start=frozenset({identity})
    seen={start}; todo=[(start,())]
    for group,gens in todo:
        for h in coordinate_changes:
            if h in group: continue
            new=gens+(h,)
            generated=frozenset(closure(new,[0]*len(new)))
            if generated not in seen:
                seen.add(generated);todo.append((generated,new))
    return [(tuple(sorted(g)),s) for g,s in todo]

def solvable(A,b):
    # Eliminate the complete cyclic system modulo 64, taking a pivot
    # with minimum two-adic valuation before every reduction.
    m=64
    aug=[[v%m for v in row]+[r%m] for row,r in zip(A,b)]
    for c in range(7):
        order=lambda x: ((x&-x) if x else m)
        d,i,j=min((order(row[j]),i,j) for i,row in enumerate(aug[c:],c)for j in range(c,7))
        if d==m:
            return all(row[-1]==0 for row in aug[c:])
        aug[c],aug[i]=aug[i],aug[c]
        for row in aug:row[c],row[j]=row[j],row[c]
        scale=pow(aug[c][c]//d,-1,m)
        aug[c]=[scale*v%m for v in aug[c]]
        p=aug[c]
        if p[-1]%d:return False
        for i in range(c+1,len(aug)):
            v=aug[i][c]//d
            if v:aug[i]=[(a-v*k)%m for a,k in zip(aug[i],p)]
    return all(row[-1]==0 for row in aug[7:])

def main():
    kept=[];assignments=0; classes=0; passed=0; group_counts=Counter()
    for group,gens in subgroups():
        group_counts[len(group)]+=1
        cocycles=set()
        for values in product(range(8),repeat=len(gens)):
            B=closure(gens,values)
            if B:cocycles.add(tuple(B[g] for g in group))
        assignments+=len(cocycles)
        representatives={min(orbit(group,b)) for b in cocycles}
        classes+=len(representatives)
        A=[[int((u*x+z)%8==i)-int(z==i)-int(x==i) for i in range(1,8)]
           for u,z in group for x in range(1,8)]
        for b in sorted(representatives):
            if solvable(A,[8*v*x for v in b for x in range(1,8)]):
                kept.append((group,b));passed+=len(orbit(group,b))
    maximal=[]
    for group,b in kept:
        if not any(len(H)>len(group) and set(group)<=set(H) and b in orbit(group,[a[H.index(g)] for g in group])for H,a in kept):
            maximal.append([group,b])
    assert sorted(group_counts.items())==[(1,1),(2,15),(4,19),(8,15),(16,7),(32,1)]
    assert (assignments,classes,passed,len(kept),len(maximal))==(811,172,587,128,4)
    assert all(len(g)==32 for g,b in maximal)
    for group,b in maximal:
        expected=[[fn(u,A)%8 for u,A in group]for fn in [lambda u,A:0,lambda u,A:4*A,lambda u,A:2*u*A,lambda u,A:u*A+4*(u in (5,7))]]
        assert sum(tuple(v) in orbit(group,b)for v in expected)==1
    return dict(subgroup_counts=group_counts,total_assignments=assignments,total_classes=classes,integral_assignments=passed,integral_classes=len(kept),maximal=maximal)
if __name__=='__main__':print(json.dumps(main(),indent=2))
