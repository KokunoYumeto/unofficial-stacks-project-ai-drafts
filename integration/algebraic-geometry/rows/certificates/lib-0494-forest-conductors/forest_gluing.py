"""Verify that distinct prescribed branch values extend along bipartite trees."""
import collections
import itertools
import json

def decode(word, n):
    degree=[1]*n
    for v in word: degree[v]+=1
    neighbors=[set() for _ in range(n)]
    for v in word:
        leaf=next(k for k in range(n) if degree[k]==1)
        neighbors[leaf].add(v);neighbors[v].add(leaf)
        degree[leaf]-=1;degree[v]-=1
    a,b=(k for k in range(n) if degree[k]==1)
    neighbors[a].add(b);neighbors[b].add(a)
    return neighbors

def verify_graph(graph):
    work=0
    for active,branches in enumerate(graph):
        assigned={}
        for branch in branches:
            stack=[(branch,active)]
            while stack:
                vertex,parent=stack.pop()
                assert vertex not in assigned
                assigned[vertex]=branch
                stack.extend((v,vertex) for v in graph[vertex]-{parent})
        assert set(assigned)==set(range(len(graph)))-{active}
        assert all(assigned[v]==v for v in branches)
        for v,linked in enumerate(graph):
            for w in linked:
                if active not in (v,w): assert assigned[v]==assigned[w]
        work+=1
    return work

trees=0
roots=0
for n in range(2,8):
    for word in itertools.product(range(n),repeat=n-2):
        roots+=verify_graph(decode(word,n));trees+=1
print(json.dumps(dict(labelled_trees=trees,possible_active_components=roots,maximum_vertices=7)))
