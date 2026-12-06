"""Exhaust the twenty coefficient primitives on the four scalar rows 0,1,4,5."""
import json
from itertools import product
from pathlib import Path

states = (0,1,4,5)
unit_rows = [(x,a) for x in (1,3,5,7) for a in range(8)
             if {(x*i+a)%8 for i in states} == set(states)]
even_rows = [(x,a) for x in range(0,8,2) for a in range(8)
             if all((x*i+a)%8 in states for i in states)]
assert len(unit_rows)==8 and len(even_rows)==8

def group(label):
    typ = label[0]
    p,q = map(int,label[1:])
    if typ=='P':
        rows = [(1,0),(1,4),(5,0),(5,4)]
        columns = [0,2*p,2*q,2*((p+q)%2)]
        return {(s,a,b+d) for (s,a),b in zip(rows,columns) for d in (0,4)}
    if typ=='R':
        columns=[0,0,p,p,q,q,p+q,p+q]
        return {(s,a,(2*b)%8) for (s,a),b in zip(unit_rows,columns)}
    phase = dict(zip(states,(0,p,q,(p+q)%4)))
    return {(s,a,b,d) for s,a in unit_rows for b in range(0,8,2) for d in range(8)
            if all((phase[(s*i+a)%8]-phase[i]+b*i-d)%4==0 for i in states)}

def verify(label,digits):
    quartic = label[0]=='E'
    zero_phase = (-1,) if quartic else ()
    one = (1,0,0,0) if quartic else (1,0,0)
    M = group(label) | {(s,a,b)+zero_phase for s,a in even_rows for b in range(8)}
    H = {r:dict.fromkeys(states,0) for r in M if r==one}
    for r in M:
        if r[0]==0: H[r]={i:r[1]*r[2]*i for i in states}
    remaining=sorted(M-set(H))
    assert len(digits)==3*len(remaining)
    for j,r in enumerate(remaining):
        H[r]=dict(zip(states, [0]+list(map(int,digits[3*j:3*j+3]))))
    for r,s in product(M,repeat=2):
        x,a,b=r[:3]
        y,c,d=s[:3]
        w=(x*y%8,(a+x*c)%8,(d+y*b)%8)
        if quartic: w+=((r[3]+s[3]-b*c)%8 if x%2 and y%2 else -1,)
        assert w in M
        for i in states:
            lhs=H[w][i]-x*H[s][i]-H[r][(c+y*i)%8]+H[r][c]
            assert (lhs-a*d*i)%8==0,(label,r,s,i,lhs)
    return dict(order=len(M), identities=len(states)*len(M)**2)

vectors=json.loads(Path(__file__).with_name('vectors.json').read_text())
print(json.dumps({k:verify(k,v) for k,v in vectors.items()},indent=2))
