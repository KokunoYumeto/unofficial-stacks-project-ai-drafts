"""Enumerate primitive columns, affine supports, norm solutions, and Farey indices."""
from math import gcd
import json
from pathlib import Path
from sympy import factorint, legendre_symbol

def psi_column(a, c, n):
    return a*c % n, -a*a % n, c*c % n

def count_level(n):
    factors = factorint(n)
    roots = [a for a in range(n) if a*a % n == 1]
    norm = sum((r*r+3*s*s) % n == 1 for r in range(n) for s in range(n))
    predicted = 1
    for prime, exponent in factors.items():
        predicted *= 2*3**exponent if prime == 3 else prime**(exponent-1)*(prime-int(legendre_symbol(-3, prime)))
    assert norm == predicted
    primitive = [(a,c) for a in range(n) for c in range(n) if gcd(gcd(a,c),n) == 1]
    points = {psi_column(a,c,n) for a,c in primitive}
    assert len(points)*len(roots) == len(primitive)
    line = {(x,y,z) for x,y,z in points if x == 0 and (z-y) % n == 1}
    plane = {(x,y,z) for x,y,z in points if (-x-y+z) % n == 1}
    assert len(line) == len(roots)
    assert len(plane)*len(roots) == norm
    assert {z for _,_,z in line} == {e for e in range(n) if e*e % n == e}
    assert len(plane)%3==0 and len(line)%2==0
    assert (len(plane)==3) == (n in (3,5,7))
    assert (len(line)==2) == (len(factors)==1)
    return {'N':n,'primitive_columns':len(primitive),'vertices':len(points),'line_vertices':len(line),'plane_vertices':len(plane),'norm_solutions':norm}
def sl(n):
    return n*sum(gcd(gcd(a,c),n)==1 for a in range(n) for c in range(n))
def main():
    odd = [count_level(n) for n in range(3,102,2)]
    orders = {n:sl(n) for n in range(3,73)}
    pairs = {}
    for n, order in orders.items():
        for m in orders:
            if m >= n or n % m:
                continue
            degree = (n//m)**3
            for p in factorint(n):
                if m%p:
                    degree = degree//(p*p)*(p*p-1)
            assert orders[m]*degree==order
            pairs[f'{n}/{m}']=degree
    assert pairs['15/3']==120 and pairs['8/4']==8
    out = {'odd_levels':odd, 'farey_cover_degrees':pairs}
    print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__':
    main()
