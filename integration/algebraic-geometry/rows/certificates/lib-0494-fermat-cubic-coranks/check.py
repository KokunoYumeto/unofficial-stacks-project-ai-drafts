"""Cubic effective and divisor-generated directions on powers of the degree-24 Fermat Jacobian."""
from math import gcd,comb,prod
from collections import Counter
from itertools import combinations_with_replacement, product
from fractions import Fraction
import json

def coordinates(j):return 4*int(j%4==3)+2*int(j%8 in (5,7))+int(j%3==2)
units=sorted([j for j in range(24) if gcd(j,24)==1],key=coordinates)
def profile(a,b):
    c=(-a-b)%24
    return sum((int(((j*a)%24+(j*b)%24+(j*c)%24)==48)<<k) for k,j in enumerate(units))
freq=Counter(profile(a,b) for a,b in product(range(1,24),repeat=2) if (a+b)%24)
def linear_mask(i):
    return sum((((i&j).bit_count()%2)<<j) for j in range(8))
def flip(t,h):
    return sum(((t>>(j^h))&1)<<j for j in range(8))
odd=[1,2,4,7]
pairs={c:sorted([linear_mask(c),255-linear_mask(c)]) for c in odd}
B=sorted(set(freq).difference(*pairs.values()))
assert set(B)=={flip(23,h) for h in range(8)}
assert len({freq[t] for t in B})==1 and all(freq[a]==freq[b] for a,b in pairs.values())

def all_triples(n,h):
    mats=sorted(n)
    m={t:tuple(((t>>j)&1)+((t>>(j^h))&1) for j in range(8)) for t in mats}
    ans=Counter()
    for q in combinations_with_replacement(mats,3):
        mult=prod(comb(n[t],v) for t,v in Counter(q).items())
        if not mult:continue
        sums=[sum(m[t][j] for t in q) for j in range(8)]
        effective=min(sums)>=2
        balanced=any(all(m[q[i]][j]+m[q[k]][j]==2 for j in range(8)) for i,k in [(0,1),(1,2),(0,2)])
        if effective:
            ans['effective']+=mult
            ans['effective_at_slope_two']+=mult*(sums[0]==4)
        if balanced:
            assert effective
            ans['balanced']+=mult
            ans['balanced_at_slope_two']+=mult*(sums[0]==4)
    return {k:ans[k] for k in ('effective','effective_at_slope_two','balanced','balanced_at_slope_two')}

def closed(a,c):
    g=sum(a)+4*c
    b=sum(n*n*(2*g-n-1) for n in [*a,c,c,c,c])
    x=12*c*c*sum(a)+8*c*sum(a[i]*a[j] for i in range(4) for j in range(i))
    return b,x

def freq_for(a,c):return Counter({**{v:n for i,n in zip(odd,a) for v in pairs[i]},**{v:c for v in B}})

for a,c in [([1,0,0,0],1),([0,1,1,0],1),([1,2,0,3],2),([3,0,2,2],4),([2,3,4,5],0),([0]*4,7),([0]*4,0),([7,6,5,4],3)]:
    q=all_triples(freq_for(a,c),0);b,x=closed(a,c)
    assert [q['balanced'],q['effective'],q['effective_at_slope_two'],q['balanced_at_slope_two']]==[b,b+x,(b+x)//2,b//2]
all_primes={str(u):all_triples(freq,coordinates(u)) for u in units}
mult=[freq[pairs[c][0]] for c in odd];Bmult=freq[B[0]]
assert sum(mult)+4*Bmult==253
def power_polynomials(u):
    h=coordinates(u)
    vals=[all_triples(Counter({t:m*n for t,n in freq.items()}),h) for m in (1,2,3,4)]
    coefficients={}
    for name,f1 in vals[0].items():
        f2,f3,f4=[v[name] for v in vals[1:]]
        cubic=Fraction(f3-3*f2+3*f1,6)
        square=Fraction(f2-2*f1,2)-3*cubic
        linear=Fraction(f1)-square-cubic
        assert 64*cubic+16*square+4*linear==f4
        coefficients[name]=list(map(str,(cubic,square,linear)))
    return coefficients
def p_rank(u):
    h=coordinates(u)
    return sum(n for t,n in freq.items() if (t&1) and (t&(1<<h)))
print(json.dumps({'split_elliptic_multiplicity_by_odd_linear_character':dict(zip(odd,mult)),'split_fourfold_multiplicity':Bmult,'profiles':freq,'J24_by_prime_residue':all_primes,'J24_p_rank':{str(u):p_rank(u) for u in units},'cubics_for_all_J24_powers_coefficients_n3_n2_n':{str(u):power_polynomials(u) for u in units}},indent=2,sort_keys=True))
