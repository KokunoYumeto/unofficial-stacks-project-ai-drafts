"""Verify the indices of the finite cyclic injections in the uniform AKR construction."""
from itertools import combinations
import json

def beta(n, k, i, x):
    if i <= 2*k:
        y = x+i
        return y if y<=2*k else y+2*k-n+1
    z = x-i+6*k-n+2
    return z if z>2*k else x-i+4*k

def check(n,k):
    rows=[[beta(n,k,i,x) for x in range(n)] for i in range(4*k+1)]
    assert all(len(set(row))==n and min(row)>=0 and max(row)<=4*k for row in rows)
    for x in range(n-1):
        for i in range(2*k):
            assert rows[i][x+1]==rows[i+1][x]
        assert rows[2*k][x+1]==rows[2*k+1][x+1]
        for i in range(2*k+1,4*k):
            assert rows[i][x]==rows[i+1][x+1]
        assert rows[4*k][x]==rows[0][x]
    for a,b in combinations(rows,2):
        positions={v:i for i,v in enumerate(b)}
        offsets={i-positions[v] for i,v in enumerate(a) if v in positions}
        assert len(offsets)<=1
    return len(rows)*(len(rows)-1)//2

if __name__=='__main__':
    counts=[check(n,k) for n in range(2,16) for k in range(n,n+4)]
    print(json.dumps({'parameter_pairs':len(counts),'pairwise_displacement_checks':sum(counts),'n_range':[2,15],'k_range':'n through n+3'}))
