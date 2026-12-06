"""Prove smoothness by homogeneous Jacobian identities and compute both Frobenius actions."""
from math import lcm
from collections import Counter
import json

cases={
 'order7':[(0,1),(0,3),(1,0),(3,1)],
 'order4':[(0,0),(0,1),(0,3),(1,2),(3,1)]}
def monomials(d):return [(a,b,d-a-b) for a in range(d+1) for b in range(d-a+1)]
def partial(f,j):return [tuple(k-(i==j) for i,k in enumerate(m)) for m in f if m[j]%2]
def jacobian_check(f):
    degree=10;basis=monomials(degree);ind={m:i for i,m in enumerate(basis)}
    generators=[f]+[partial(f,j) for j in range(3)]
    columns=[];pivots={}
    for gen,(terms,shift) in enumerate(zip(generators,[4,3,3,3])):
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
    f={(a,b,4-a-b) for a,b in terms}
    basis=[v for v in monomials(4) if min(v)>0]
    matrix=[sum((tuple(2*j-i for i,j in zip(u,v)) in f)<<k for k,v in enumerate(basis)) for u in basis]
    table=[sum(((row&v).bit_count()%2)<<i for i,row in enumerate(matrix)) for v in range(8)]
    assert len(set(table))==8
    seen=set();counts=Counter()
    for start in range(8):
        if start in seen:continue
        u=start;n=0
        while u not in seen:seen.add(u);u=table[u];n+=1
        assert u==start;counts[n]+=1
    order=lcm(*counts);ans={'terms_XY':terms,'matrix_rows':matrix,'cycles':dict(counts),'order':order,'jacobian_identities':jacobian_check(f)}
    assert order==int(kind[5:])
    return ans

def verify_all_relative_positions(first):
    from itertools import permutations
    def action(rows):
        return tuple(sum(((r & v).bit_count()%2)<<i for i,r in enumerate(rows)) for v in range(8))
    def compose(p,q):return tuple(p[v] for v in q)
    group={action(rows) for rows in permutations(range(1,8),3) if linear_rank(rows)==3}
    assert len(group)==168
    identity=tuple(range(8))
    a=action(first);counts=Counter()
    for b in group:
        square=compose(b,b)
        if square==identity or compose(square,square)!=identity:continue
        seen={identity};pending=[identity]
        while pending:
            g=pending.pop()
            for h in (a,b):
                gh=compose(g,h)
                if gh not in seen:
                    seen.add(gh);pending.append(gh)
        counts[len(seen)]+=1
    assert counts=={168:42}
    return dict(counts)
out={k:check_curve(k,v) for k,v in cases.items()}
out['generated_group_orders_for_every_order_four_element']=verify_all_relative_positions(out['order7']['matrix_rows'])
print(json.dumps(out,indent=2))
