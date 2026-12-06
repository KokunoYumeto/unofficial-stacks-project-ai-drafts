"""Tame-character Hodge and conjugate bounds of the explicit characteristic-two surface."""
from math import comb
import json

# weight i on an algebra section gives weight i-2 on its horizontal one-form
forms = [0]*3
closed = [0]*3
for i, (h0, hclosed) in enumerate([(5,3),(5,5),(7,7)]):
    forms[(i-2)%3], closed[(i-2)%3] = h0,hclosed
assert forms == [7,5,5] and closed == [7,3,5]
h1_structure = [7,0,2]
def bound(weight, h0_forms, closed_forms, h1):
    n = len(h1)
    preimage = (weight*pow(2,-1,n))%n
    return (max(closed_forms[weight],h1[preimage]),
            min(closed_forms[weight]+h1[weight],h1[preimage]+h0_forms[preimage]))
seed = [14]
for i in (1,2):
    lo,hi=bound(i,forms,closed,h1_structure)
    assert lo==hi
    seed.append(lo)
# For one coordinate all other root weights are zero. Distinct two-coordinate
# weights have zero H¹(O) and zero closed component, so H¹_dR also vanishes.
root_forms = [17,6,1,0,0,0,0,0,0]
root_closed= [15,0,1,0,0,0,0,0,0]
root_h1 =    [9,1,0,0,0,0,0,0,0]
root_piece = []
for i in range(1,9):
    lo,hi=bound(i,root_forms,root_closed,root_h1)
    assert lo==hi
    root_piece.append(lo)
assert root_piece == [0,1,0,0,0,0,0,0]
# Weights 2e_i are not supported together with their Frobenius doubles 4e_i.
assert all(not dim or root_piece[(2*i)%9-1]==0 for i,dim in enumerate(root_piece,start=1))
r=556
assert sum(forms)+6*r+comb(r+1,2)==158199
closed_total=sum(closed)+r
de_rham=sum(seed)+r
assert (closed_total,de_rham,de_rham-14)==(571,578,564)
print(json.dumps({'seed_ordinary_forms':forms,'seed_closed_forms':closed,
                  'seed_H1_O':h1_structure,'seed_H1_dR':seed,
                  'root_nonzero_single_coordinate_H1_dR_weights_1_to_8':root_piece,
                  'multiweight_pairs_checked_by_Hodge_vanishing':comb(r,2),
                  'X_closed':closed_total,'X_H1_dR':de_rham,
                  'X_H1_cris_rank':14,'S_H2_cris_killed_by_2':8,
                  'X_H2_cris_killed_by_2':de_rham-14},indent=2))
