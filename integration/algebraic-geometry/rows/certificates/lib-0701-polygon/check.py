"""Check the trace factors and compare closure with explicit affine permutations."""
from sympy import Poly, cyclotomic_poly, divisors, factorint, primerange, symbols
from math import prod

T, U = symbols("T U")
one = Poly(1, U)
u = Poly(U, U)
half = [one, u]
for j in range(2, 41):
    half.append(u * half[-1] - half[-2])
f = {1: one, 2: one}
trace = {}
for n in range(3, 81):
    m = n // 2
    f[n] = half[m - 1] if n % 2 == 0 else half[m] + half[m - 1]
    trace[n] = f[n].exquo(prod((trace[d] for d in divisors(n) if 3 <= d < n), start=one))
    e = trace[n].degree()
    # Recover the entire cyclotomic polynomial by binomial expansion.
    from math import comb
    coeffs = [0] * (2 * e + 1)
    for (j,), a in trace[n].terms():
        for k in range(j + 1):
            coeffs[e+j-2*k] += a * comb(j, k)
    assert Poly.from_list(coeffs[::-1], T) == Poly(cyclotomic_poly(n, T), T)

def affine_order(a, modulus):
    frame = ((0, 0), (1, 0), (0, 1))
    current = frame
    for d in range(1, 8 * modulus * modulus + 1):
        current = tuple(((1 + a*x - y) % modulus, x) for x, y in current)
        if current == frame:
            return d
    raise ArithmeticError((a, modulus))

tests = orders = fibres = 0
for q in range(2, 29):
    for a in range(q):
        order = affine_order(a, q)
        for n in range(3, 81):
            assert (int(f[n].eval(a)) % q == 0) == (n % order == 0)
            tests += 1
            if list(factorint(q).values()) == [1] and int(trace[n].eval(a)) % q == 0:
                m = n
                while m % q == 0:
                    m //= q
                expected = m if m > 2 else (4 if q == 2 else m*q)
                assert order == expected
                orders += 1
for p in primerange(3, 41):
    for n, center in [(p, 2), (2*p, -2)]:
        assert trace[n].set_modulus(p) == Poly((U-center)**((p-1)//2), U, modulus=p)
        fibres += 1
print(f"Trace polynomials identified over Z for n=3,...,80; {tests} affine closure tests over Z/q for q=2,...,28; {orders} primitive trace root/order tests in prime fields; {fibres} exceptional fibre identities.")
