"""Verify quadratic sign designs, repeated-root counts, and the characteristic-two polynomial."""
import itertools, json
from collections import Counter
from math import comb
from fractions import Fraction

def Q(z,k):
    return ((z>>(k)) & (z&((1<<k)-1))).bit_count()%2
def design(k):
    g=4**k; full=(1<<(2*g))-1
    masks=[sum((Q(z^a,k)^t)<<(t*g+z) for t in range(2) for z in range(g)) for a in range(g)]
    assert len({m for v in masks for m in [v,full^v]})==2*g
    assert all((a^b).bit_count()==g for a,b in itertools.combinations(masks,2))
    assert all(t.bit_count()==g for t in masks)
    # Independently check the triple design, counting all signs on all distinct original pairs.
    triple_n=0
    for u,v,w in itertools.combinations(masks,3):
        for a,b,c in itertools.product([u,full^u],[v,full^v],[w,full^w]):
            assert (a&b&c).bit_count()==g//4
            triple_n+=1
    return masks,dict(dimension=g,translation_group_order=2*g,ordered_sign_choices=triple_n,per_sign_multiplicity=g//4)
def all_moments(masks):
    g=len(masks);profiles=[[1-2*((s>>v)&1) for v in range(2*g)] for s in masks];c=Counter()
    for d in itertools.product(range(-3,4),repeat=g):
        vals=[sum(d[i]*profiles[i][j] for i in range(g)) for j in range(2*g)]
        assert sum(x*x for x in vals)==2*g*sum(t*t for t in d)
        if max(map(abs,vals))<=1:
            c[sum(t*t for t in d)]+=1
    assert c==Counter({1:8,0:1})
    return c
def f(x):return x**5-30*x**4-19999980*x**3+12*x**2+63999999999992*x+13
def poly_mod(f,g,p):
    r=[int(v)%p for v in f]
    while r and r[-1]==0:r.pop()
    while len(r)>=len(g):
        top=r[-1]*pow(g[-1],-1,p)%p
        for i,b in enumerate(g):r[len(r)-len(g)+i]=(r[len(r)-len(g)+i]-b*top)%p
        while r and not r[-1]:r.pop()
    return r
def irreducibility():
    poly=[13,63999999999992,12,-19999980,-30,1]
    # Every reducible monic quintic has a linear or irreducible quadratic factor.
    factors=[list(v)+[1] for deg in (1,2) for v in itertools.product(range(3),repeat=deg)]
    assert all(poly_mod(poly,q,3) for q in factors)
    signs=[(f(x)>0)-(f(x)<0) for x in (-5000,-3000,-1000,1000,3000,5000)]
    roots=[x for x in range(13) if f(x)%13==0]
    assert signs==[-1,1,-1,1,-1,1] and roots==[0,1,3,4,9]
    sq={x*x%13 for x in range(1,13)}
    assert [x for x in roots if (x*x-4*2**24)%13 not in sq]==[3]
    return dict(real_root_interval_signs=signs,roots_mod_13=roots,single_nonsplit_root=3,mod_3_monic_factors_tested=len(factors))
out={};di={}
for k in (1,2,3):
    masks,di[str(k)]=design(k)
    if k==1:out['signed_odd_effectivity_exhaustion_g4']=all_moments(masks)
out.update(designs=di,weyl_char2_example=irreducibility())
# Direct census for the 5-pair 2-copy Weyl example.
slots=[(i,s,t) for i in range(5) for s in range(2) for t in range(2)]
B=sum(any(x[0]==y[0] and x[1]!=y[1] for x,y in itertools.combinations(q,2)) for q in itertools.combinations(slots,3))
assert B==340
out['tenfold_balanced_slot_triples']=B
def polynomial(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):c[i+j]+=v*w
    return c
def dims(g,n):
    P=[comb(n,j)**2 for j in range(n+1)]
    Q=[comb(n,j)*comb(n,j+1) for j in range(n)]
    z=[1]
    for _ in range(g-1):z=polynomial(z,P)
    return polynomial(z,P),[2*g*t for t in polynomial(z,Q)]
def enumerate_even_and_odd(k,n):
    masks,_=design(k);g=len(masks);allbits=(1<<(2*g))-1
    from collections import defaultdict
    freq=defaultdict(int)
    choices=list(itertools.product(range(n+1),repeat=2))
    for counts in itertools.product(choices,repeat=g):
        degree=sum(j+h for j,h in counts)
        weight=1
        bits=[0]*(2*g)
        for (j,h),m in zip(counts,masks):
            weight*=comb(n,j)*comb(n,h)
            for i in range(2*g):bits[i]+=j*((m>>i)&1)+h*(1-((m>>i)&1))
        if min(bits)>=degree//2:freq[degree]+=weight
    even,odd=dims(g,n)
    assert [freq[2*r] for r in range(g*n+1)]==even
    assert [freq[2*r+1] for r in range(g*n)]==odd
    return dict(even=even,odd=odd)
out['all_degrees_fourfold_power1']=enumerate_even_and_odd(1,1)
out['all_degrees_fourfold_power2']=enumerate_even_and_odd(1,2)
assert all((1^x3^((x1^x3)&(x2^x3)))==int(x1+x2+x3<=1) for x1,x2,x3 in itertools.product(range(2),repeat=3))
print(json.dumps(out,sort_keys=True,indent=2))
