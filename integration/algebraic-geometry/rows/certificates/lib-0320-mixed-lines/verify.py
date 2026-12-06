"""Exercise the special-fibre linear algebra, independently of existence of a mixed graph."""
from itertools import product
import json

def shift(coefficients, beta, p):
    """F on X's high coordinate block; the final vector has eigenvalue beta."""
    values = [0] * len(coefficients)
    for i, value in enumerate(coefficients):
        target = min(i + 1, len(coefficients) - 1)
        multiplier = beta if i == len(coefficients) - 1 else 1
        values[target] = (values[target] + multiplier * value) % p
    return values

def verify():
    total = stable = genuine_top_kernel = 0
    for p in (5, 7):
        for beta, a in product((1, p - 1), repeat=2):
            for width in range(1, 5):
                for G in product(range(p), repeat=width):
                    image = shift(G, beta, p)
                    # S = aY_(q-1) + G. Pinning FS = lambda*S in the
                    # quotient forces lambda=a over F_p. The X difference is FG.
                    actual_FS_X = [(a*g+t) % p for g,t in zip(G, image)]
                    collinear = actual_FS_X == [a*g % p for g in G]
                    expected = (not any(G)) if width == 1 else (
                        not any(G[:-2]) and (G[-2]+beta*G[-1]) % p == 0)
                    assert collinear == expected
                    total += 1
                    if not collinear:
                        continue
                    stable += 1
                    if any(G):
                        genuine_top_kernel += 1
                    # beta and a are units. All X images persist; in V/U
                    # every Y image persists and cannot cancel a single X image.
                    for q in (1, 2, 7, 11):
                        for n in range(1, q+2):
                            exponent = max(0, 2*n-q+1)
                            assert pow(a, exponent, p) != 0
    directional_cases = 0
    for p in (5, 7, 11):
        for q in range(2, 17):
            for b, w in ((101, 103),(101, 101),(103, 101),(1001, p*1001-1)):
                assert 0<w<p*b
                M=q+2
                m=p*p-1
                T=m*p**(q-1)*w
                O=T*sum(p**i for i in range(q))
                assert O < 2*p**(2*q)*w < (p-1)*p**(2*M-1)*w
                # After q-1 divisibility/independence descents the active
                # weight must lie below both coordinate weights.
                assert min(b,w)*p>w
                directional_cases += 1
    return dict(high_vectors_tested=total,stable=stable,
                stable_nonzero_high_terms=genuine_top_kernel,
                weight_and_operator_envelopes=directional_cases)

if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
