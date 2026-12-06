"""Exact fourth moments in the Eisenstein ring and determinant subgroup classification."""
from itertools import combinations, product
from fractions import Fraction
import json

roots=((1,0),(0,1),(-1,-1))
def norm(a,b): return a*a-a*b+b*b

def moments():
    count=0
    for n in range(1,8):
        for c in range(n+1):
            for d in range(n-c+1):
                ww=[roots[0]]*c+[roots[1]]*d+[roots[2]]*(n-c-d)
                A=norm(sum(a for a,b in ww),sum(b for a,b in ww))
                for den in (2,4,8):
                    v=Fraction(1,den);var=v*(1-v)
                    m4=v*(1-v)**4+(1-v)*v**4
                    num=0
                    for bits in product((0,1),repeat=n):
                        z=[sum(w[i]*(den*b-1) for w,b in zip(ww,bits)) for i in range(2)]
                        num+=(den-1)**(n-sum(bits))*norm(*z)**2
                    obs=Fraction(num,den**(n+4))
                    assert obs==(2*n*n+A)*var**2+n*(m4-3*var**2)
                    if c==n:assert obs==3*n*(n-1)*var**2+n*m4
                    count+=1
    return count


def groups():
    S=set(product(range(2),range(6)))
    base={(0,0),(1,3)}
    def generated(gens):
        H=set(base)
        while True:
            nxt=H|{((x+y)%2,(u+v)%6) for x,u in H for y,v in gens}
            if nxt==H:return frozenset(H)
            H=nxt
    all_s={generated(tuple(T)) for n in (0,1,2) for T in combinations(S,n)}
    formulas={frozenset((e,z) for e,z in S if (d*(3*e+z))%6==0) for d in (1,2,3,6)}
    assert all_s==formulas
    return sorted(len(h) for h in all_s)
if __name__=='__main__':
    print(json.dumps(dict(exact_moment_checks=moments(), determinant_group_orders=groups(),
                          eisenstein_units=sorted([a,b] for a,b in product(range(-3,4),repeat=2) if norm(a,b)==1)),indent=2,sort_keys=True))
