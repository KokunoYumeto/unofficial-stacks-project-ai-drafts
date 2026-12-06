"""Enumerate labelled strict partial orders through four points and test each deletion marginal."""
from functools import lru_cache
from itertools import combinations, permutations
from collections import Counter
import json

@lru_cache(maxsize=None)
def weights(points, relations):
    pair = set(relations)
    answer = {}
    for order in permutations(points):
        position = {value: i for i, value in enumerate(order)}
        if any(position[x] >= position[y] for x, y in pair):
            continue
        if not order:
            answer[order] = 1
            continue
        value = 0
        for cuts in range(1 << (len(order) - 1)):
            blocks = [[order[0]]]
            for i, x in enumerate(order[1:]):
                if cuts & (1 << i):
                    blocks.append([])
                blocks[-1].append(x)
            if all(all(x < y and (x, y) not in pair for x, y in combinations(block, 2)) for block in blocks):
                value += (-1) ** (len(order) + len(blocks))
        answer[order] = value
    return answer

def check(size):
    points = tuple(range(size))
    pairs = tuple(permutations(points, 2))
    count = checks = 0
    for mask in range(1 << len(pairs)):
        relation = frozenset(p for i, p in enumerate(pairs) if mask & (1 << i))
        if any((y, x) in relation for x, y in relation):
            continue
        if any((x, z) not in relation for x, y in relation for u, z in relation if y == u):
            continue
        table = weights(points, relation)
        assert sum(table.values()) == 1
        count += 1
        for point in points:
            smaller = tuple(x for x in points if x != point)
            restricted = frozenset(p for p in relation if point not in p)
            marginal = Counter()
            for order, value in table.items():
                marginal[tuple(x for x in order if x != point)] += value
            assert all(marginal[o] == v for o, v in weights(smaller, restricted).items())
            checks += 1
    return dict(size=size, labelled_orders=count, deletion_comparisons=checks)

if __name__ == '__main__':
    print(json.dumps([check(n) for n in range(5)], indent=2))
