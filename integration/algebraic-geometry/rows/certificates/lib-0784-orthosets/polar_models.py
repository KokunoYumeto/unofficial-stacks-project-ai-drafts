"""Finite support lattices from adjacency; run with Python 3."""
from itertools import combinations, product


def subsets(mask):
    result = mask
    while True:
        yield result
        if not result:
            return
        result = (result - 1) & mask


class Orthoset:
    def __init__(self, points, edges):
        self.points = list(points)
        self.full = (1 << len(points)) - 1
        self.neighbours = [0] * len(points)
        for x, y in edges:
            i, j = self.points.index(x), self.points.index(y)
            assert i != j
            self.neighbours[i] |= 1 << j
            self.neighbours[j] |= 1 << i
        self.polar = []
        for a in range(self.full + 1):
            common = self.full
            for i, n in enumerate(self.neighbours):
                if a & (1 << i):
                    common &= n
            self.polar.append(common)
        self.cl = [self.polar[n] for n in self.polar]
        self.closed = [s for s in range(self.full+1) if self.cl[s] == s]

    def mask(self, points):
        return sum(1 << self.points.index(p) for p in points)

    def orthomodular(self):
        return all(self.cl[a | (b & self.polar[a])] == b
                   for a, b in product(self.closed, repeat=2) if a & ~b == 0)

    def distributive(self):
        return all(a & self.cl[b | c] == self.cl[(a & b) | (a & c)]
                   for a, b, c in product(self.closed, repeat=3))

    def figure_failures(self):
        for f in range(self.full + 1):
            if any(f & (1 << i) and f & ~(self.neighbours[i] | (1 << i))
                   for i in range(len(self.points))):
                continue
            for a in subsets(f):
                if self.cl[f] & self.polar[a] != self.cl[f ^ a]:
                    yield f, a


def eight_interval():
    pairs = ['ac', 'ad', 'bc', 'bd']
    edges = [tuple(p) for p in pairs] + [(i, p) for p in pairs for i in p]
    e = Orthoset([*'abcd', *pairs], edges)
    assert len(e.closed) == 20 and not e.orthomodular()
    assert e.cl[e.mask('ab')] == e.mask('ab') and e.polar[e.mask('a')] & e.mask('ab') == 0
    assert not list(e.figure_failures())
    print('Interval example: 20 supports; every clique satisfies figure complementation; orthomodularity fails.')


def ten_element():
    family = {m for m in range(16) if bool(m & 1) == bool(m & 2)} | {1,14}
    order = lambda x, y: x & ~y == 0
    def meet(x, y):
        lower = {v for v in family if order(v,x) and order(v,y)}
        greatest = [m for m in lower if all(order(v,m) for v in lower)]
        assert len(greatest) == 1
        return greatest[0]
    def join(x, y):
        return 15 ^ meet(15 ^ x,15 ^ y)
    for x,y in product(family,repeat=2):
        m,j = meet(x,y),join(x,y)
        assert order(m,x) and order(m,y) and order(x,j) and order(y,j)
        assert meet(x,15^x)==0 and join(x,15^x)==15
    covers={(a,b) for a,b in product(family,repeat=2) if a!=b and order(a,b)
            and not any(c not in (a,b) and order(a,c) and order(c,b) for c in family)}
    assert covers=={(0,1),(1,3),(0,4),(0,8),(3,11),(3,7),(4,12),(4,7),(8,12),(8,11),(12,14),(14,15),(11,15),(7,15)}
    assert join(1,meet(3,14))==1 and len(family)==10
    print('Ten-element inclusion lattice: 100 meets and joins, 14 covers; 1 < 3 but 3 meet 14 = 0 (subset masks).')


def older_supports():
    names='abXpewhg'
    original='ab ap bp ae bw pw eh hg gw'.split()
    for which,extra in [('whole figure',[]),('internal',['Xa','Xb','Xw'])]:
        e=Orthoset(names, original+extra)
        A,B,P=[e.mask(i) for i in 'abp']
        lhs=e.cl[A|B|P]&e.polar[A]
        rhs=e.cl[B|P]
        lhs2=e.cl[A|P]&e.cl[A|B]
        rhs2=e.cl[A]
        fmt=lambda m: ''.join(x for i,x in enumerate(e.points) if m & (1<<i))
        print(which, 'closed sets',len(e.closed),'complement',fmt(lhs),fmt(rhs),'meet',fmt(lhs2),fmt(rhs2))
        if not extra:
            assert (len(e.closed),lhs,rhs,lhs2,rhs2)==(18,e.mask('bpe'),e.mask('bp'),e.mask('aw'),A)
        else:
            assert lhs==e.mask('bXpe')


def other_models():
    p=Orthoset('0123',['01','12','23'])
    c=Orthoset('01234',['01','12','23','34','40'])
    for e,i,j in [(p,'1','2'),(c,'0','1')]:
        f=e.mask(i+j); a=e.mask(i)
        assert e.cl[f]==e.full and e.cl[f]&e.polar[a]!=e.cl[e.mask(j)]
        print('Vertices',len(e.points),'supports',len(e.closed),'figure-complement witness',i,j)
    e=Orthoset('abcxy',['ab','ac','bc','cx','ay'])
    assert len(e.closed)==8 and e.distributive()
    for a,b in combinations('xcay',2):
        assert bool(e.neighbours[e.points.index(a)]&e.mask(b))==(abs('xcay'.index(a)-'xcay'.index(b))==1)
    print('Non-cograph comparability example: induced P4 x-c-a-y, 8-element Boolean support lattice.')


def small_posets():
    total=0
    for n in range(5):
        pairs=list(combinations(range(n),2))
        for m in range(1<<len(pairs)):
            rel={p for i,p in enumerate(pairs) if m & 1<<i}
            le=lambda i,j: i==j or (i,j) in rel
            if any(le(i,j) and le(j,k) and not le(i,k) for i,j,k in product(range(n),repeat=3)):continue
            conditional=True
            for i,j in pairs:
                lo=[v for v in range(n) if le(v,i) and le(v,j)]
                up=[v for v in range(n) if le(i,v) and le(j,v)]
                conditional &= not lo or any(all(le(a,b) for a in lo) for b in lo)
                conditional &= not up or any(all(le(b,a) for a in up) for b in up)
            pts=[(v,v) for v in range(n)]+sorted(rel)
            edges=[(v,w) for v,w in combinations(pts,2) if le(v[1],w[0]) or le(w[1],v[0])]
            assert Orthoset(pts,edges).orthomodular()==conditional
            total+=1
    print('Finite conditional-lattice characterization: all',total,'orders with specified linear extension up to 4 vertices.')


if __name__=='__main__':
    eight_interval()
    ten_element()
    older_supports()
    other_models()
    small_posets()
