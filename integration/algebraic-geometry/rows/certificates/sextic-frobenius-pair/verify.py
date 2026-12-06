"""Prove smoothness by homogeneous Jacobian identities and compute both Frobenius actions."""
from math import lcm
from collections import Counter
import json

cases={
 'transvection':[(0,0),(0,1),(0,2),(0,3),(0,4),(0,6),(1,4),(2,2),(2,4),(3,3),(4,0),(4,1),(5,1),(6,0)],
 'singer':[(0,0),(0,5),(1,1),(1,2),(1,4),(1,5),(2,1),(3,0),(3,1),(3,3),(5,1)]}
def monomials(d):return [(a,b,d-a-b) for a in range(d+1) for b in range(d-a+1)]
def partial(f,j):return [tuple(k-(i==j) for i,k in enumerate(m)) for m in f if m[j]%2]
def jacobian_check(f):
    degree=16;basis=monomials(degree);ind={m:i for i,m in enumerate(basis)}
    generators=[f]+[partial(f,j) for j in range(3)]
    columns=[];pivots={}
    for gen,(terms,shift) in enumerate(zip(generators,[6,5,5,5])):
        for m in monomials(degree-shift):
            prod={tuple(i+j for i,j in zip(m,t)) for t in terms}
            vec=sum(1<<ind[t] for t in prod);wit=1<<len(columns)
            columns.append((gen,m,prod))
            while vec:
                j=vec.bit_length()
                if j not in pivots:pivots[j]=(vec,wit);break
                a,b=pivots[j];vec^=a;wit^=b
    cert=[]
    for axis in range(3):
        goal=tuple(degree*(i==axis) for i in range(3));vec=1<<ind[goal];wit=0
        while vec:
            a,b=pivots[vec.bit_length()];vec^=a;wit^=b
        coefficients=[[] for _ in range(4)];value=set()
        for j,(g,m,pr) in enumerate(columns):
            if wit>>j&1:coefficients[g].append(m);value.symmetric_difference_update(pr)
        assert value=={goal};cert.append(coefficients)
    return cert
def linear_rank(vectors):
    pivots={}
    for x in vectors:
        while x:
            j=x.bit_length()
            if j not in pivots:pivots[j]=x;break
            x^=pivots[j]
    return len(pivots)
def check_curve(kind,terms):
    f={(a,b,6-a-b) for a,b in terms}
    basis=[v for v in monomials(6) if min(v)>0]
    matrix=[sum((tuple(2*j-i for i,j in zip(u,v)) in f)<<k for k,v in enumerate(basis)) for u in basis]
    table=[sum(((row&v).bit_count()%2)<<i for i,row in enumerate(matrix)) for v in range(1024)]
    assert len(set(table))==1024
    seen=set();counts=Counter()
    for start in range(1024):
        if start in seen:continue
        u=start;n=0
        while u not in seen:seen.add(u);u=table[u];n+=1
        assert u==start;counts[n]+=1
    order=lcm(*counts);ans={'terms_XY':terms,'matrix_rows':matrix,'cycles':dict(counts),'order':order,'jacobian_identities':jacobian_check(f)}
    if kind=='singer':
        assert counts=={1:1,1023:1}
    else:
        cols=[1<<i for i in range(10)]
        for _ in range(order//2):cols=[table[x] for x in cols]
        delta=[v^(1<<i) for i,v in enumerate(cols)]
        assert order==24 and linear_rank(delta)==1
        ans['columns_of_twelfth_power_minus_identity']=delta
    return ans
def generation_test():
    # The primitive trinomial also checks the cyclic-field model used for the group argument.
    powers=[];u=1
    for _ in range(1023):
        powers.append(u);u<<=1
        if u&1024:u^=(1<<10)|(1<<3)|1
    assert u==1 and len(set(powers))==1023
    logs={x:i for i,x in enumerate(powers)}
    def trace(x):
        y=0
        for _ in range(10):
            y^=x;x=powers[(2*logs[x])%1023]
        assert y in (0,1)
        return y
    traces=[trace(x) for x in powers];sizes=Counter();ranks=Counter()
    for k,c in enumerate(powers):
        if traces[k]:continue
        options=[x for j,x in enumerate(powers) if not traces[(k+j)%1023] and traces[(k-j)%1023]]
        sizes[len(options)]+=1;ranks[linear_rank(options)]+=1
    assert ranks=={9:511}
    return {'trace_zero_parameters':sum(ranks.values()),'span_ranks':dict(ranks),'sizes_of_generating_sets':dict(sorted(sizes.items()))}
out={k:check_curve(k,v) for k,v in cases.items()}
out['singer_transvection_group']=generation_test()
print(json.dumps(out,indent=2))
