"""Check the integral filling and every vertex link of the explicit padded square."""
from pathlib import Path
from collections import Counter
from itertools import combinations
import json
folder=Path(__file__).parent
d=json.loads((folder/'crossing-disk.json').read_text())
def le(p,q):return all(a<=b for a,b in zip(p,q))
def connected(edges,vertices):
    todo={min(vertices)}
    while True:
        nxt=todo|{a for a,b in edges if b in todo}|{b for a,b in edges if a in todo}
        if nxt==todo:return todo==vertices
        todo=nxt
p=d['vertices']
for path in p:
    assert len(path)==7 and path[0]==1 and path[-1]==2
    for j in range(0,6,2):
        assert path[j+1]==path[j] or (path[j+1],path[j]) in [(0,2),(1,3)]
        assert path[j+1]<=path[j+2]
t=[tuple(z[:3]) for z in d['triangles']]
assert all(le(p[i],p[j]) and le(p[j],p[k]) and i<j<k for i,j,k in t)
verts={x for tri in t for x in tri}
edges=Counter(edge for tri in t for edge in combinations(tri,2))
boundary=Counter()
for i,j,k,s in d['triangles']:
    boundary[i,j]+=s;boundary[i,k]-=s;boundary[j,k]+=s
assert {e:v for e,v in boundary.items() if v}=={(i,j):s for i,j,s in d['oriented_cycle']}
bd={e for e,v in edges.items() if v==1}
assert len(bd)==4 and set(edges.values())=={1,2} and connected(edges,verts)
for x in verts:
    link={tuple(v for v in tri if x!=v) for tri in t if x in tri}
    degree=Counter(y for edge in link for y in edge)
    assert connected(link,set(degree))
    if any(x in e for e in bd):assert sorted(degree.values()).count(1)==2 and max(degree.values())<=2
    else:assert set(degree.values())=={2}
assert len(verts)-len(edges)+len(t)==1
assert all(p[v][-3:]==[2,2,2] for e in bd for v in e)
print(json.dumps(dict(vertices=len(verts),edges=len(edges),faces=len(t),boundary_edges=len(bd),euler_characteristic=1)))
