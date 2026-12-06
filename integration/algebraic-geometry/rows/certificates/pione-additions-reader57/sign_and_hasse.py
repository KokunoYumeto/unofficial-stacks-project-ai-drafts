"""Compute the signed triple counts and exact Cartier coefficient in the family."""
from pathlib import Path
from collections import Counter
from itertools import product
from math import factorial
import json,runpy
p=Path(__file__).resolve().parent
cc=runpy.run_path(str(p.parent/'0848-peripheral/recheck.py'))
S=cc['special_linear'](5);mul=lambda a,b:cc['multiply'](5,a,b);neg=lambda a:cc['minus'](5,a)
A,B=(0,1,4,1),(0,1,4,3);C=cc['inverse'](5,mul(A,B));I=cc['one']
counts=Counter(mul(mul(a,b),c) for a,b,c in product(*(cc['cls'](5,S,h)for h in (A,B,C))))
assert (counts[I],counts[neg(I)])==(60,0)
hasse={}
for q in (5,11,17,23,29,41,47,53,59,71,83,89,101):
    m=(q-1)//2;k=(q-5)//6
    terms={j:factorial(m)//(factorial(i)*factorial(j)*factorial(m-i-j))%q for i in range(m+1)for j in range(m+1-i)if 3*i+j==q-1}
    expected=factorial(3*k+2)//(factorial(2*k+1)*factorial(k))%q
    assert not terms.get(0) and terms[1]==expected!=0
    hasse[q]=terms[1]
out={'SL2_F5_order':len(S),'product_1':counts[I],'product_minus_1':counts[neg(I)],'Hasse_linear_coefficients':hasse}
print(json.dumps(out,indent=2))
