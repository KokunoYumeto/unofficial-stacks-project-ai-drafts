"""Check the exceptional three-row actors and the ordinary bar primitive modulo 4."""
from itertools import product
import json


def multiply(left, right):
    x, a, b = left
    y, c, d = right
    return x*y % 4, (a+x*c) % 4, (d+y*b) % 4


def corner(actor):
    x, a, b = actor
    return (a*b+(a-1 if x == 2 else 0)) % 4


def check(column_translation):
    actors = [(1, 0, 0), (3, 0, column_translation)]
    actors += [(0, a, b) for a in (0, 1, 3) for b in range(4)]
    actors += [(2, a, b) for a in (1, 3) for b in range(4)]
    mult = {(r, s): multiply(r, s) for r, s in product(actors, repeat=2)}
    assert set(mult.values()) == set(actors)
    for (r, s), rs in mult.items():
        assert (corner(rs)-r[0]*corner(s)-s[0]*corner(r)-r[1]*s[2]) % 4 == 0
    for r, s, t in product(actors, repeat=3):
        assert mult[mult[r, s], t] == mult[r, mult[s, t]]
    def primitive(r, s, t):
        return r[2]*corner(s)*t[1]
    for r, s, t, u in product(actors, repeat=4):
        boundary = (primitive(s, t, u)-primitive(mult[r,s], t, u)
                    +primitive(r, mult[s,t], u)-primitive(r, s, mult[t,u])
                    +primitive(r, s, t))
        assert (boundary-r[2]*s[1]*t[2]*u[1]) % 4 == 0
    return dict(column_translation=column_translation, actors=len(actors),
                corner_pairs=len(actors)**2, associative_triples=len(actors)**3,
                bar_cup_quadruples=len(actors)**4)


if __name__ == '__main__':
    print(json.dumps([check(1), check(3)], indent=2))
