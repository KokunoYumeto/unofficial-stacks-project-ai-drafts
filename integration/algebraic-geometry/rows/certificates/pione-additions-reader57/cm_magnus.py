"""Replay signed matrices, a Jacobi sum, and the integral quaternion-word obstruction."""
from collections import Counter
from pathlib import Path
from itertools import product
import sympy as sp
import json
p=Path(__file__).resolve().parents[3]/'base/rows/certificates'
def read(key):return json.loads((p/('pione-'+key+'.json')).read_text())
magnus=read('three-magnus-minors')
dets={k:int(sp.Matrix(m).det()) for k,m in magnus['matrices'].items()}
assert dets==magnus['determinants']
braid=read('three-dimensional-braid-image')
a,b,c=map(sp.Matrix,braid['generator_matrices'])
assert a*b*a==b*a*b and b*c*b==c*b*c and a*c==c*a
X=(a*b)**3;Y=(b*c)**3;assert (X*Y-Y*X).tolist()==braid['XY_minus_YX']
l={pow(2,j,227):j for j in range(226)}
cc=Counter((l[x]+l[(1-x)%227])%113 for x in range(2,227))
jc=[cc[z]for z in range(113)]
corr=[sum(a*jc[(j+k)%113] for j,a in enumerate(jc)) for k in range(113)]
assert jc==read('jacobi-113')['coefficient_counts'] and corr==[673]+[446]*112
def inverse(w):return w.swapcase()[::-1]
def substitute(w,images):
    return ''.join(images[x] if x.islower()else inverse(images[x.lower()])for x in w)
word='aaababbb';d=word+inverse(substitute(word,{'a':'A','b':'B'}))
alpha={'a':'Ab','b':'A'}
w=d+substitute(d,alpha)+substitute(substitute(d,alpha),alpha)
def multiply(A,B):
    terms=Counter(x+y for x,y in product(A,B)if len(x)+len(y)<=6)
    return {t for t,n in terms.items() if n%2}
v={''}
for x in w:
    u=x.upper()
    v=multiply(v,{'',u} if x.islower()else {u*j for j in range(7)})
positive=sorted(v-{''})
assert positive==read('quaternion-norm')['first_nonzero_terms']
print(json.dumps({'Magnus_units':dets,'commutator_minor':int((X*Y-Y*X)[1,1]),'Jacobi_autocorrelations':sorted(set(corr)),'quaternion_norm_leading_terms':positive},indent=2))
