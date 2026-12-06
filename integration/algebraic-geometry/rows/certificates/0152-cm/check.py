"""Finite Jacobi-sum, norm and real circular-unit enumeration."""
from collections import Counter

def jacobi_sum(p, q, primitive):
    assert (q - 1) % p == 0
    log = {pow(primitive, n, q): n for n in range(q - 1)}
    assert len(log) == q - 1
    terms = Counter((log[x] + log[(1 - x) % q]) % p for x in range(2, q))
    return [-terms[j] for j in range(p)]

def reduce_cyclotomic(values):
    constant = values[-1]
    return tuple(coefficient - constant for coefficient in values[:-1])

p = 29
value = jacobi_sum(p, 59, 2)
coefficients = reduce_cyclotomic(value)
assert {j for j, a in enumerate(coefficients) if a == 2} == {4, 5, 9, 13, 14, 24, 26}
assert {j for j, a in enumerate(coefficients) if a == -2} == {7, 10, 17, 19, 22, 23, 25}
assert coefficients[27] == 1
assert reduce_cyclotomic([sum(value[i] * value[(i-j) % p] for i in range(p)) for j in range(p)]) == (59,) + (0,) * 27
period = [min(pow(2, n, 163), 163 - pow(2, n, 163)) for n in range(82)]
assert len(set(period[:-1])) == 81 and period[-1] == period[0]
blocks = [sum(1 << k for k in range(i, 81, 3)) for i in range(3)]
assert blocks[0] ^ blocks[1] ^ blocks[2] == (1 << 81) - 1
assert len({0, *blocks}) == 4
print("59-Jacobi norm 59; 163 real period 81; three disjoint cyclic classes have rank two modulo the constant vector.")
