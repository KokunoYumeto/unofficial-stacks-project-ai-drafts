"""Check the finite category and the comma graph of TOTEX2 C, lines 301–328."""
from collections import Counter, defaultdict
from itertools import product
import json

endpoints = {'1x': ('x', 'x'), '1T': ('T', 'T'), '1S': ('S', 'S'),
             'c': ('x', 'T'), 'd': ('x', 'T'), 'f': ('T', 'S'),
             'g': ('T', 'S'), 'h': ('x', 'S')}


def compose(second, first):
    assert endpoints[first][1] == endpoints[second][0]
    if second.startswith('1'):
        return first
    if first.startswith('1'):
        return second
    assert first in 'cd' and second in 'fg'
    return 'h'


triples = 0
for a, b, c in product(endpoints, repeat=3):
    if endpoints[a][1] == endpoints[b][0] and endpoints[b][1] == endpoints[c][0]:
        assert compose(c, compose(b, a)) == compose(compose(c, b), a)
        triples += 1

legs = [('g', 'f'), ('g', 'f'), ('g', 'g'), ('f', 'g'), ('f', 'f')]
adjacent = defaultdict(list)
for i, maps in enumerate(legs):
    for label in ('c', 'd'):
        for side, arrow in enumerate(maps):
            source = ('T', i, label)
            target = ('S', (i + side) % len(legs), compose(arrow, label))
            adjacent[source].append(target)
            adjacent[target].append(source)

pending = [next(iter(adjacent))]
visited = set(pending)
while pending:
    for neighbor in adjacent[pending.pop()]:
        if neighbor not in visited:
            visited.add(neighbor)
            pending.append(neighbor)
edges = sum(map(len, adjacent.values())) // 2
assert len(visited) == len(adjacent) == 15 and edges == 20
assert all(len(neighbors) == (4 if vertex[0] == 'S' else 2)
           for vertex, neighbors in adjacent.items())
print(json.dumps({'category_arrows': len(endpoints), 'composable_triples': triples,
                  'comma_vertices': len(visited), 'comma_edges': edges,
                  'rank_first_homology': edges - len(visited) + 1,
                  'degree_counts': dict(sorted(Counter(map(len, adjacent.values())).items()))}, indent=2))
