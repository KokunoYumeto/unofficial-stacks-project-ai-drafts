"""Independently verify the signed-coordinate category of cote 157-3.

Present the category as the opposite of the full category of free C2-sets on
one or two orbits. Compute normalized nerve homology with F2 coefficients.
Run with Python 3. No third-party packages are needed.
"""
from itertools import product


def maps_to(source, target):
    """Enumerate the underlying functions equivariant for the XOR-1 involution."""
    for images_of_even in product(range(2 * target), repeat=source):
        yield tuple(y for image in images_of_even for y in (image, image ^ 1))


def setup():
    objects = (1, 2)
    hom = {(a, b): [(a, b, f) for f in maps_to(b, a)]
           for a in objects for b in objects}
    arrows = [f for maps in hom.values() for f in maps]
    ids = {a: arrows.index((a, a, tuple(range(2 * a)))) for a in objects}
    idx = {f: i for i, f in enumerate(arrows)}
    comp = {}
    for i, (a, b, f) in enumerate(arrows):
        for j, (_, c, g) in enumerate(arrows):
            if b == arrows[j][0]:
                comp[i, j] = idx[a, c, tuple(f[k] for k in g)]
    for (i, j), ij in comp.items():
        assert comp[ids[arrows[i][0]], i] == i == comp[i, ids[arrows[i][1]]]
        for k in range(len(arrows)):
            if (j, k) in comp:
                assert comp[ij, k] == comp[i, comp[j, k]]
    left = idx[2, 1, (0, 1)]
    right = idx[2, 1, (2, 3)]
    for a in objects:
        arrows_to_one = {idx[f] for f in hom[a, 1]}
        pairs = {(comp[idx[f], left], comp[idx[f], right]) for f in hom[a, 2]}
        assert len(pairs) == len(hom[a, 2])
        assert pairs == set(product(arrows_to_one, repeat=2))
    return arrows, comp, set(ids.values())


def reduce_boundaries(previous, extensions, comp, identities):
    rowno = {path: i for i, path in enumerate(previous)}
    pivots = {}
    for path in extensions:
        vector = (1 << rowno[path[1:]]) ^ (1 << rowno[path[:-1]])
        for j in range(len(path) - 1):
            middle = comp[path[j], path[j+1]]
            if middle not in identities:
                face = path[:j] + (middle,) + path[j+2:]
                vector ^= 1 << rowno[face]
        while vector:
            k = vector.bit_length() - 1
            if k not in pivots:
                pivots[k] = vector
                break
            vector ^= pivots[k]
    return len(pivots)


def main():
    arrows, comp, ids = setup()
    succ = {i: [j for j in range(len(arrows)) if j not in ids and (i,j) in comp]
            for i in range(len(arrows))}
    basis = [(i,) for i in range(len(arrows)) if i not in ids]
    dims, ranks = [2, len(basis)], [0, 1]
    for _ in range(2, 5):
        next_basis = [p+(j,) for p in basis for j in succ[p[-1]]]
        dims.append(len(next_basis))
        ranks.append(reduce_boundaries(basis, next_basis, comp, ids))
        basis = next_basis
    assert dims == [2,24,386,6200,99586] and ranks == [0,1,23,363,5836]
    betti = [dims[j]-ranks[j]-ranks[j+1] for j in range(4)]
    print('chain dimensions:', dims, 'boundary ranks:', ranks, 'Betti numbers:', betti)


if __name__ == '__main__':
    main()
