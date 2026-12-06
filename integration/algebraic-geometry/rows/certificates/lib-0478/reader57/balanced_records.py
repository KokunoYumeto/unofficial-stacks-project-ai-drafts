"""Check the second formal-height example by enumerating satisfying local triples."""
from collections import Counter
from itertools import product
from math import comb, prod
def local(clause,variables):
    allowed=[row for row in product((0,1),repeat=len(variables)) if clause(dict(zip(variables,row)))]
    return Counter(tuple(map(sum,zip(*w))) for w in product(allowed,repeat=3))
def totals(clauses):
    counts=[(v,local(f,v)) for v,f in clauses]
    result=sum(prod(comb(3,a) for a in margin)*prod(c[tuple(margin[i] for i in v)] for v,c in counts) for margin in product(range(4),repeat=3))
    solutions=sum(all(f(dict(enumerate(x))) for v,f in clauses) for x in product((0,1),repeat=3))
    return solutions,result,(result-solutions**2)//2
unary=lambda j: ((j,),lambda r:r[j]==1)
first=[((0,),lambda r:True),unary(1),unary(2)]
other=[((0,1,2),lambda r:not r[0] or not r[1] or r[2]),((0,1,2),lambda r:r[0] or not r[1] or r[2]),((0,2),lambda r:not r[0] or r[2]),unary(1)]
assert totals(first)==(2,20,8) and totals(other)==(2,1622,809)
print(totals(first),totals(other))
