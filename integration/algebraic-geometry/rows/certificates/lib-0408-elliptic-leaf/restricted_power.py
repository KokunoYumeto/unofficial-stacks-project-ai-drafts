"""Check the restricted pth power, independently of Cartier, on rational residue curves."""
from collections import Counter


def reduce_poly(poly, prime):
    poly = [x % prime for x in poly]
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def add(left, right, prime):
    result = [0] * max(len(left), len(right))
    for poly in [left, right]:
        for exponent, coefficient in enumerate(poly):
            result[exponent] += coefficient
    return reduce_poly(result, prime)


def product(left, right, prime):
    result = [0] * (len(left) + len(right))
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return reduce_poly(result, prime)


def derivative(poly, prime):
    return reduce_poly([i * poly[i] for i in range(1, len(poly))], prime)


def differentiate_on_curve(poly, y_power, cubic, prime):
    # Store functions as f(x)y^e, e=0,1, with y²=P(x).
    df = derivative(poly, prime)
    if y_power == 0:
        return df, 1
    half_derivative = product([pow(2, -1, prime)], derivative(cubic, prime), prime)
    return add(product(cubic, df, prime), product(half_derivative, poly, prime), prime), 0


def check(prime):
    counts = Counter()
    for g2 in range(prime):
        for g3 in range(prime):
            if (g2**3 - 27 * g3**2) % prime == 0:
                continue
            cubic = reduce_poly([-g3, -g2, 0, 4], prime)
            power = [1]
            for _ in range((prime - 1) // 2):
                power = product(power, cubic, prime)
            power.extend([0] * prime)
            hasse, transverse = power[prime - 1], power[prime - 2]
            assert (hasse, transverse) != (0, 0)
            value, parity = [0, 1], 0  # start at x
            for _ in range(prime - 1):
                value, parity = differentiate_on_curve(value, parity, cubic, prime)
            # D^p(t) = -D^(p-1)(x) since D(t)=-(x+a).
            assert parity == 0 and value == reduce_poly([-transverse, hasse], prime)
            value, parity = differentiate_on_curve(value, parity, cubic, prime)
            assert parity == 1 and value == reduce_poly([hasse], prime)
            if (g2, g3) == (4, 0):
                assert (transverse != 0) == (prime % 4 == 3)
            counts['ordinary' if hasse else 'supersingular'] += 1
    return dict(counts)


if __name__ == '__main__':
    for p in [5, 7, 11, 13, 17, 19]:
        print(p, check(p))
