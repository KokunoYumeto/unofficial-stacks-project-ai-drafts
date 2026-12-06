"""Compute the squared Fischer norms of literal minor polynomials and compare exact branching ratios."""
import itertools
import json
from collections import defaultdict
from fractions import Fraction
from math import factorial,prod
from pathlib import Path

def minor(N,row_list):
    size=len(row_list)
    terms={}
    for perm in itertools.permutations(range(size)):
        monomial=tuple(sorted(i*N+j for i,j in zip(row_list,perm)))
        inversions=sum(perm[i]>perm[j] for i in range(size) for j in range(i+1,size))
        terms[monomial]=(-1)**inversions
    return terms

def multiply(a,b):
    result=defaultdict(int)
    for m,c in a.items():
        for n,d in b.items():
            result[tuple(sorted(m+n))]+=c*d
    return {m:c for m,c in result.items() if c}

def norm(poly):
    return sum(c*c*prod(factorial(sum(1 for _ in letters)) for _,letters in itertools.groupby(m))for m,c in poly.items())

def polynomial(N,lam,mu):
    value={():1}
    for i in range(N-1):
        a=mu[i]-lam[i+1];b=lam[i]-mu[i]
        top=tuple(range(i+1));last=tuple(range(i))+(N-1,)
        for rows,power in ((top,a),(last,b)):
            factor=minor(N,rows)
            for _ in range(power):
                value=multiply(value,factor)
    return value

def formula(N,la,mu):
    result=Fraction(1)
    for i in range(N-1):
        for j in range(i,N-1):
            x=mu[i]-mu[j]+j-i
            a=mu[j]-la[j+1];b=la[i]-mu[i]
            result*=Fraction(factorial(x+b)*factorial(x+a),factorial(x)*factorial(x+a+b))
    return result

def run():
    records=[]
    for N in (2,3,4,5):
        for descending in itertools.combinations_with_replacement(range(4),N-1):
            la=tuple(reversed(descending))+(0,)
            if sum(la)>8 or N==5 and sum(la)>6:continue
            highest=norm(polynomial(N,la,la[:-1]))
            for mu in itertools.product(*(range(la[i+1],la[i]+1)for i in range(N-1))):
                squared=norm(polynomial(N,la,mu))
                value=Fraction(squared,highest)
                assert value==formula(N,la,mu),(la,mu,value)
                records.append({'rank':N,'lambda':la,'mu':mu,'norms':[squared,highest], 'kappa':str(value)})
    return {'method':'Literal prefix and last-row minors, integer coefficients, monomial Fischer weights, exact rational arithmetic. No interpolation or lowering-operator assumption.', 'count':len(records),'cases':records}
if __name__=='__main__':
    out=run();target=Path(__file__).with_name('verified.json');target.write_text(json.dumps(out,separators=(',',':'))+'\n');print(out['count'])
