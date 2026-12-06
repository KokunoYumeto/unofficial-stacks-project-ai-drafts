"""Finite residue and rank check for the Tango curve y²+y=x¹⁵ in characteristic two."""
from math import comb
import json

PRECISION = 96
MASK = (1 << PRECISION) - 1


def multiply(a, b):
    product = 0
    while b:
        if b & 1:
            product ^= a
        a = (a << 1) & MASK
        b >>= 1
    return product


def power(a, n):
    r = 1
    for _ in range(n):
        r = multiply(r, a)
    return r


def inverse(a):
    assert a & 1
    r = 1
    for i in range(1, PRECISION):
        if (multiply(a, r) >> i) & 1:
            r ^= 1 << i
    return r


# t=x^7/y and U=t^2*x.  The curve equation gives U=1+t^15/U^7.
u = 1
for _ in range(PRECISION // 15 + 1):
    u = 1 ^ ((inverse(power(u, 7)) << 15) & MASK)
assert power(u, 8) ^ power(u, 7) == 1 << 15
# x=t^-2*U, so x' = t^-2 *U' in characteristic two.
du = sum(1 << (j - 1) for j in range(1, PRECISION, 2) if (u >> j) & 1)
assert du & ((1 << 15) - 1) == 1 << 14
normalized_dx = du >> 14  # dx/dt=t^12*normalized_dx
residues = []
for j in range(10):
    target = 2 * j - 12
    value = 0 if target < 0 else (multiply(power(u, j), normalized_dx) >> target) & 1
    residues.append(value)
assert residues == [int(j == 6) for j in range(10)]
matrix = [[residues[i+j] for j in range(5)] for i in range(6)]
kernel = [int(v) for v in range(1<<6)
          if all(sum(((v >> i) & 1)*matrix[i][j] for i in range(6)) % 2 == 0 for j in range(5))]
assert kernel == [0,1,2,3]
# Count monomials x^a*y^b in O(m*P_infinity), b=0,1, with pole <=m.
hN = {j:sum(1 for b in range(2) for a in range(j+1) if 2*a+15*b<=2*j) for j in range(7)}
hV_N2 = hN[2] + 2
hL = [1, hN[1]+hN[3], hV_N2+hN[4]+hN[6]]
hX = [sum(comb(555+j,j)*hL[m-j] for j in range(m+1)) for m in range(3)]
assert hL == [1,6,17] and hX == [1,562,158199]
print(json.dumps({'precision_F2':PRECISION,'residues_k0_to_9':residues,'cup_matrix':matrix,
                  'kernel_masks':kernel,'rank':4,'h0_L0_L1_L2':hL,
                  'one_forms_twists_e0_e1_e2_e3':[hX[2],hX[1],hX[0],0],
                  'sufficient_product_degree_m':hX[2]+2},indent=2))
