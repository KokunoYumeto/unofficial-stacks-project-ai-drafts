"""Verify the small exact tripod and Fermat computations used in the integral arguments."""
from math import comb,prod,factorial
from itertools import product
import json
B=[1];p=37
for n in range(1,35):
    s=sum(comb(n+1,j)*B[j] for j in range(n))
    B.append((-s*pow(n+1,-1,p))%p)
irregular=[j for j in range(2,35,2) if B[j]==0]
a=prod(pow((pow(16,j,149)-pow(16,-j,149))%149,j**4,149) for j in range(1,19))%149
assert irregular==[32] and a==48 and pow(a,4,149)==142
def v2(a):
    return (a&-a).bit_length()-1
vals=[]
for i in range(29):
    n=prod(5**(2*i+3)-5**(2*j+3) for j in range(i))
    v=v2(n);assert v==3*i+v2(factorial(i));vals.append(v)
assert (-174*pow(190,-1,691))%691==50
fermat={r:sorted({sum(z)%20 for z in product([1,3,7,9],repeat=r)}) for r in (1,2,3)}
assert all(0 not in s for s in fermat.values()) and (1+1+9+9)%20==0
print(json.dumps({'irregular_even_indices_at_37':irregular,'power_product_mod_149':a,'fourth_power':pow(a,4,149),'bracket_ratio_mod_691':50,'Newton_coefficient_2_adic_valuations':vals,'quintic_tensor_weights_at_q11':fermat},indent=2))
