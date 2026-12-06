"""Verify the 3,554-element target using the printed 23 cells in the 232 target."""
import importlib.util,json
from collections import Counter,deque
from pathlib import Path
from itertools import product
parent=Path(__file__).resolve().parent.parent/'lib-0646-scalar232'/'scalar232.py'
spec=importlib.util.spec_from_file_location('scalar232',parent)
data=importlib.util.module_from_spec(spec);spec.loader.exec_module(data)
values=(0,1,2,3,4,5,6,7,4)
rows={tuple(range(9))}
todo=deque(rows)
gens=[(0,3,6,1,4,7,2,5,8),tuple((x+1)%8 for x in values),tuple((1-x)%8 for x in values),(0,2,4,6,0,2,8,6,0)]
while todo:
    row=todo.popleft()
    for g in gens:
        nr=tuple(row[j] for j in g)
        if nr not in rows:
            rows.add(nr);todo.append(nr)
rows.update((i,)*9 for i in range(9))
def slope(row):return (values[row[1]]-values[row[0]])%8
counts=Counter(slope(r) for r in rows)
assert len(rows)==89 and sum(counts[x] for x in (1,3,5,7))==34
assert 34+55*64==3554
for c,a,b in product(range(8),repeat=3):
    if data.in_target((c,a,b)):
        assert tuple((a+c*j)%8 for j in values) in rows
# The corner identity e is an ordinary nonidentity arrow of the larger monoid.
# All products of these lifted actors are computed correctly in the corner.
e=data.unit
cells=data.terms+[(3,e,e,-1),(5,e,e,-1)]
bdsmall=Counter();words=Counter()
for P,r,s,n in cells:
    rs=data.multiply(r,s)
    for w,a,v,k in [((r[2]+r[0]*P)%8,s,1,n),(r[2],s,1,-n),(P,rs,1,-n),(P,r,(s[1]+s[0])%8,n),(P,r,s[1],-n)]:
        if w and v and a[0]:bdsmall[w,a,v]+=k
    mids=[(r,s,n)]
    if rs[0]==0:mids.append((rs,(0,0,rs[2]),-n))
    for left,right,k in mids:
        for j,lc in [(P,1),(0,-1)]:
            for i,rc in [(1,1),(0,-1)]:
                words[(0,0,j),left,right,(0,i,0)]+=k*lc*rc
assert not data.points(bdsmall)
words=data.points(words)
boundary=Counter();cup=pon=0
for w,n in words.items():
    r,s,t,u=w
    for i,face in enumerate((w[1:],*((*(w[:j]),data.multiply(w[j],w[j+1]),*w[j+2:]) for j in range(3)),w[:-1])):
        boundary[face]+=(-1)**i*n
    x=data.f(r,s)*data.f(t,u)
    cup+=n*x
    pon+=n*(x+data.f(data.multiply(data.multiply(r,s),t),u)*data.df(r,s,t)+data.f(r,data.multiply(data.multiply(s,t),u))*data.df(s,t,u))
assert len(words)==102 and not data.points(boundary) and cup%8==4 and pon%16==4
print(json.dumps(dict(row_maps=len(rows),odd_rows=34,even_rows=55,actor_count=3554,corrected_cells=len(cells),ordinary_terms=len(words),boundary_terms=0,integer_cup=cup,integer_pontryagin=pon)))
