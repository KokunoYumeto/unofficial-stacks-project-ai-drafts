"""Check the ring lift in FINMON D.21, the Q8 base and the six-element cup cocycle."""
from itertools import combinations, product
from collections import defaultdict
import json


def cyclic_ring():
    n = 23
    one = [1] + [0] * (n - 1)
    norm = [1] * n
    residues = {0} | {x*x % n for x in range(1, n)}
    omega = [int(i in residues) for i in range(n)]

    def lin(*terms):
        return [sum(c * v[i] for c, v in terms) for i in range(n)]

    def mul(a, b):
        c = [0] * n
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[(i+j) % n] += x*y
        return c

    assert mul(norm, norm) == lin((23, norm))
    assert mul(norm, omega) == lin((12, norm))
    assert lin((1, mul(omega, omega)), (-1, omega), (6, one)) == lin((6, norm))
    off1 = lin((1, omega), (-1, one), (-1, norm))
    off2 = lin((2, omega), (-1, norm))
    assert mul(off1, off2) == lin((-12, one))
    e = [[lin((4,one)), off1], [off2, lin((-3,one))]]
    q = [[lin((int(i==j),one),(-1,e[i][j])) for j in range(2)] for i in range(2)]
    def mm(a,b):
        return [[lin(*[(1,mul(a[i][r],b[r][j])) for r in range(2)]) for j in range(2)] for i in range(2)]
    assert mm(e,e)==e and mm(q,q)==q
    assert mm(e,q)==mm(q,e)==[[[0]*n for _ in range(2)] for _ in range(2)]
    sizes=[sum(abs(c) for row in m for entry in row for c in entry) for m in (e,q)]
    assert sizes==[42,42]
    return dict(omega_support=sorted(residues),projector_sizes=sizes, e_augmentation=[[sum(a) for a in row] for row in e])


def quaternion_base():
    def multiply(x,y):
        a,s=divmod(x,2)
        b,t=divmod(y,2)
        if a==0 or b==0: axis=max(a,b)
        elif a==b: axis,s=0,s^1
        else:
            axis=6-a-b
            s ^= int((a,b) not in {(1,2),(2,3),(3,1)})
        return 2*axis+(s^t)
    G=range(8)
    assert all(multiply(multiply(a,b),c)==multiply(a,multiply(b,c)) for a,b,c in product(G,repeat=3))
    faces={frozenset(v) for n in range(1,5) for v in combinations(G,n) if len({x//2 for x in v})==n}
    def moved(f,g):
        return frozenset(multiply(g,x) for x in f)
    def key(f):return tuple(sorted(f))
    representatives={min((moved(f,g) for g in G),key=key) for f in faces}
    assert len(faces)==80 and len(representatives)==10
    steps=defaultdict(list)
    for i,j,g in product(representatives,representatives,G):
        if moved(i,g)<=j and (i!=j or g!=0):steps[i].append(j)
    lengths={i:1 for i in representatives};counts=[]
    for _ in range(4):
        counts.append(sum(lengths.values()))
        lengths={i:sum(lengths[j] for j in steps[i]) for i in representatives}
    assert counts==[10,58,96,48] and sum(lengths.values())==0
    return dict(objects=10,arrows=10+counts[1],nondegenerate_chains=counts)


def six_element_monoid():
    elements=[0,1]+list(product(range(2),repeat=2))
    def m(a,b):
        if isinstance(a,int) and isinstance(b,int):return a^b
        if isinstance(a,int):return (a^b[0],b[1])
        if isinstance(b,int):return (a[0],a[1]^b)
        return (a[0],b[1])
    def f(a):return a if isinstance(a,int) else 1^a[1]
    def h(a):return a if isinstance(a,int) else 1^a[0]
    def u(a,b):return f(a)*h(b)
    for a,b,c in product(elements,repeat=3):
        assert m(m(a,b),c)==m(a,m(b,c))
        assert u(b,c)^u(m(a,b),c)^u(a,m(b,c))^u(a,b)==0
    assert all(m(a,a)==a for a in elements[2:])
    assert m(1,(0,0))==(1,0) and u(1,1)==1
    return dict(elements=len(elements),associative_triples=216,cocycle_triples=216,unit_group_restriction=1)


if __name__=='__main__':
    print(json.dumps(dict(cyclic=cyclic_ring(),quaternion=quaternion_base(),six=six_element_monoid()),indent=2))
