"""Check the whole actual-vector abelian presentation, including its torsion."""
from itertools import product
from math import gcd
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def invariants(n):
    vectors = [v for v in product(range(n), repeat=2) if gcd(n,*v)==1]
    lookup = {v:i for i,v in enumerate(vectors)}
    relations = []
    for ia,(a,b) in enumerate(vectors):
        row = [0]*len(vectors)
        row[ia] += 1
        row[lookup[-a%n,-b%n]] += 1
        relations.append(row)
        for ib in range(ia+1,len(vectors)):
            c,d = vectors[ib]
            if gcd(n,a*d-b*c) != 1:
                continue
            row = [0]*len(vectors)
            row[ia] = row[ib] = -1
            row[lookup[(a+c)%n,(b+d)%n]] += 1
            relations.append(row)
    diag = smith_normal_form(Matrix(relations),domain=ZZ).diagonal()
    entries = [abs(int(z)) for z in diag if abs(z)!=1]
    assert len(diag)==len(vectors) and entries==[n,n]
    return len(vectors),len(relations),entries

if __name__ == '__main__':
    for modulus in range(2,7):
        print(modulus, invariants(modulus))
