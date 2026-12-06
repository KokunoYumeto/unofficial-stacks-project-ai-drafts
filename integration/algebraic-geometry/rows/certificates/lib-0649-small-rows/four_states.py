"""Check low-cardinality affine orbits and all nine integral bar primitives for the 20-element example."""
from itertools import product,combinations
from pathlib import Path
import re,json

def affine_data(q):
    orbits={}
    count=0
    for n in (2,3,4):
        for s in combinations(range(q),n):
            if len({a%2 for a in s})<2:continue
            count+=1
            rep=min(tuple(sorted((u*x+b)%q for x in s)) for u in range(1,q,2) for b in range(q))
            if rep not in orbits:
                left=[(c,a) for c in range(q) for a in rep if all((c*x+a)%q in rep for x in rep)]
                orbits[rep]=sorted({c for c,a in left if c and not c%2})
    return {'primitive_subsets':count,'orbit_types':len(orbits),'nonzero_even_types':sum(bool(v) for v in orbits.values())}

def four_states():
    text=(Path(__file__).resolve().parents[3]/'units/sources/lib-0649/HOPF_MINORS.tex').read_text()
    G=[]
    for s in re.findall(r'G\^\{\(\d\)\}=\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}',text,re.S)[:3]:
        G.append([list(map(int,v.split('&'))) for v in s.split(r'\\')])
    assert len(G)==3 and all(len(a)==9 for a in G)
    acts=[(1,2,3,3),(2,3,3,3),(3,2,2,2)]
    def form(t,u,v):
        return [[t-2*u+v,-t-u+v,-u+v],[-t-u+v,-2*t+v,-t+v],[-u+v,-t+v,v]]
    forms=[form(1,0,0),form(0,1,0),form(0,0,1)]
    def at(p,j,i):return forms[p][j-1][i-1] if i and j else 0
    for p,q,j,i,r,s in product(range(3),range(3),range(1,4),range(1,4),range(3),range(3)):
        def g(j,r,i):return G[j-1][p*3+q][r*3+i-1] if i and j else 0
        R,S=acts[r],acts[s]
        sig=tuple(R[S[k]] for k in range(4));tau=tuple(S[R[k]] for k in range(4))
        db=g(R[j],s,i)-g(R[0],s,i)+g(j,r,S[i])-g(j,r,S[0])
        val=at(p,j,R[0])*at(q,S[0],i)
        if len(set(sig))==1 and len(set(tau))==1:val-=at(p,j,sig[0])*at(q,tau[0],i)
        else:
            assert sig==tau
            db-=g(j,acts.index(sig),i)
        assert db==val,(p,q,j,i,r,s,db,val)
    L=form(4,2,1)
    def balance(s,t):return all((L[t[j]-1][i-1] if t[j] else 0)-(L[t[0]-1][i-1] if t[0] else 0)==(L[j-1][s[i]-1] if s[i] else 0)-(L[j-1][s[0]-1] if s[0] else 0) for j,i in product(range(1,4),repeat=2))
    maps=list(product(range(4),repeat=4))
    assert sum(balance(s,t) for s,t in product(maps,repeat=2))==20
    closed=[];liftable=[]
    for mask in range(64):
        a,b,c,d,e,f=[bool(mask&(1<<j)) for j in range(6)]
        if (a and not c) or (b and not f) or (a and b and not(d and e)):continue
        closed.append(mask)
        if not ((c or f) and (d or e)):liftable.append(mask)
    assert len(closed)==33 and len(liftable)==11
    return {'integral_primitive_equations':729,'balanced_hull_order':20,'closed_masks':len(closed),'liftable_masks':liftable}
if __name__=='__main__':
    print(json.dumps({'affine_orbits':{q:affine_data(q) for q in (8,16)},'four_states':four_states()},indent=2))
