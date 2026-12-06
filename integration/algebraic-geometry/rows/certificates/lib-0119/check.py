"""Recompute the three full Jacobi count vectors and their real trace coefficients."""
from collections import Counter
import json

def row(p, a, q, primitive):
    residues={pow(primitive,i,q):i for i in range(q-1)}
    assert len(residues)==q-1
    counts=Counter((residues[x]+a*residues[(1-x)%q])%p for x in range(2,q))
    v=[counts[i] for i in range(p)]
    return {'p':p,'a':a,'q':q,'primitive':primitive,'counts':v,
            'real_pairs':[v[i]+v[-i] for i in range(1,(p+1)//2)]}

r=[row(*args) for args in [(7,1,29,2),(11,1,23,5),(11,2,23,5)]]
assert [x['real_pairs'] for x in r]==[[10,3,10],[2,6,4,5,4],[4,6,1,4,3]]
print(json.dumps(r,indent=2))
