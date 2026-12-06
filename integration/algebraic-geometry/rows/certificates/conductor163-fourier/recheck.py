"""Exact binary arithmetic for the conductor-163 Fourier word, including its cubic swap defect."""
import hashlib
import json

p = 163
cyclotomic = (1 << p) - 1

def representative(value):
    return value ^ cyclotomic if value >> 162 else value

def rotate(value, exponent):
    exponent %= p
    return ((value << exponent) & cyclotomic) | (value >> (p - exponent))

def multiply(left, right):
    value = 0
    while right:
        least_bit = right & -right
        value ^= rotate(left, least_bit.bit_length() - 1)
        right ^= least_bit
    return representative(value)

def power(value, exponent):
    out = 1
    while exponent:
        if exponent & 1:
            out = multiply(out, value)
        value = multiply(value, value)
        exponent //= 2
    return out

def transform(row):
    out = []
    for i in range(p):
        value = 0
        for u, entry in enumerate(row):
            value ^= rotate(entry, -i*u)
        out.append(representative(value))
    return out

group_order = (1 << 162) - 1
assert pow(2, 81, p) == p-1 and pow(2, 54, p) == 104
for candidate in range(2, 1000):
    root = power(candidate, group_order//7)
    if root != 1:
        break
else:
    raise ArithmeticError("No primitive seventh root found")
xi = next(t for t in (power(root, j) for j in range(1, 7)) if power(t, 3) ^ t == 1)
c = [0]*p
for j in range(p-1):
    c[pow(2,j,p)] = power(xi, pow(2,j,7))
inverse = [0] + [power(representative((1 << u) ^ 1), group_order-1) for u in range(1,p)]
for u in range(1,p):
    assert multiply(inverse[u], representative((1 << u) ^ 1)) == 1
a = []
for u in range(p):
    a.append([multiply(multiply(c[u] ^ c[v] ^ c[(u+v)%p], inverse[u]),inverse[v]) for v in range(p)])
for u in range(p):
    for v in range(p):
        w = (-u-v)%p
        assert a[u][v] == a[v][u] and multiply(a[u][v],a[u][v]) == a[(2*u)%p][(2*v)%p]
        assert representative(a[u][v] ^ rotate(a[w][u],-v) ^ rotate(a[v][w],w)) == 0

# Division by p^2 is the identity on the even coefficients modulo four.
first = [transform(row) for row in a]
coeff = list(map(list,zip(*(transform(col) for col in zip(*first)))))
assert all(x in (0,1) for row in coeff for x in row)
def evaluate(i,j):
    total = 0
    for u,row in enumerate(coeff):
        for v,bit in enumerate(row):
            if bit:
                total ^= 1 << ((i*u+j*v)%p)
    return representative(total)
for i,j in [(0,0),(0,1),(1,0),(1,1),(1,2),(2,1),(57,89),(160,161)]:
    assert evaluate(i,j) == a[i][j]

# Diagonal specialization collects the squared commutators contributing X_(k+2)+X_k.
diagonal = [sum(coeff[i][(k-i)%p] for i in range(p))%2 for k in range(p)]
cubic_indices = [k for k in range(p) if diagonal[k] and k not in (0,p-2)]
pairs = {tuple(sorted((k,(k+2)%p))) for k in cubic_indices}
assert len(pairs) == len(cubic_indices) and cubic_indices
trace = 0
for j in range(27):
    v = pow(2,3*j,p)
    trace ^= c[v] ^ c[v] ^ c[(2*v)%p]
assert trace == multiply(xi,xi) and trace != 0
print(json.dumps({"field_polynomial":"1+Z+...+Z^162","xi_hex":hex(xi),"beta_trace_hex":hex(trace),
                  "coefficient_pairs_checked":p*p,"nonzero_word_exponents":sum(map(sum,coeff)),
                  "fourier_bits_sha256":hashlib.sha256(bytes(y for row in coeff for y in row)).hexdigest(),
                  "nonexceptional_cubic_indices":cubic_indices,
                  "distinct_cubic_monomials_after_swap":4*len(pairs)},indent=2))
