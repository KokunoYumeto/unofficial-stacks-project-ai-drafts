"""Reconstruct the semisimplicial face table and replay four finite calculations."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
from collections import defaultdict
here = Path(__file__).resolve().parent
words = ['aaaaaBBB', 'bbbBABA']
edge_faces = {'a': ('v','v'), 'b': ('v','v')}
triangles = []
incidence = defaultdict(list)
for j, word in enumerate(words):
    for i, letter in enumerate(word):
        radial = f'r{j}_{i}'
        following = f'r{j}_{(i+1)%len(word)}'
        edge_faces[radial] = ('v', f'c{j}')
        dagger = letter.isupper()
        faces = [letter.lower(),radial,following] if dagger else [letter.lower(),following,radial]
        triangles.append({'triangle': f't{j}_{i}', 'letter':letter, 'd0':faces[0], 'd1':faces[1], 'd2':faces[2]})
for t in triangles:
    face = [t['d'+str(i)] for i in range(3)]
    for i,j in combinations(range(3),2):
        assert edge_faces[face[j]][i] == edge_faces[face[i]][j-1]
    vertices = [edge_faces[face[2]][1],edge_faces[face[2]][0],edge_faces[face[0]][0]]
    for v in vertices:
        incidence[t['triangle']].append(v)
        incidence[v].append(t['triangle'])
assert len(edge_faces)==17 and len(triangles)==15
seen=set(); todo=['v']
while todo:
    v=todo.pop()
    if v not in seen:
        seen.add(v); todo.extend(incidence[v])
assert len(seen)==len(incidence)==18 and sum(map(len,incidence.values()))==90
exp = [[w.count(x)-w.count(x.upper()) for x in 'ab'] for w in words]
assert exp[0][0]*exp[1][1]-exp[0][1]*exp[1][0] == -1
(here/'faces.json').write_text(json.dumps({'primary':'VOL_II_HOMOTOPY_II_presheaves.tex:141-155','words':words,'edge_faces':edge_faces,'triangles':triangles,'betti_1':28,'exponent_matrix':exp},indent=2)+'\n')
edges = [(1,2,3),(2,3,4),(3,4,5),(1,2,4),(2,4,5)]
weights = [1,1,1,-1,-1]
for position in range(3):
    counts = Counter()
    for triple,w in zip(edges,weights): counts[triple[position]]+=w
    assert +counts==Counter({3:1}) and not -counts
for n in range(1,6):
    for subset in combinations(range(1,6),n):
        e=sum(set(t)<=set(subset) for t in edges)
        assert e<=n
        if n>3 and e: assert e-1<=2*(n-3)
matching=[(0,7),(1,11),(2,10),(3,5),(4,9),(6,8)]
tokens = [tuple(sorted(e)) for e in [(j,(j+1)%12) for j in range(12)]+matching]
adj = [{u for edge in tokens if v in edge for u in edge if u!=v} for v in range(12)]
def aut(images):
    v=len(images)
    if v==12: return 1
    return sum(aut(images+[u]) for u in range(12) if u not in images and all((j in adj[v])==(w in adj[u]) for j,w in enumerate(images)))
assert aut([])==1
assert min(sum(((s>>u)^(s>>v))&1 for u,v in tokens) for s in range(1,(1<<12)-1))==3
stars = [sum(1<<i for i,e in enumerate(tokens) if v in e) for v in range(1,12)]
assert min(2*x.bit_count()-3*sum(s&x==s for s in stars) for x in range(1,1<<18) if x.bit_count()>=2)==3
columns=['012','013','015','025','124','135','234']
cols=[tuple(map(int,s)) for s in columns]
l1=(-3,-1,-1,0,0,0);l2=(0,-1,0,0,1,0)
assert [l1[y]-l1[x]+l2[z]-l2[x] for x,y,z in cols]==[2]*7
par=[tuple(sum(cols[i][j]==k for i in (0,2,4,5,6))%2 for k in range(6)) for j in range(3)]
assert len(set(par))==1 and sum(par[0])%2==1
print('143: 3 vertices, 17 edges, 15 triangles; 18 incidence vertices, 45 edges, rank 28; relator determinant -1')
print('76: 31 subsets and three signed marginals passed; 95: unique cubic-graph automorphism, edge connectivity 3, all 2^18 masks bounded')
print('138: seven rational dual equations and three mod-2 marginals passed')
