"""Rebuild the three model enumerations, the eleven CM lattices' finite checks, and historical point shards."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json,hashlib,re,sys,math
from sympy import factorint
from cypari import pari as p
source=Path(sys.argv[1]);w=Path(sys.argv[2]) if len(sys.argv)>2 else None
@lru_cache(None)
def factors(n):return factorint(abs(n))
def free(components,k,signed):
    powers=defaultdict(int);sgn=1
    for n,e in components:
        if n<0:sgn*=(-1)**e
        for q,v in factors(n).items():powers[q]+=e*v
    return (sgn if signed else 1)*math.prod(q**(v%k) for q,v in powers.items())
cub=set();quart=set();mor=defaultdict(list);small=0
for b in range(1,201):
    for a in range(-200,201):
        if a==0 or math.gcd(a,b)!=1:continue
        small+=max(abs(a),b)<=100
        q=F(a,b);c=a-1728*b
        mor[free([(-1728,1),(a,2),(b,1),(c,3)],6,True)].append(str(q))
        if a==b:continue
        cub.add(free([(a,1),(a-b,1),(b,1)],3,False))
        quart.add(free([(a,1),(a-b,1),(b,2)],4,True))
assert (small,len(cub),len(quart),len(mor))==(12174,11538,29789,48925)
assert {k:v for k,v in mor.items() if len(v)>1}=={330750:['-189/2','32/49']}
cm={}
for l in (source/'cm_all_bases.tex').read_text().splitlines():
    if not re.fullmatch(r'\$-?\d+\$&[01]&\$-?\d+\$&\d+&\$?-?\d+\$?&[12]&[12](?:\\\\)?',l):continue
    j,h,A,B,y,r,t=map(int,re.findall('-?\\d+',l));E=p.ellinit([0,0,h,A,B]);V=[[0,y]]
    if j==8000: V.append([105,833])
    if j==-12288000:V.append([22218,3305456])
    assert all(p.ellisoncurve(E,P) for P in V)
    rank=p.ellrank(E,0,V);assert int(rank[1])==r and len(V)==r and int(p.elltors(E)[0])==t and int(E[12])==j
    W=p.ellsaturation(E,V,5)
    # Ratios of regulators independently identify candidate coordinates below. Certify change by exact addition against torsion.
    H=p.ellheightmatrix(E,W)
    coords=[]
    for P in V:
        v=p.vector(r,[p.ellheight(E,P,Q) for Q in W]);a=[round(float(x)) for x in H.matsolve(v.Col())]
        R=p('[0]')
        for m,Q in zip(a,W):R=p.elladd(E,R,p.ellmul(E,Q,m))
        assert int(p.ellorder(E,p.ellsub(E,P,R)))>0
        coords.append(a)
    det=abs(coords[0][0]) if r==1 else abs(coords[0][0]*coords[1][1]-coords[1][0]*coords[0][1])
    assert det==1;cm[j]={'rank_upper':int(rank[1]),'index_primes_through':3,'torsion':t,'matrix':coords}
assert len(cm)==10
exceptions={}
for j,A,B,P,G,k in [('−18/25',-12,784,[0,28],[18,80],2),('−98/33',-588,132496,[0,364],[98,1008],2),('94/17',1245876,9447062416,[-1918,1296],[4418,-318096],3)]:
    E=p.ellinit([0,0,0,A,B]);assert str(p.ellmul(E,G,k))==str(p(P));exceptions[j]=k
shards={}
if w:
    for f in sorted((w/'research/ogg').glob('s6_full_points_effort*_shard_*.jsonl')):
        s={'records':0,'identified_short_cubics':0,'checked_point_coordinates':0,'different_field_presentations':0,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()}
        for l in f.read_text().splitlines():
            z=json.loads(l);s['records']+=1
            fields=z.get('bnf_fields',[])
            match=next((m for t in fields if (m:=re.fullmatch(r'x\^3\s*([+-])\s*(\d+)\*x\s*([+-])\s*(\d+)',t.get('polynomial','')))),None)
            if not match:s['different_field_presentations']+=1;continue
            A=int(match[1]+match[2]);B=int(match[3]+match[4])
            if F(1728*4*A**3,4*A**3+27*B**2)!=F(z['j']):s['different_field_presentations']+=1;continue
            pts=re.findall(r'\[\s*(-?\d+(?:/\d+)?)\s*,\s*(-?\d+(?:/\d+)?)\s*\]',z.get('independent_points',''))
            assert len(pts)==z['explicit_independent_point_count'] and not z['parity_lower_bound_used']
            assert all(F(y)**2==F(x)**3+A*F(x)+B for x,y in pts)
            s['checked_point_coordinates']+=len(pts);s['identified_short_cubics']+=1
        shards[f.name]=s
print(json.dumps({'height100_nonzero':small,'height200_nonzero':sum(map(len,mor.values())),'height200_lambda':sum(map(len,mor.values()))-1,'cubic_models':len(cub),'quartic_models':len(quart),'positive_Mordell_models':len(mor),'repeated_Mordell':mor[330750],'CM_small':cm,'rank_mark_multiples':exceptions,'November_search_shards':shards},indent=2))
