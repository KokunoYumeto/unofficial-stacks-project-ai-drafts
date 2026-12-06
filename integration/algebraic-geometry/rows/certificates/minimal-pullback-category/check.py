"""Finite cross-check for the unbounded structural proof, using relative posets."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
import json

counts = Counter()

class Poset:
    def __init__(self, top, relations):
        self.vertices = tuple(range(top + 1))
        self.edges = {(x,x) for x in self.vertices} | set(relations)
        for k in self.vertices:
            self.edges |= {(i,j) for i in self.vertices for j in self.vertices
                           if (i,k) in self.edges and (k,j) in self.edges}
        self.chains = [(a,b,c) for a,b in self.edges for c in self.vertices
                       if a != b and b != c and (b,c) in self.edges]
        self.meet = {}
        for x in self.vertices:
            for y in self.vertices:
                lower = [z for z in self.vertices if (z,x) in self.edges and (z,y) in self.edges]
                greatest, = [z for z in lower if all((t,z) in self.edges for t in lower)]
                self.meet[x,y] = greatest

    def two_of_three(self, weak):
        return all(sum(a in weak for a in ((x,y),(y,z),(x,z))) != 2 for x,y,z in self.chains)

    def fibrant(self,weak):
        return {z for z in self.vertices if all((self.meet[x,z],self.meet[y,z]) in weak for x,y in weak)}

    def dimension_obstruction(self,weak,fibrant):
        unseen = set(self.vertices)
        while unseen:
            component = {next(iter(unseen))}
            while True:
                enlarged = component | {a for a,b in weak if b in component} | {b for a,b in weak if a in component}
                if component == enlarged:
                    break
                component = enlarged
            unseen -= component
            if not component & fibrant and all(z in component for x,y in self.edges
                    if x in component and y in component for z in self.vertices
                    if (x,z) in self.edges and (z,y) in self.edges):
                return True
        return False

    def find_common_comparison(self,weak,fibrant):
        choices = [[f for f in sorted(fibrant) if (z,f) in weak] for z in self.vertices]
        for r in product(*choices):
            if all((r[x],r[y]) in self.edges for x,y in self.edges) and all((r[x],r[y]) in weak for x,y in weak):
                return r
        return None

def star(n):
    top = n+1
    return Poset(top, [(0,x) for x in range(1,top+1)] + [(x,top) for x in range(top)])

def identities(pos):
    return {(x,x) for x in pos.vertices}

def star_tests():
    for n in range(6):
        p=star(n)
        edges=sorted(x for x in p.edges if x[0]!=x[1])
        for bits in product([False,True],repeat=len(edges)):
            w=identities(p) | {e for e,on in zip(edges,bits) if on}
            counts['star_weak_labellings'] += 1
            if not p.two_of_three(w):
                continue
            f=p.fibrant(w)
            if p.dimension_obstruction(w,f):
                continue
            assert p.find_common_comparison(w,f) is not None
            counts['star_comparisons'] += 1

def incidence_tests():
    for n in range(1,5):
        pts=tuple(range(1,n+1))
        for l in range(1,min(3,n)+1):
            base=star(l)
            for h in (1,2,3):
                sets=combinations_with_replacement(combinations(pts,l),h)
                for blocks in sets:
                    if any(len(set(x)&set(y))>1 for x,y in combinations(blocks,2)):
                        continue
                    top=n+h+1
                    incid=[(p,n+j+1) for j,row in enumerate(blocks) for p in row]
                    pos=Poset(top,incid+[(0,v) for v in range(1,top+1)]+[(v,top) for v in range(top)])
                    counts['incidence_posets']+=1
                    for u,v,*marks in product([False,True],repeat=l+2):
                        wb=identities(base)
                        if u: wb |= {(0,j+1) for j in range(l)}
                        if v: wb.add((0,l+1))
                        wb |= {(j+1,l+1) for j in range(l) if marks[j]}
                        if not base.two_of_three(wb) or base.dimension_obstruction(wb,base.fibrant(wb)):
                            continue
                        proper=identities(pos)
                        if u: proper |= {(0,p) for p in pts}
                        if v: proper |= {(0,n+j+1) for j in range(h)}
                        proper |= {(p,n+j+1) for j,row in enumerate(blocks) for k,p in enumerate(row) if marks[k]}
                        for flags in product([False,True],repeat=top):
                            w=proper | {(x,top) for x,on in enumerate(flags) if on}
                            counts['four_level_candidate_labellings']+=1
                            if not pos.two_of_three(w): continue
                            f=pos.fibrant(w)
                            if pos.dimension_obstruction(w,f): continue
                            r=pos.find_common_comparison(w,f)
                            assert r is not None,(blocks,w,f)
                            counts['four_level_common_comparisons']+=1
                            counts['intermediate_subposets_covered']+=2**(len(pos.vertices)-len(f))

def five_witness():
    spaces=[star(0),star(0),star(2),star(1),
            Poset(5,[(0,1),(0,2),(1,3),(2,3),(1,4),(3,5),(4,5)])]
    # The slice over object 0 consists solely of its identity.
    spaces[0]=Poset(0,[])
    additional=[set(),set(),{(1,3),(2,3)},{(1,2)},{(1,3),(2,3),(1,4)}]
    expected=[{0},{0,1},{0,3},{0,1,2},{0,3,5}]
    for p,extra,f in zip(spaces,additional,expected):
        w=identities(p)|extra
        assert p.fibrant(w)==f
        for x,y in w:
            if x in f and y in f:
                assert all((p.meet[x,z],p.meet[y,z]) in w for z in p.vertices)
    p=spaces[-1]; w=identities(p)|additional[-1]
    T=(0,1,2,3,1,5); R=(0,3,3,3,3,5)
    for r in [T,R]:
        assert all((r[x],r[y]) in p.edges for x,y in p.edges)
        assert all((r[x],r[y]) in w for x,y in w)
    assert all((T[x],x) in w and (T[x],R[x]) in w for x in p.vertices)
    h={0,3,4,5}
    assert all(x==y for x,y in w if x in h and y in h)
    assert 4 not in expected[-1]
    counts['five_object_slice_tables']=len(spaces)

if __name__=='__main__':
    star_tests()
    incidence_tests()
    five_witness()
    print(json.dumps(counts,sort_keys=True,indent=2))
