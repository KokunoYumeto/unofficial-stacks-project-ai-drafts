"""Evaluate the normalized bar cup square over F2 with exact bit arithmetic."""
from itertools import product
import json
from check_target import proper, mul

def reduce(x,basis):
    while x and x.bit_length()-1 in basis:
        x^=basis[x.bit_length()-1]
    return x
def insert(x,basis):
    y=reduce(x,basis)
    if y:basis[y.bit_length()-1]=y
def boundary(n):
    lows=list(product(proper,repeat=n-1)); low={x:i for i,x in enumerate(lows)}
    ds=[]
    for w in product(proper,repeat=n):
        terms=[w[1:]]+[w[:i]+(mul(w[i],w[i+1]),)+w[i+2:] for i in range(n-1)]+[w[:-1]]
        z=0
        for t in terms:
            if t in low:z^=1<<low[t]
        ds.append(z)
    return ds
def cobounds(n):
    ds=boundary(n+1)
    return [sum(((x>>j)&1)<<i for i,x in enumerate(ds)) for j in range(5**n)]
image={}
for v in cobounds(1):insert(v,image)
diff=cobounds(2);acc={};rep=None
for j,col in enumerate(diff):
    v=col;x=1<<j
    while v and v.bit_length()-1 in acc:
        y,c=acc[v.bit_length()-1];v^=y;x^=c
    if v:acc[v.bit_length()-1]=v,x
    elif reduce(x,image):rep=x;break
assert rep is not None
basis4={}
for v in cobounds(3):insert(v,basis4)
flags=[(rep>>j)&1 for j in range(25)]
cup=sum((flags[i]*flags[j])<<(25*i+j) for i in range(25) for j in range(25))
assert all((rep&v).bit_count()%2==0 for v in boundary(3))
assert all((cup&v).bit_count()%2==0 for v in boundary(5))
# Produce a four-cycle giving an odd evaluation, also checkable by direct addition.
vectors=boundary(4)
pivots={}
odd=[]
even=[]
for j,v in enumerate(vectors):
    x=1<<j
    while v and v.bit_length()-1 in pivots:
        y,c=pivots[v.bit_length()-1];v^=y;x^=c
    if v:pivots[v.bit_length()-1]=v,x
    elif (x&cup).bit_count()%2:odd.append(x)
    else:even.append(x)
assert odd
cycle=min(odd,key=int.bit_count)
moves=even+[x^cycle for x in odd]
while True:
    trial=min((cycle^v for v in moves),key=int.bit_count)
    if trial.bit_count()>=cycle.bit_count():break
    cycle=trial
support=[j for j in range(len(vectors)) if cycle>>j&1]
bd=0
for j in support:bd^=vectors[j]
assert bd==0 and (cycle&cup).bit_count()%2
print(json.dumps(dict(nonzero_square=bool(reduce(cup,basis4)),
    nonzero_degree_two_cochain_entries=[i for i,v in enumerate(flags) if v],
    rank_degree_four_boundaries=len(basis4),normalized_four_cycle_indices=support,
    evaluation=1),indent=2))
