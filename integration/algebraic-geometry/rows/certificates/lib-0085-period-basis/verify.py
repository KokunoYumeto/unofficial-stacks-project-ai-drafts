"""Exact binomial-coefficient and trace checks in the real degree-seven field of conductor 29."""
import json
from math import comb
from pathlib import Path

p = 29
weights = [-8, -4, -2, -5, -2, -4, -4]
subgroup = sorted({pow(2, 7*j, p) for j in range(4)})
cosets = [sorted({pow(2, i, p)*h % p for h in subgroup}) for i in range(7)]
assert sorted(x for coset in cosets for x in coset) == list(range(1,29))
polynomial = {k: weights[i] for i, coset in enumerate(cosets) for k in coset}
expansion = [sum(c*comb(k,d) for k,c in polynomial.items() if k>=d) % p for d in range(p)]
expected = [0]*16+[x % p for x in (1,-8,-13,2,7,-14,14,-5,-12,6,-4,4,-8)]
assert expansion == expected
trace_pairs = []
for j in range(7):
    exponents = [0]*p
    for i in range(7):
        for x in cosets[i]:
            for y in cosets[(i+j)%7]:
                exponents[(x+y)%p] += 1
    assert len(set(exponents[1:]))==1
    trace_pairs.append(exponents[0]-exponents[1])
assert trace_pairs == [25]+[-4]*6
correlations = [sum(a*weights[(i+j)%7] for i,a in enumerate(weights)) for j in range(7)]
gram_numerators = [p*z-4*sum(weights)**2 for z in correlations]
assert gram_numerators == [p*p]+[0]*6
assert sum(weights)==-p
result = dict(conductor=p,subgroup=subgroup,cosets=cosets,expansion_mod_29=expansion,period_gram_first_row=trace_pairs,integer_cyclic_correlations=correlations,conjugate_trace_gram_numerators=gram_numerators,denominator=p*p,valuation_in_cyclotomic_field=16,valuation_in_septic_field=4,valuation_of_scaled_basis_vector=-3)
print(json.dumps(result,indent=2))
