from collections import Counter,deque
from itertools import combinations
import re
from pathlib import Path
def norm(t):
 k=next(x for x in t if x%13);inv=pow(k,-1,13);return tuple(x*inv%13 for x in t)
def mul(g,h):
 a,b,c,d=g;x,y,z,w=h;return norm((a*x+b*z,a*y+b*w,c*x+d*z,c*y+d*w))
def inv(g):
 a,b,c,d=g;return norm((d,-b,-c,a))
I=(1,0,0,1);x=norm((0,1,12,0));y=norm((1,2,5,11));a=norm((1,10,5,12));z=inv(mul(x,y))
G={I};front=[I]
for g in front:
 for v in (x,y):
  h=mul(g,v)
  if h not in G:G.add(h);front.append(h)
U=[I]
while (v:=mul(U[-1],z))!=I:U.append(v)
def vrt(g):return min(mul(g,u) for u in U)
def orb(g):return min(vrt(mul(u,g)) for u in U)
S={vrt(g) for g in G};ed={frozenset((vrt(g),vrt(mul(g,x)))) for g in G};fa={frozenset((vrt(g),vrt(mul(g,y)),vrt(mul(mul(g,y),y)))) for g in G}
dist={vrt(I):0};queue=deque(dist); adj={g:{v for e in ed if g in e for v in e if v!=g} for g in S}
while queue:
 g=queue.popleft()
 for h in adj[g]:
  if h not in dist:dist[h]=dist[g]+1;queue.append(h)
table=Path('integration/units/sources/lib-0711/VOL_IV_B_COMBINATORIAL_regular_polyhedra.tex').read_text()
rows={int(i):(tuple(map(int,rep.split(','))),int(di),set(map(int,ne.split(',')))) for i,rep,di,ne in re.findall(r'^(\d+)\&\$\(([^)]+)\)\$\&(\d+)\&([0-9,]+)',table,re.M)}
index={r[0]:i for i,r in rows.items()}
for i,(v,di,ne) in rows.items():
 assert orb(v)==v and dist[vrt(v)]==di and {index[orb(h)] for h in adj[vrt(v)]}==ne
fold={g:min(g,vrt(mul(g,a))) for g in S}
edges={frozenset(fold[g] for g in e) for e in ed};faces={frozenset(fold[g] for g in f) for f in fa}
assert (len(G),len(S),len(set(fold.values())),len(edges),len(faces))==(1092,156,78,546,364)
assert all(len(v)==2 for v in edges) and all(len(v)==3 for v in faces)
v=fold[vrt(I)]; link={frozenset(f-{v}) for f in faces if v in f};verts=set.union(*(set(e) for e in link));comps=[]
while verts:
 s=verts.pop();comp={s};todo=[s]
 for t in todo:
  for u in set().union(*(set(e) for e in link if t in e))&verts:
   comp.add(u);todo.append(u);verts.remove(u)
 comps.append(len(comp))
assert sorted(comps)==[7,7] and len(rows)==24 and Counter(dist.values())==Counter({0:1,1:7,2:21,3:56,4:63,5:8}) and dist[vrt(a)]==5
print('All 24 source rows checked; distances, 78/546/364 incidences, two seven-cycles verified.')
