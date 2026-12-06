"""Recompute the coefficient determinant, Cartier contractions and tangent data in IIIc."""
from itertools import permutations
from operator import xor
from functools import reduce
def mul(a,b):
    v=0
    while b:
        if b&1: v ^= a
        b >>= 1
        a <<= 1
        if a & 64:a ^= 67
    return v
def dot(a,b):return reduce(xor,(mul(x,y) for x,y in zip(a,b)),0)
def prod(v):
    n=1
    for a in v:n=mul(n,a)
    return n
def det(a):return reduce(xor,(prod(a[i][j] for i,j in enumerate(p)) for p in permutations(range(len(a)))),0)
def tensor(a,b):return [mul(x,y) for x in a for y in b]
def grad(s,point):
    (x,y),(z,w)=point
    assert mul(y,y)^y == mul(mul(x,x),x) and mul(w,w)^w == mul(mul(z,z),z)
    assert dot(s,tensor([1,x,y],[1,z,w]))==0
    return [dot(s,tensor([0,1,mul(x,x)],[1,z,w])),dot(s,tensor([1,x,y],[0,1,mul(z,z)]))]
def check(s,pts,D,Q,ratio=None,trans=None):
    square=[mul(a,a) for a in s]
    assert det([s[i:i+3] for i in [0,3,6]])==D and dot(square,s[::-1])==Q
    g=[grad(s,pt) for pt in pts]
    if ratio is not None:
        assert g[1]==[mul(ratio,a) for a in g[0]]
        assert det([g[0],g[2]])==trans
    else:
        assert det([g[0],g[1]])==0
        u=[3,5,56,20,4,38,38,12,0]
        mat=[[[0,1,0],[0,0,1],[0,0,0]],[[1,0,0],[0,0,0],[0,0,1]],[[0,0,0],[1,0,0],[0,1,0]]]
        for r in range(3):
            for t in range(3):
                weights=[dot(s,[mul(mat[a][r][i],mat[b][t][j]) for a in range(3) for b in range(3)]) for i in range(3) for j in range(3)]
                assert dot(u,weights)==square[3*r+t]
        values=[dot(u,tensor([1,*pt[0]],[1,*pt[1]])) for pt in pts]
        assert values[0]^values[1]==60
check([38,14,10,47,47,43,30,4,8],[((17,52),(8,53)),((18,35),(19,10))],43,0)
check([24,2,49,5,40,45,54,16,46],[((24,23),(56,26)),((51,23),(23,34)),((57,25),(55,21))],55,32,31,41)
check([37,55,55,1,1,2,61,1,5],[((3,44),(14,44)),((18,34),(50,30)),((12,26),(25,53))],62,1,35,49)
print('Verified three coefficient determinants, three Cartier pairings, tangent tests and the tacnode contraction.')
