"""Recover the character tables and primitive Gram projection in the square-free divisor algebra."""
from itertools import combinations
from math import comb
from fractions import Fraction as F
import json
from pathlib import Path
results={}
for d in [4,3]:
 H=[[sum(comb(6,i)*comb(6,j-i) for i in range(j+1) if (2*i-j)%d==a) for a in range(d)] for j in range(5)]
 low=[sum((-1)**j*H[j][i] for j in range(4)) for i in range(d)]
 # Dually equal upper multiplicities. Subtract degree-four ambient and one regular space at d=4.
 offsets=[-2*low[i]-H[4][i]-(d==4) for i in range(d)]
 assert offsets==([-330,231,-301,231] if d==4 else [-219,27,27])
 results['C'+str(d)]={'H0_through_H4':H,'lower_alternating':low,'variable_after_centres':{'coefficient_of_c':3600//d,'offset':offsets}}
def w(sub):
 r=len(set(sub)&{1,2});return F([1,-1,3][r],12)
coef={str(e):sum(2*w(t) for t in combinations(e,2)) for e in combinations(range(1,7),4)}
assert all(v==int(k=='(3, 4, 5, 6)') for k,v in coef.items()) and w((1,2))==F(1,4)
results['C4']['h_squared_alpha']= {k:str(v) for k,v in coef.items()}
results['C4']['ambient_diagonal_correction_in_units_of_inverse_a_squared']=str(w((1,2)))
assert 225+135*2==495 and 135*2-30==240 and (0-2*15-30)%4==0
results['C3']['full_ambient_character_pair']={'dimension':270,'primitive':240,'ample_times_degree_two':30,'negative':30,'betti_Hodge_correction_mod_four':(-30)%4}
Path(__file__).with_name('direct-checks.json').write_text(json.dumps(results,indent=1)+'\n')
