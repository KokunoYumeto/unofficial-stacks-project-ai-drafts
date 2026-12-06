"""Check GT finite frame data by modular enumeration, binary subspaces, and permutations."""
from pathlib import Path
from itertools import product, permutations
from collections import Counter
import json, hashlib, sys
import numpy as np

def get(name):
    return json.loads((directory/(name+'.json')).read_text())
def span(rows):
    values={0}
    for row in rows:
        mask=sum(x<<i for i,x in enumerate(row));values|={k^mask for k in values}
    return values

directory=Path(sys.argv[1]); CM=np.array([[0,1],[-1,1]],dtype=np.int16)
records=get('modular_quaternion_class2')['records']
candidates=set()
for t in product(range(12),repeat=4):
    m=np.array(t,dtype=np.int16).reshape(2,2)
    if (t[0]*t[3]-t[1]*t[2])%12==1 and not np.any((CM@m-m@CM)%12):candidates.add(t)
assert candidates=={tuple(sum(r['mod12_matrix'],[])) for r in records}
lifts=np.array(list(product(range(3),repeat=8)),dtype=np.int16);sizes=[]
for r in records:
    f=np.array(r['actual_kernel_equation_8x8'],dtype=np.int16)
    y=np.array(r['actual_kernel_rhs'],dtype=np.int16)
    c=sum(np.all((lifts@f-y)%3==0,axis=1));sizes.append(int(c))
    assert bool(c)==r['lifts_to_CM_centralizer']
assert Counter(sizes)=={0:30,81:6}
restr=get('check_binary_pair_restrictions'); k=get('check_binary_kappa_filtration')
a,b,c=map(span,[restr['self_rows'],restr['pair_rows'],k['kappa_rows']])
ranks=[len(s).bit_length()-1 for s in (a,b,c,{v^w for v in a for w in b},{v^w^u for v in a for w in b for u in c})]
assert ranks==[1,1,3,2,4]
def mul(p,q):
    return tuple(p[x] for x in q)
def inv(p):
    return tuple(p.index(i) for i in range(len(p)))
def sq(p):
    return mul(p,p)
def comm(p,q):
    return mul(mul(inv(p),inv(q)),mul(p,q))
S=(1,0,3,2);R=(1,2,0,3);I=tuple(range(4))
A4={a for a in permutations(range(4)) if sum(a[i]>a[j] for i in range(4) for j in range(i+1,4))%2==0}
V={a for a in A4 if sq(a)==I}
word_values={}
for s in sorted(V):
    x=inv(sq(mul(s,R)));y=mul(mul(s,x),s);z=inv(mul(x,y))
    w=comm(comm(sq(x),sq(y)),sq(z))
    assert (w==I)==(s==I)
    word_values[str(s)]=w
assert word_values[str(S)]==S
print(json.dumps({'mod12_candidates':len(candidates),'affine_vectors':len(records)*len(lifts),'fibre_histogram':dict(Counter(sizes)),'restriction_source_rows':[len(restr['self_rows']),len(restr['pair_rows']),len(k['kappa_rows'])],'binary_ranks':ranks,'A4_order':len(A4),'normalized_cocycle_word_values':word_values,'raw_source_sha256':{n:hashlib.sha256((directory/(n+'.json')).read_bytes()).hexdigest() for n in ['modular_quaternion_class2','check_binary_pair_restrictions','check_binary_kappa_filtration']}},indent=2,sort_keys=True))
