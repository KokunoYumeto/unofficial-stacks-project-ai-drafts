"""Reconstruct the nine-vertex Stanley–Reisner surface in SA04, D.1(7)(c)."""
from collections import Counter, defaultdict
from itertools import combinations
import json
from sympy import Matrix

def main():
    facets = [tuple(map(int, word)) for word in
              '125 127 134 139 145 179 236 238 256 278 346 389 458 467 478 569 589 679'.split()]
    faces_of_edge = defaultdict(list)
    verts = sorted(set().union(*map(set, facets)))
    for face_no, facet in enumerate(facets):
        for edge in combinations(facet, 2):
            faces_of_edge[edge].append(face_no)
    edges = sorted(faces_of_edge)
    assert all(len(adj) == 2 for adj in faces_of_edge.values())
    for v in verts:
        link = [tuple(x for x in facet if x != v) for facet in facets if v in facet]
        graph = defaultdict(set)
        for a, b in link:
            graph[a].add(b)
            graph[b].add(a)
        seen = {next(iter(graph))}
        for _ in graph:
            seen |= set().union(*(graph[x] for x in seen))
        assert sorted(map(len, graph.values())) == [2]*6 and len(seen)==6
    bd1 = Matrix([[int(v == j)-int(v == i) for i,j in edges] for v in verts])
    bd2 = Matrix([[int(edge==(b,c))-int(edge==(a,c))+int(edge==(a,b)) for a,b,c in facets] for edge in edges])
    assert bd1*bd2 == Matrix.zeros(len(verts),len(facets))
    kernel = bd2.nullspace()
    assert len(kernel)==1 and all(abs(n)==1 for n in kernel[0])
    assert bd1.rank()==8 and bd2.rank()==17
    assert len(verts)-len(edges)+len(facets)==0
    # Closed, orientable, connected triangulated surface of Euler characteristic zero.
    print(json.dumps(dict(f_vector=[len(verts),len(edges),len(facets)],boundary_ranks=[8,17],
                          integral_orientation=list(map(int,kernel[0])),betti=[1,2,1],
                          link_lengths=[6]*len(verts)),indent=2))

if __name__ == '__main__':
    main()
