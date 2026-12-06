"""Integral resolution and bar-cup check for the reflection monoid at q=4."""
import json
from collections import Counter
from pathlib import Path
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

q = 4
one = (1, 0, 0)
p = (0, 0, 0)
t = (1, 0, 1)
g = (3, 1, 0)
c1 = (0, 1, 0)
row_actors = {(0, i) for i in range(q)} | {(1, 0), (3, 1)}
for a, b in [(0, 2), (2, 0)]:
    row_actors.update([((b-a) % q, a), ((a-b) % q, (1-a) % q)])
actors = sorted((h, a, b) for h, a in row_actors for b in range(q))

def multiply(r, s):
    h, a, b = r
    k, c, d = s
    return h*k % q, (a+h*c) % q, (d+k*b) % q

assert len(actors) == 40
assert all(multiply(r,s) in actors for r in actors for s in actors)
E = [(0, a, 0) for a in range(q)]
D = [r for r in actors if r not in E]
def linear(*terms):
    result = Counter()
    for coeff, actor in terms:
        result[actor] += coeff
    return result

def unit(actor):
    return linear((1, actor))

def add(*scaled):
    result = Counter()
    for coeff, term in scaled:
        for a, v in term.items():
            result[a] += coeff*v
    return result

def prod(x, y):
    return linear(*[(c*d, multiply(r,s)) for r,c in x.items() for s,d in y.items()])
def ks(s):
    return linear(*[(1,(0,0,i)) for i in range(1,s)])
def ns(s):
    return linear(*[(1,(1,0,i)) for i in range(s)])
k1 = unit((0,0,1))
u = add((1,unit(t)),(-1,unit(one)),(-1,k1))
gp = add((1,unit(one)),(1,unit(g)))
K = ks(q)
N = ns(q)
C = ks(q-1)
F = linear((q-1,p),(1-q,c1))
U = add((1,C),(-1,unit(one)),(-1,prod(unit(g),ns(q-1))))
modules = [['E'], ['D'], ['E','D','D'], ['E','E','D','D','D']]
boundary = {
    1:[{0:linear((1,c1),(-1,p))}],
    2:[{0:k1},{0:u},{0:gp}],
    3:[{0:linear((q,p)),1:K},{0:linear((-q,p)),1:add((-1,C)),2:k1},
       {1:add((1,N),(-1,K))},{0:F,1:U,2:u},
       {2:linear((1,one),(-1,g))}]
}
def projected(actor, kind):
    if kind == 'E':
        return unit(multiply(actor,p))
    return linear((1,actor),(-1,multiply(actor,p)))
def basis(level):
    return [(j,r) for j,k in enumerate(modules[level]) for r in (E if k=='E' else D)]
def matrix(level):
    previous = basis(level-1)
    indices = {v:i for i,v in enumerate(previous)}
    mat = Matrix.zeros(len(previous),len(basis(level)))
    for col,(j,r) in enumerate(basis(level)):
        for h,term in boundary[level][j].items():
            y = prod(projected(r,modules[level][j]),term)
            kind = modules[level-1][h]
            for a,c in y.items():
                if kind=='D' and a in E:
                    continue
                label = multiply(a,p) if kind=='E' else a
                mat[indices[h,label],col] += c
    return mat
m1,m2,m3 = (matrix(i) for i in (1,2,3))
assert (m1*m2).is_zero_matrix and (m2*m3).is_zero_matrix
ranks=[]
for M in (m1,m2,m3):
    diag=smith_normal_form(M,domain=ZZ).diagonal()
    entries=[abs(int(x)) for x in diag if x]
    assert set(entries)=={1}
    ranks.append(len(entries))
assert ranks[0]==len(E)-1 and ranks[0]+ranks[1]==len(D)
assert ranks[1]+ranks[2]==len(basis(2))

# A bar basis element is (left coefficient, normalized bar word).
def translate(group_ring, chain):
    result = Counter()
    for r, c in group_ring.items():
        for (a,word), d in chain.items():
            result[(multiply(r,a),word)] += c*d
    return result
def contract(chain):
    result = Counter()
    for (a,word), c in chain.items():
        if a!=one:
            result[(one,(a,)+word)] += c
    return result
maps=[[Counter({(p,()):1})]]
for level in (1,2,3):
    following=[]
    for j,terms in enumerate(boundary[level]):
        lifted = Counter()
        for h,term in terms.items():
            lifted.update(translate(term,maps[-1][h]))
        following.append(translate(projected(one,modules[level][j]),contract(lifted)))
    maps.append(following)
def cup_contraction(chain):
    value=0
    for (_,word),c in contract(chain).items():
        r,s,t,u = word
        value += c*r[2]*s[1]*t[2]*u[1]
    return value%q
def lambda2(j, r):
    b=r[2]
    return (0, -int(bool(b)), b*b-q*b+int(bool(b)))[j]
ell=Matrix([[lambda2(j,r) for j,r in basis(2)]])
alpha=Matrix([[int(j==0) for j,r in basis(3)]])
beta=Matrix([[r[2] if j==3 else 0 for j,r in basis(3)]])
assert ell*m3==-(q-1)*alpha+2*beta
for col,(j,r) in enumerate(basis(3)):
    assert cup_contraction(translate(projected(r,modules[3][j]),maps[3][j]))==beta[col]%q
print(json.dumps(dict(modulus=q,actors=len(actors),dimensions=[len(basis(i)) for i in range(4)],smith_ranks=ranks,nonzero_smith_factors=1,cup_and_integral_identity_tests=len(basis(3))),indent=2))
