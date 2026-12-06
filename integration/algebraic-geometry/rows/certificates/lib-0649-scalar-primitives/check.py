"""Check three explicit scalar-square primitives on their whole domains."""
from itertools import product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
IDENTITY = (1, 0, 0)


def multiply(r, s):
    x, a, b = r
    y, c, d = s
    return x*y % 8, (a+x*c) % 8, (d+y*b) % 8


def actors(states, units):
    return set(units) | {(x, a, b) for x in range(0, 8, 2) for a in states
                         if all((x*i+a) % 8 in states for i in states)
                         for b in range(8)}


def graph(epsilon):
    states = range(7)
    monoid = actors(states, [IDENTITY, (3, 2, 0), (5, 4, 4*epsilon), (7, 6, 4*epsilon)])
    def g(r):
        x, a, b = r
        digit = (b // 2) % 2
        return a*b + (-x + 4*digit if x in (2, 6) else 0)
    for r, s in product(monoid, repeat=2):
        w = multiply(r, s)
        assert w in monoid
        assert (g(w) - r[0]*g(s) - s[0]*g(r) - r[1]*s[2]) % 8 == 0
    return dict(actors=len(monoid), pair_identities=len(monoid)**2)


def check_functionals(states, monoid, reduced):
    # Extend each reduced functional to the ordinary bar primitive.
    def functional(r, i):
        x, a, b = r
        return a*b*i if x == 0 else -reduced(r, i)
    count = small = 0
    for r, s in product(monoid, repeat=2):
        w = multiply(r, s)
        assert w in monoid
        for i in states:
            if i == 0:
                continue
            image = (s[1] + s[0]*i) % 8
            lhs = functional(w, i) - r[0]*functional(s, i)
            lhs -= functional(r, image) - functional(r, s[1])
            assert (lhs-r[1]*s[2]*i) % 8 == 0, (r, s, i, lhs)
            count += 1
            small += (r[0] != 0 and s[0] != 0 and IDENTITY not in (r, s))
    return dict(actors=len(monoid), ordinary_identities=count, reduced_identities=small)


def reflection(case, data):
    states = data["states"]
    mirror = (7, [6, 4, 2][case], 1)
    monoid = actors(states, [IDENTITY, mirror])
    table = {}
    for r in monoid:
        x, a, b = r
        digits = "0" * (len(states)-1)
        if r == mirror:
            digits = data["reflection"]
        elif x in (2, 4, 6):
            digits = data["rows"][f"{x},{a}"][b % 4]
        vector = dict(zip(states, [0]+[int(n) for n in digits], strict=True))
        if x == 4 and a in (1, 5) and b >= 4:
            if case == 0 and b % 4 in (2, 3):
                vector[3] += 4
            if case == 2:
                for position in (1, 4):
                    vector[states[position]] += 4
        table[r] = vector
    return check_functionals(states, monoid, lambda r, i: table[r][i])


def even_slopes():
    states = range(8)
    def reduced(r, i):
        x, a, b = r
        if x in (0, 1):
            return 0
        return -a*b*i + (4*b*(i % 2)*((i // 2) % 2) if x in (2, 6) else 0)
    return check_functionals(states, actors(states, [IDENTITY]), reduced)


if __name__ == "__main__":
    vectors = json.loads((HERE / "reflection-vectors.json").read_text())
    results = dict(seven_row_graphs=[graph(i) for i in (0, 1)],
                   reflections=[reflection(i, d) for i, d in enumerate(vectors)],
                   even_slope_monoid=even_slopes())
    assert [d["reduced_identities"] for d in results["reflections"]] == [76614,47045,63845]
    print(json.dumps(results, indent=2))
