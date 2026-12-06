"""Reconstruct the universal Moore determinant on F_3^2 in characteristic 2."""
import itertools
import json
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

G = list(itertools.product(range(3), repeat=2))
ALL = (1 << 36)-1
DIRECTIONS = [1,3,4,5]

def shift(i,j,sign=1):
    a,b=G[i]
    c,d=G[j]
    return G.index(((a+sign*c)%3,(b+sign*d)%3))

def var(j):
    return 1 << (4*j)

def power(m,j):
    return m//var(j)%16

def flip(s,v):
    if v in s:
        s.remove(v)
    else:
        s.add(v)

def determinant():
    entries=[[var(shift(i,j,-1)) + (var(shift(i,j))<<36) for j in range(9)] for i in range(9)]
    terms=set()
    for p in itertools.permutations(range(9)):
        flip(terms,sum(row[j] for row,j in zip(entries,p)))
    return terms

def fermat_remainder(terms):
    result=set()
    for m in terms:
        e=power(m>>36,0)
        q=e//3
        base=m-((3*q)<<36)
        offsets=[0]
        for bit in [1,2]:
            if q&bit:
                offsets=[off+((bit*3*var(i))<<36) for off in offsets for i in range(1,9)]
        for off in offsets:
            flip(result,base+off)
    return result

@lru_cache(None)
def support(m):
    return sum(1<<i for i in range(9) if power(m,i))

def analyse(terms):
    bymask=defaultdict(list)
    byx=defaultdict(set)
    for m in sorted(terms):
        c,x=m&ALL,m>>36
        bymask[support(c)].append((x,c))
        byx[x].add(c)
    good=[]; exclusions={}
    for mask in range(1,512):
        unique={}
        sub=mask
        while sub:
            for x,c in bymask.get(sub,[]):
                unique[x]=None if x in unique else c
            sub=(sub-1)&mask
        witnesses=[(x,c) for x,c in unique.items() if c is not None]
        if witnesses:
            exclusions[mask]=min(witnesses)
        else:
            good.append(mask)
    # On the eight-coordinate torus, the opposite cubes have separate
    # geometric proofs. Only then is a relative third-root phase available.
    compressed=[]
    for x,pol in byx.items():
        group=[]
        for c in pol:
            if power(c,0):
                continue
            freq=tuple(power(c,i)%3 for i in DIRECTIONS)
            d=sum((power(c,i)+power(c,shift(0,i,-1)))*var(j) for j,i in enumerate(DIRECTIONS))
            group.append((freq,d))
        if group:
            compressed.append((x,group))
    characters={tuple((a*G[i][0]+b*G[i][1])%3 for i in DIRECTIONS) for a,b in G}
    null=[];phase_obstructions={}
    for phases in itertools.product(range(3),repeat=4):
        seen=False
        factors={v:[1,2,3][sum(a*b for a,b in zip(phases,v))%3] for v in itertools.product(range(3),repeat=4)}
        for x,group in compressed:
            coeff=defaultdict(int)
            for f,d in group:
                coeff[d]^=factors[f]
            active=[(d,u) for d,u in coeff.items() if u]
            if active:
                seen=True
            if len(active)==1:
                phase_obstructions[''.join(map(str,phases))]=(x,*active[0])
                break
        if not seen:
            null.append(phases)
    assert set(null)==characters and len(phase_obstructions)==72
    return {'terms':len(terms),'coefficients':len(byx),'possible':good,'sizes':dict(Counter(a.bit_count() for a in good)),'excluded_witnesses':exclusions,'zero_phases':null,'phase_witnesses':phase_obstructions}, byx

def affine_orbits():
    reps=[[1,2],[1,2,3,6],[i for i in range(9) if G[i][0]],[i for i in range(1,9)]]
    matrices=[(a,b,c,d) for a,b,c,d in itertools.product(range(3),repeat=4) if (a*d-b*c)%3]
    rs=[]
    for rep in reps:
        orbit={}
        for a,b,c,d in matrices:
            for h,k in G:
                mask=sum(1<<G.index(((a*G[i][0]+b*G[i][1]+h)%3,(c*G[i][0]+d*G[i][1]+k)%3)) for i in rep)
                orbit.setdefault(mask,[a,b,c,d,h,k])
        rs.append(orbit)
    return rs

def restrict(byx,mask):
    return {frozenset(c for c in pol if not support(c)&~mask):x for x,pol in byx.items()}

def multiply(a,b):
    out=set()
    for l in a:
        for r in b:
            flip(out,l+r)
    return frozenset(out)

def cubed(a):
    return multiply(a,[2*m for m in a])

def identities(byx):
    subset=[[1,2],[1,2,3,6],list(range(3,9))]
    tables=[restrict(byx,sum(1<<i for i in s)) for s in subset]
    a,b=var(1),var(2)
    per=[[(tables[0],cubed([3*a,3*b]))],[],[]]
    for i,j,k,l in [[1,2,3,6],[3,6,1,2]]:
        per[1].append((tables[1],frozenset(3*(var(m)+var(k)+var(l)) for m in [i,j])))
    aa=[var(i) for i in [3,4,5]];bb=[var(i) for i in [6,7,8]]
    per[2]=[(tables[2],cubed([sum(aa),sum(bb)])),(tables[2],cubed([3*v for v in aa+bb]))]
    for r in range(3):
        poly=frozenset([0])
        for i in range(3):
            poly=multiply(poly,[3*aa[i],3*bb[(i+r)%3]])
        per[2].append((tables[2],poly))
    return [table[value] for group in per for table,value in group]

def line_data(byx):
    classes=[[frozenset([h,shift(h,d),shift(h,d,-1)]) for h in range(9)] for d in DIRECTIONS]
    classes=[sorted(set(ls),key=sorted) for ls in classes]
    values=Counter(max(Counter(i for l in ls for i in l).values()) for ls in itertools.product(*classes))
    assert values=={4:9,3:72}
    table={frozenset(p):x for x,p in byx.items()}
    line_cubes=[table[cubed([sum(var(i) for i in l) for l in parallel])] for parallel in classes]
    diagonal=table[cubed([3*var(i) for i in range(9)])]
    return dict(concurrent=values[4],triple=values[3],line_cube_coefficients=line_cubes,diagonal_coefficient=diagonal)

def main():
    terms=determinant()
    det,dt=analyse(terms)
    rem,rt=analyse(fermat_remainder(terms))
    assert (det['terms'],det['coefficients'],rem['terms'],rem['coefficients'])==(55296,2080,47349,1085)
    orbits=affine_orbits()
    good=set().union(*orbits)
    assert set(det['possible'])==good and set(rem['possible'])==good|{511}
    assert list(map(len,orbits))==[36,54,12,9]
    det['eight_coefficient_locators']=identities(dt)
    rem['eight_coefficient_locators']=identities(rt)
    report=dict(encoding='Monomial exponents are successive little-endian nibbles in lexicographic coordinates on F3^2. Support masks are little-endian bit vectors. Each exclusion records x,c. A phase witness records x,d,scalar; 2 is omega, 3 is omega^2.',determinant=det,remainder=rem,affine_maps=orbits,lines=line_data(rt))
    out=Path(__file__).parent/'moore-results.json'
    out.write_text(json.dumps(report,indent=1)+'\n')
    print([(r['terms'],r['coefficients'],len(r['excluded_witnesses']),len(r['phase_witnesses'])) for r in [det,rem]])
if __name__=='__main__':
    main()
