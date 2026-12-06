"""Integer verification of the printed 9-element monoid and its four-term projective resolution."""
import json,itertools
from pathlib import Path
import sympy as sp
names='1abcduvwt'
table=['1abcduvwt','aab abaaaa','bab abaaaa','ccd cdcccc','dcd cdcccc','uab abaaau','vab ab aava','wab ab uawa','tab cd aaat']
table=[s.replace(' ','') for s in table]
assert all(len(t)==9 for t in table)
mul_table=[[names.index(c) for c in row] for row in table]
for a,b,c in itertools.product(range(9),repeat=3):
    assert mul_table[mul_table[a][b]][c]==mul_table[a][mul_table[b][c]]
e={c:sp.eye(9).col(i) for i,c in enumerate(names)}
def prod(x,y):
    out=sp.zeros(9,1)
    for i in range(9):
        for j in range(9):
            if x[i] and y[j]:out[mul_table[i][j]]+=x[i]*y[j]
    return out
one,a,b,c,d,u,v,w,t=(e[n] for n in names)
generators=[a,t-a,w-a,one-w]
bases=[[a,c],[u-a,t-a],[v-a,w-a],[one-w,b-a,d-c,u-a,t-a]]
def coords(base,x):
    m=sp.Matrix.hstack(*base)
    y,p=m.gauss_jordan_solve(x)
    assert not p.rows and all(v.q==1 for v in y)
    return y
for idemp,base in zip(generators,bases):
    assert prod(idemp,idemp)==idemp
    for h in e.values():
        coords(base,prod(h,idemp))
    for h in base:
        assert prod(h,idemp)==h
maps=[sp.Matrix([[1,1]])]
for j,m in enumerate([c-a,u-a,v-a],1):
    maps.append(sp.Matrix.hstack(*(coords(bases[j-1],prod(h,m)) for h in bases[j])))
maps.append(sp.Matrix.hstack(*(coords(bases[3],prod(h,b-a)) for h in bases[0]),*(coords(bases[3],h) for h in bases[1])))
from sympy.matrices.normalforms import smith_normal_form
prev=None
for m in maps:
    s=smith_normal_form(m,domain=sp.ZZ)
    assert all(abs(s[i,i]) in (0,1) for i in range(min(s.shape)))
    if prev is not None:assert prev*m==sp.zeros(prev.rows,m.cols) and m.rank()+prev.rank()==m.rows
    prev=m
assert maps[0].rank()==1 and maps[-1].rank()==maps[-1].cols
# The group completion sends any element whose powers stabilize to the identity.
for i in range(9):
    x=i
    for step in range(9):
        y=mul_table[x][i]
        if y==x:break
        x=y
    else:raise AssertionError('nonstabilizing power')
# Tensor the left projectives Rf with the trivial right module; this is the
# image of the integer scalar aug(f). P4 is the sum of P0 and P1.
ranks=list(map(lambda p:abs(int(sum(p))),generators))
assert ranks==[1,0,0,0]
data={'table':table,'associativity_equations':729,'free_abelian_differentials':[[[int(v) for v in row] for row in m.tolist()] for m in maps],'tensor_chain_ranks':[1,0,0,0,1],'all_powers_stabilize':True}
Path(__file__).with_name('sphere-nine.json').write_text(json.dumps(data,indent=1)+'\n')
print('729 associative triples; all integral kernels have the claimed primitive images; trivial-tensor ranks 1,0,0,0,1.')
