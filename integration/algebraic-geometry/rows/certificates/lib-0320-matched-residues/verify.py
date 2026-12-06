"""An exact finite check of the occupied residue and multiplicity assertions."""
from itertools import product
from math import comb
import json

def validate(coefficients, p, kappa, weights, n):
    h = len(coefficients)-1
    residues = [sum(coefficients[j] * pow(kappa, j-r, p)
                    for j in range(r,h+1,p)) % p for r in range(p)]
    derivatives = [sum(value * (comb(j,k) % p) * pow(kappa,j-k,p)
                       for j,value in enumerate(coefficients) if j>=k) % p
                   for k in range(p)]
    assert (not any(residues)) == (not any(derivatives))
    if any(residues):
        return False
    b,w=weights
    for r in range(p):
        active=[j for j in range(r,h+1,p) if coefficients[j] % p]
        assert not active or len(active)>=2
        if h==2*p-1 and active:
            assert active==[r,r+p]
            assert (coefficients[r]+pow(kappa,p,p)*coefficients[r+p])%p==0
            slope=p**(2*n)-1
            C=slope*h*b+17
            raw=lambda j:C-slope*((h-j)*b+j*w)
            assert raw(r+p)-raw(r)==slope*p*(b-w)
    return True

def main():
    p=5;h=2*p-1;tot=0
    for kappa in range(1,p):
        for quotient in product(range(p),repeat=h-p+1):
            coeff=[0]*(h+1)
            for j,x in enumerate(quotient):
                coeff[j]-=pow(kappa,p,p)*x
                coeff[j+p]+=x
            assert validate(coeff,p,kappa,(17,13),3)
            tot+=1
    negatives=0
    for p in (5,7,11):
        for h in (2*p-1,3*p-2,p*p-p+1):
            for kappa in range(1,p):
                for j in range(h+1):
                    c=[0]*(h+1);c[j]=1
                    assert not validate(c,p,kappa,(31,23),2)
                    negatives+=1
    print(json.dumps(dict(exhaustive_minimal_degree_polynomials_and_roots=tot,
                    single_term_nonmultiples=negatives),sort_keys=True))

if __name__=="__main__":
    main()
