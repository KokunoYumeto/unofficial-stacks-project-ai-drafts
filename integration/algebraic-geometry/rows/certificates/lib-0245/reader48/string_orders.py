"""Close the indicated homogeneous matrix blocks under left multiplication over Z."""
from math import prod
from sympy import Matrix, zeros
from sympy.matrices.normalforms import hermite_normal_form


def integral_index(n, unit_lowering):
    # Index every matrix entry by row and column degrees and string.
    components = {}
    for string in range(n + 1):
        for row in range(n - string + 1):
            for column in range(n - string + 1):
                key = (string + 2 * row, string + 2 * column)
                components.setdefault(key, []).append((string, row, column))
    blocks = {}
    for key, cells in components.items():
        blocks[key] = Matrix.ones(len(cells), 1) if key[0] == key[1] else zeros(len(cells), 0)
    while True:
        spans = dict(blocks)
        for (rowdeg, coldeg), basis in blocks.items():
            entries = components[(rowdeg, coldeg)]
            for step in (1, -1):
                target = rowdeg + 2 * step, coldeg
                if target not in blocks:
                    continue
                dest = components[target]
                transform = zeros(len(dest), len(entries))
                for j, (string, row, col) in enumerate(entries):
                    index = string, row + step, col
                    if index in dest:
                        transform[dest.index(index), j] = (
                            row * (n - string - row + 1)
                            if step == -1 and not unit_lowering else 1
                        )
                spans[target] = spans[target].row_join(transform * basis)
        next_blocks = {key: hermite_normal_form(mat) for key, mat in spans.items()}
        if next_blocks == blocks:
            return prod(abs(mat.det()) for mat in blocks.values())
        blocks = next_blocks


for n, index in [(1, 1), (2, 32), (3, 483729408)]:
    assert integral_index(n, False) == index
    assert integral_index(n, True) == 1
    print(n, index, 1)
