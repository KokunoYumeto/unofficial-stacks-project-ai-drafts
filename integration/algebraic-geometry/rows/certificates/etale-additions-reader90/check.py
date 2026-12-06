"""Recompute selected coefficient, residue and group-law tests and compare three arithmetic records."""
from pathlib import Path
from ast import literal_eval
import json
import re
from math import gcd

here=Path(__file__).resolve().parent
book=here.parents[2]
result={}
def add(P,Q,p):
    # y^2+y=x^3-7.
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u and (y+v+1)%p==0:return None
    slope=(3*x*x*pow(2*y+1,-1,p) if P==Q else (v-y)*pow(u-x,-1,p))%p
    X=(slope*slope-x-u)%p
    return (X,(-slope*(X-x)-y-1)%p)

for p,x,y,derivative in ((17,12,8,7),(71,69,7,31)):
    assert (x**3-36*x*x-54*x-27)%p==0 and (-6*x-5)%p==y
    assert (3*x*x-72*x-54)%p==derivative
    assert (y*y+y-x**3+7)%p==0
assert add((12,8),(12,8),17) is None
assert add((36,69),(36,69),71)==(39,55)
assert add((39,55),(39,55),71)==(38,35)
assert add((38,35),(38,35),71) is None
result['Frey auxiliary Hensel and residue orders']=[[17,12,8,7,2],[71,69,7,31,8]]
tests=[(pow(a,17,289)+pow((1-a)%17,17,289)-1)%289 for a in range(17)]
assert [i for i,x in enumerate(tests) if not x]==[0,1]
result['degree 17 cusp residues mod 289']=tests
for d in (5,7,11,13,17):
    pts=[(x,y) for x in range(3) for y in range(3) if (y*y+y-x**d)%3==0]
    assert sorted(pts)==[(0,0),(0,2),(2,1)]
result['three affine reductions plus infinity at 3']=pts
for curve in ['ordinary','supersingular']:
    f=[0,-1,0,1] if curve=='ordinary' else [1,0,0,1]
    w=sum(f[i]*f[4-i] for i in range(1,4))%5
    assert w=={'ordinary':3,'supersingular':0}[curve]
    result['Hasse mod 5, '+curve]=w

# The version-2.19.1 November table is explicit in its section b3_paired_corank.
# Compare its numerical assertions with actual later and independent saved transcripts.
reference=book/'runs/HEXAGON_SERIES_II_MOTIVES_2/work/book/b_tate_brauer/ARITHMETIC_EXAMPLES_PARI.txt'
replay=here.parent/'lib-0500-elliptic-replay/results.txt'
expected_models=[[0,-1,1,-10,-20],[0,0,1,-1,0],[0,1,1,-2,0]]
expected_ranks=[[0,0,0,[]],[1,1,0,[[-1,0]]],[2,2,0,[[-2,0],[4,8]]]]
coeffs=[[1,0,6,-4,1],[1,8,-2,-4,1],[1,0,10,-4,1]]
points=[(-1,0),(4,8),(-2,0)]
def eval_cover(text,x):
    terms=re.findall(r'[+-]?\s*(?:\d+\*)?x(?:\^\d+)?|[+-]?\s*\d+', text.replace(' ',''))
    value=0
    for t in terms:
        sign=-1 if t.startswith('-') else 1
        t=t.lstrip('+-')
        if 'x' in t:
            a,_,b=t.partition('x')
            value+=sign*int(a.rstrip('*') or '1')*x**int(b.lstrip('^') or '1')
        else:value+=sign*int(t)
    return value
for source in [reference,replay]:
    lines=source.read_text().splitlines()
    pick=lambda k:[l[len(k)+1:] for l in lines if l.startswith(k+'=')]
    assert [literal_eval(s) for s in pick('MODEL')]==expected_models
    assert [literal_eval(s) for s in pick('RANK_DESCENT')]==expected_ranks
    assert [literal_eval(s)[0] for s in pick('TORSION')]==[5,1,1]
    assert list(map(int,pick('DISC')))==[-11**5,37,389]
    assert list(map(int,pick('SEL2_BASIS_COUNT')))==[0,1,2]
    assert pick('COVER_MAP_IDENTITY')==['1']*3 and pick('COVER_POINT_X0')==['1']*3
    assert len(pick('COVER'))==len(coeffs)
    changes=[]
    for text,cs in zip(pick('COVER'),coeffs):
        signs=[eps for eps in [1,-1] if all(eval_cover(text,eps*x)==sum(a*x**i for i,a in enumerate(cs)) for x in range(5))]
        assert signs; changes.append(signs[0])
    result['coordinate changes from November, '+source.name]=changes
for (x,y),u in zip(points,[1,2,2]):
    a1,a2,a3,a4,a6=expected_models[u]
    assert y*y+a1*x*y+a3*y==x**3+a2*x*x+a4*x+a6
result['on-curve images in historical GP order']=points
print(json.dumps(result,indent=2,sort_keys=True))
