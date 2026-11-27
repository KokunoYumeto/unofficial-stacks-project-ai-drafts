#!/usr/bin/env python3
"""Finite arithmetic support for the printed 07KQ(4) counterexample.
The proof is in reviews/additional_errata_review.md; this is not a formal
verification of the theory of cosimplicial normalization.
"""
import itertools,json
# The normalized cochain complex of the constant F_2 cosimplicial module
# has one dimension in degree zero and zero dimensions elsewhere.
normalized_dimensions={-1:0,0:1,1:0}
# Every degree -1 homotopy component touching degree zero has a zero
# source or target. There is exactly one choice and its boundary is zero.
possible_degree_zero_homotopy_boundaries=[0]
phi_h0=0
psi_h0=1
difference=(psi_h0-phi_h0)%2
# Independent finite necessary constraints from the two cofaces [0]->[1].
# Variables are h_(0,0), h_(0,1), h_(1,00), h_(1,01), h_(1,11).
valid=[]
for h00,h01,h100,h101,h111 in itertools.product(range(2),repeat=5):
    if h100==h00 and h101==h00 and h101==h01 and h111==h01:
        valid.append([h00,h01,h100,h101,h111])
endpoint_pairs=sorted({tuple(v[:2]) for v in valid})
assert difference not in possible_degree_zero_homotopy_boundaries
assert (0,1) not in endpoint_pairs
assert endpoint_pairs==[(0,0),(1,1)]
result={
 'statement_id':'ERRATA:07KQ:item-completion',
 'coefficient_ring':'F_2',
 'cosimplicial_ring':'constant F_2',
 'source_and_target_modules':'constant F_2',
 'cosimplicial_ideal':'0',
 'completion':'identity because every quotient by 0^n is F_2',
 'normalized_complex_dimensions':normalized_dimensions,
 'phi_on_H0':phi_h0,
 'psi_on_H0':psi_h0,
 'difference_on_H0':difference,
 'possible_homotopy_boundaries_on_degree_zero':possible_degree_zero_homotopy_boundaries,
 'number_of_degree_0_1_coface_assignments_examined':32,
 'valid_degree_0_1_assignments':valid,
 'possible_homotopy_endpoint_pairs':endpoint_pairs,
 'conclusion':'0 and identity are not homotopic; completion at the zero ideal does not change them. The printed unconditional item (4) is false.',
 'scope':'Finite arithmetic certificate supporting the accompanying general textual proof; not formal verification of normalization.'}
print(json.dumps(result,indent=2,sort_keys=True))
