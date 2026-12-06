"""Enumerate all congruences of the left regular act of End_Delta([2])."""
from collections import Counter
from itertools import combinations_with_replacement
import json


def partitions(n):
    if n == 0:
        yield ()
        return
    for word in partitions(n - 1):
        for label in range(2 + max(word, default=-1)):
            yield word + (label,)


def main():
    monoid = list(combinations_with_replacement(range(3), 3))
    translations = [[monoid.index(tuple(m[i] for i in x)) for x in monoid] for m in monoid]
    counts = Counter()
    total = 0
    for word in partitions(len(monoid)):
        total += 1
        pairs = [(i, word.index(label)) for i, label in enumerate(word) if word.index(label) != i]
        if all(word[t[i]] == word[t[j]] for t in translations for i, j in pairs):
            counts[max(word) + 1] += 1
    assert total == 115975
    assert counts == {1: 1, 2: 1, 3: 3, 4: 7, 5: 3, 6: 3, 7: 5, 8: 1, 10: 1}
    print(json.dumps({'partitions': total, 'stable': sum(counts.values()), 'sizes': counts}, sort_keys=True))


if __name__ == '__main__':
    main()
