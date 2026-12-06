"""Exact finite flat example over Z[u]/(u^2-2), before completion."""
import json
from itertools import product

# The coefficient (a,b) represents a+bu. A monomial mask denotes a
# squarefree product of commuting z_i with z_i^2=-u z_i.
ZERO, ONE, U, MINUS_U = (0, 0), (1, 0), (0, 1), (0, -1)

def coefficient_product(a, b):
    return (a[0]*b[0] + 2*a[1]*b[1], a[0]*b[1] + a[1]*b[0])

def total(*terms):
    result = {}
    for term in terms:
        for monomial, (a,b) in term.items():
            c,d = result.get(monomial, ZERO)
            result[monomial] = a+c, b+d
    return {m: value for m, value in result.items() if value != ZERO}

def scale(value, polynomial):
    return {m: coefficient_product(value, c) for m,c in polynomial.items()}

def times(x,y):
    terms = []
    for m,a in x.items():
        for n,b in y.items():
            c = coefficient_product(a,b)
            for _ in range((m & n).bit_count()):
                c = coefficient_product(c,MINUS_U)
            terms.append({m|n:c})
    return total(*terms)

def law(z,w):
    return total(z,w,scale(U,times(z,w)))

z,w,h = ({mask:ONE} for mask in (1,2,4))
identity = {0:ONE}
sum2 = law(z,w)
assert total(times(sum2,sum2),scale(U,sum2)) == {}
assert law(law(z,w),h) == law(z,law(w,h))
assert law(z,w) == law(w,z)
assert law(z,{}) == law({},z) == z
assert law(z,z) == {}
linear = total(identity,scale(U,z))
assert times(linear,linear) == identity
# The formal derivative in the second variable equals 1+uz.
# The nontrivial z coefficient has u-valuation one in the free basis.
assert linear == {0:ONE, 1:U} and U[1] % 2 == 1
# In two coordinates basis monomials correspond to 0,1,2,3.
assert set().union(z, w, times(z,w), identity) == {0,1,2,3}
global_examples = translation_examples = principal_ties = 0
for x_weight,y_weight in product(range(1,129), repeat=2):
    corrections = [1+x_weight,1+y_weight]
    principals = [2*x_weight,2*y_weight]
    minimum = min(corrections)
    assert min(principals) >= minimum
    assert minimum-x_weight < 2 and minimum-y_weight < 2
    assert minimum-min(x_weight,y_weight) <= 2
    assert minimum >= 2
    global_examples += 1
    principal_ties += min(principals) == minimum
    for dx,dy in ((1,1),(1,4),(3,2),(5,1)):
        tau_x, tau_y = x_weight+dx, y_weight+dy
        corrections = [1+tau_x,1+tau_y]
        principals = [2*tau_x,2*tau_y]
        minimum = min(corrections+principals)
        assert min(corrections) == minimum < min(principals)
        assert max(minimum-tau_x,minimum-tau_y) == 1
        assert minimum > 2
        translation_examples += 1
print(json.dumps({"integral_base":"Z[u]/(u^2-2), completed at u in theorem",
                  "checked_hopf_identities":["relation","associativity","commutativity","unit","antipode","ordinary first precision"],
                  "global_weight_pairs":global_examples,
                  "principal_ties":principal_ties,
                  "translation_cutoffs":translation_examples},indent=2))
