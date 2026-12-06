"""Independently check the two explicit elliptic-curve counts and gluing lattices."""
from math import gcd
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def torsion(rows):
    form = smith_normal_form(Matrix(rows), domain=ZZ)
    return tuple(abs(int(x)) for x in form.diagonal() if abs(x) > 1)


def diagonal_torsion(values):
    return torsion(Matrix.diag(*values).tolist())


assert 1 + sum((y*y + y + x**3 + x*x) % 2 == 0 for x in range(2) for y in range(2)) == 5
assert 1 + sum((y*y - x**3 + x + 1) % 3 == 0 for x in range(3) for y in range(3)) == 1
for a in range(-18, 19):
    for b in range(-18, 19):
        if not (a or b):
            continue
        c, e = gcd(a, b), gcd(5, a-2*b)
        relations = [[3, 0, 0, 0], [0, 5, 0, 0], [0, a-2*b, 0, 0],
                     [a*a+b*b, 0, a, b]]
        assert torsion(relations) == diagonal_torsion([3, c, e])
        assert torsion(relations + [[1,0,0,0],[0,1,0,0]]) == diagonal_torsion([c])
for m in range(1,81):
    # Coordinates (B,1,zeta). Trace(zeta)=-1.
    assert torsion([[m*m,m,0],[2*m,0,0],[-m,0,0]]) == diagonal_torsion([m,m])
print("F2 and F3 point counts verified; 1368 Gaussian shears and 80 nodal shears agree.")
