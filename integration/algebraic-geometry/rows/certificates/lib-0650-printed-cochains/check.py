"""Replay the finite Cayley cochain certificates from the expanded HOPF_MINORS paper."""
from collections import deque
from itertools import product
from pathlib import Path
import json,re
import numpy as np

def check(q,beta,tex):
    if q==32:
        S=(0,1,4,13,16,17,20,29)
        units={((-1)**s*17**a%q,(s+16*e)%q,(s+16*(e+a*s+a*beta))%q) for s,a,e in product(range(2),repeat=3)}
        gens=[(31,1,1),(17,0,16*beta)]+[(c,a,b) for c,a in [(4,0),(12,1)] for b in range(16)]
        table=tex.split('% BEGIN COMPLETE DIHEDRAL TABLE')[1].split('% END COMPLETE DIHEDRAL TABLE')[0]
        cells=re.findall(r'\\mathtt\{([0-9a-v]{7})/([0-9a-f]{8})\}',table)
        assert len(cells)==68
        codes=[([0]+[int(d,32) for d in c],int(k,16)) for c,k in cells[beta::2]]
    else:
        k=q//4
        S=tuple(sorted(e*k+j for e,j in product(range(4),range(2))))
        units={((-1)**s*(1+a*k)%q,(s+e*k)%q,(s+k*((-1)**s*e+s*a))%q) for s,a,e in product(range(2),range(4),range(4))}
        gens=[(q-1,1,1),(1+k,0,0),(1,k,k)]+[(k,0,b) for b in range(k)]+[(2*k,0,b) for b in [0,*range(2,k//2+1)]]
        masks=dict(re.findall(str(q)+r'&([RPT])&\\mathtt\{([0-9a-f]+)\}',tex.split('% BEGIN COMPLETE LARGE QUARTER UNIT TABLE')[1].split('% END COMPLETE LARGE QUARTER UNIT TABLE')[0]))
        codes=[([0,*a],int(masks[g],16)) for g,a in [('R',(0,3*k,3*k,2*k,0,k,k)),('P',(5*k//2,0,k//2,0,k//2,0,k//2)),('T',(2*k,0,0,0,0,0,0))]]+[([0]*8,0)]*(len(gens)-3)
    i=np.array(S,dtype=np.int64);j=np.arange(q,dtype=np.int64)[:,None]
    sidx={x:y for y,x in enumerate(S)}
    actors=sorted(units|{(c,a,b) for c in range(0,q,2) for a in S if all((a+c*x)%q in sidx for x in S) for b in range(q)})
    pos={r:y for y,r in enumerate(actors)}
    assert len(actors)==({32:1032,64:2080,128:4128}[q])
    H=np.zeros((len(actors),q,8),dtype=np.int64)
    unit=(1,0,0); seen={unit};todo=deque([unit]);seed={unit}
    for r,(values,mask) in zip(gens,codes):
        bits=np.array([0,0]+[mask>>(t-2)&1 for t in range(2,q)])[:,None]
        H[pos[r]]=(-int(r==gens[0])*j*i+2*j*values+q*bits*(i%2))%(2*q)
        seed.add(r)
    for r in actors:
        if not r[0]:H[pos[r]]=(-2*j*r[1]*r[2]*i)%(2*q)
    def mul(r,s):
        c,a,b=r;d,x,y=s
        return c*d%q,(a+c*x)%q,(y+d*b)%q
    def infer(r,g):
        c,a,b=r;d,x,y=g
        jj=(c*j[:,0]+b)%q;ii=[sidx[(x+d*t)%q] for t in S]
        HR=H[pos[r]];HG=H[pos[g]]
        return (HG[jj]-HG[b]+HR[:,ii]-HR[:,[sidx[x]]]-2*j*a*y*i)%(2*q)
    while todo:
        r=todo.popleft()
        for g in gens:
            v=mul(r,g)
            if v[0] and v not in seen:
                new=infer(r,g)
                if v in seed:assert np.array_equal(H[pos[v]],new)
                else:H[pos[v]]=new
                seen.add(v);todo.append(v)
    assert seen=={r for r in actors if r[0]}
    for r in seen:
        for g in gens:assert np.array_equal(H[pos[mul(r,g)]],infer(r,g)),(q,beta,r,g)
    return dict(q=q,beta=beta,actor_count=len(actors),reached_nonband=len(seen),generator_count=len(gens),point_congruences=len(seen)*len(gens)*q*len(S))
if __name__=='__main__':
    source=Path(__file__).resolve().with_name('coefficient-tables.tex')
    t=source.read_text()
    print(json.dumps([check(q,b,t) for q,b in [(32,0),(32,1),(64,None),(128,None)]],indent=2))
