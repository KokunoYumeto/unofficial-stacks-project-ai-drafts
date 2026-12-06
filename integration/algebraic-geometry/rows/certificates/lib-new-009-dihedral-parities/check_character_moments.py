"""Independent exact character/indicator checks for the dihedral family."""
from fractions import Fraction
from itertools import product
from math import comb, isqrt
import json


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def exterior_traces(nu, a, degree):
    # H^1 consists of 2a sign characters and two augmentation representations.
    d = (nu - 1) // 2
    trace_one = choose(2*a + 4*d, degree)
    trace_sigma = sum((-1)**j * choose(2*a + 2*d, j) * choose(2*d, degree-j)
                      for j in range(degree+1))
    trace_rho = sum(comb(2, j) * choose(2*a - 2, degree - nu*j) for j in range(3))
    return trace_one, trace_sigma, trace_rho


def multiplicities(nu, traces):
    identity, sigma, rho = traces
    scalar = identity + (nu-1)*rho
    numerators = [scalar + nu*sigma, scalar - nu*sigma, 2*(identity - rho)]
    assert all(x % (2*nu) == 0 for x in numerators)
    return [x // (2*nu) for x in numerators]


def parity_table():
    cases = []
    for nu in range(5, 128, 2):
        if any(nu % p == 0 for p in range(2, isqrt(nu)+1)):
            continue
        d = (nu-1)//2
        traces = exterior_traces(nu, nu-1, 2*nu-4)
        mult = multiplicities(nu, traces)
        assert [x%2 for x in mult] == [d%2, d%2, 1]
        free = mult[0]%2 + mult[1]%2 + 2*d*(mult[2]%2)
        marked = (mult[0]-1)%2 + (mult[1]-1)%2 + 2*d*((mult[2]-2)%2)
        assert (free, marked) == (nu-(-1)**d, nu+(-1)**d)
        cases.append(dict(nu=nu, dimension=2*nu-4, residual=[free, marked]))
    at_four = exterior_traces(5,2,4)
    ambient = multiplicities(5, at_four)
    alternating = [sum((-1)**i * exterior_traces(5,2,i)[j] for i in range(4)) for j in range(3)]
    low = multiplicities(5, alternating)
    assert at_four == (495,-17,0) and ambient == [41,58,99] and low == [-19,-14,-33]
    constants = [-2*l-h for l,h in zip(low,ambient)]
    assert constants == [-3,-30,-33]
    assert 1+2*2 == 5
    return cases, dict(traces=at_four, ambient=ambient, low=low, constants=constants)


def fourth_moments():
    total = 0
    for weights in ((1,),(-3,1),(2,-1,4),(1,0,-3,2),(-4,1,-2,3,5),(3,-2,2,-1,2,-3)):
        for den in range(2,11):
            v = Fraction(1, den**2)
            mass = 0
            for xs in product([0,1], repeat=len(weights)):
                s = sum(x*w for x,w in zip(xs,weights)) - v*sum(weights)
                mass += s**4 * v**sum(xs) * (1-v)**(len(xs)-sum(xs))
            two=sum(w**2 for w in weights);four=sum(w**4 for w in weights)
            formula=3*v**2*(1-v)**2*(two**2-four)+(v*(1-v)**4 + (1-v)*v**4)*four
            assert mass == formula
            total+=1
    return total


if __name__ == '__main__':
    cases,four=parity_table()
    print(json.dumps(dict(character_cases=cases, fourfold=four, exact_mock_moments=fourth_moments()),indent=2))
