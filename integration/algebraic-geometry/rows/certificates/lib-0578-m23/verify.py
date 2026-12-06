"""Integral linear and cup-product checks for the explicitly displayed monoid."""
import json
from collections import Counter
from itertools import product
from pathlib import Path
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

names = ['1'] + [f'x{i}{j}' for i in range(3) for j in range(5)] + list('abcdefg')
pairs = [('012', '01234')] + [(str(i)*3, str(j)*5) for i in range(3) for j in range(5)]
pairs += list(zip('002 002 010 202 202 202 212'.split(), '02200 41144 04034 03300 12211 40044 00334'.split()))
def compose(f, g):
    return ''.join(f[int(i)] for i in g)
table = [[pairs.index((compose(a,c), compose(d,b))) for c,d in pairs] for a,b in pairs]
assert len(set(pairs)) == 23 and all(table[table[i][i]][i]==table[i][i] for i in range(23))
def poly(words):
    result=Counter()
    for word in words.split():
        result[names.index(word.lstrip('-'))] += -1 if word.startswith('-') else 1
    return result
e, c, f, a = map(poly, ['x00','c -x00','1 -c','a -x00'])
summands = [[e],[c],[e,f],[a,a],[e]]
differentials = [
    [['x10 -x00']],
    [['x03 -x00'],['c d -g -x00']],
    [['x00 -x20','b e -f -x01'],['','a -x00']],
    [['x02 -x00','x00 -x02']]
]
def left(m, p):
    r=Counter()
    for n, coefficient in p.items():
        r[table[m][n]] += coefficient
    return r
def vector(summand):
    return [v.get(n,0) for v in summand for n in range(23)]
def matrix(generators):
    return Matrix.hstack(*(Matrix(vector([left(m,p) for p in g])) for g in generators for m in range(23)))
def divisors(mat):
    d=smith_normal_form(mat,domain=ZZ)
    return [abs(int(d[i,i])) for i in range(min(d.shape)) if d[i,i]]
ranks=[[matrix([[g]]).rank() for g in level] for level in summands]
assert ranks == [[3],[10],[3,10],[4,4],[3]]
D=[]
chains=[{(names.index('x00'), ()):1}]
generators={0:chains}
for n, displayed in enumerate(differentials,1):
    cols=[[poly(z) for z in image] for image in displayed]
    mat=matrix(cols)
    dom=matrix([[g if i==j else Counter() for j in range(len(summands[n]))] for i,g in enumerate(summands[n])])
    cod=matrix([[g if i==j else Counter() for j in range(len(summands[n-1]))] for i,g in enumerate(summands[n-1])])
    assert mat*dom==mat and cod*mat==mat
    assert (D[-1]*mat).is_zero_matrix if D else all(sum(mat[:,j])==0 for j in range(mat.cols))
    D.append(mat)
    new=[]
    for eps,components in zip(summands[n],cols):
        ch=Counter()
        for p,old in zip(components,chains):
            for u,cu in p.items():
                for (v,w),cv in old.items():
                    z=table[u][v]
                    if z:
                        for t,ct in eps.items():
                            ch[t,(z,)+w] += ct*cu*cv
        new.append({k:v for k,v in ch.items() if v})
    generators[n]=chains=new
smith=[divisors(M) for M in D]
assert smith==[[1]*r for r in [2,8,5,3]]
lam={(1,1):1,(1,2):1,(2,2):1,(4,1):1,(3,1):-1}
def coc(u,v):
    return lam.get((int(pairs[u][1][0]),int(pairs[v][0][0])),0)
assert all(coc(v,w)-coc(table[u][v],w)+coc(u,table[v][w])-coc(u,v)==0 for u,v,w in product(range(23),repeat=3))
values=[sum(c*(coc(*w) if n==2 else coc(*w[:2])*coc(*w[2:])) for (t,w),c in generators[n][0].items()) for n in [2,4]]
assert values==[-1,1]
result={'size':len(pairs),'multiplications':23**2,'cocycle_triples':23**3,'left_ideal_ranks':ranks,'nonzero_smith_invariants':smith,'bar_pairings':values}
print(json.dumps(result,indent=2))
