"""Exact replay of seven original Selmer workbench tables. Accepts a workbench directory or recovered archive."""
import argparse
import csv
import hashlib
import io
import json
import re
from collections import Counter
from fractions import Fraction as Q
from math import ceil, floor, gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile

from cypari import pari
from sympy import integer_nthroot
from height_box import factor


class Tables:
    def __init__(self, source):
        self.root = source
        self.archive = ZipFile(source) if source.is_file() else None
        self.digests = {}

    def read(self, name):
        if self.archive:
            hits = [p for p in self.archive.namelist() if p.rsplit('/', 1)[-1] == name]
            assert len(hits) == 1, hits
            content = self.archive.read(hits[0])
        else:
            (path,) = self.root.rglob(name)
            content = path.read_bytes()
        self.digests[name] = hashlib.sha256(content).hexdigest()
        return list(csv.DictReader(io.StringIO(content.decode()), delimiter='\t' if name.endswith('.tsv') else ','))


def cube(x):
    return all(integer_nthroot(n, 3)[1] for n in (abs(x.numerator), x.denominator))


def degree_three(value):
    return [pari(str(Q(v))) for v in value.split(',')]


def evaluate(coefficients, x):
    result = 0
    for coefficient in reversed(coefficients):
        result = result*x + coefficient
    return result


def interval(s):
    mid, rad = map(Q, re.fullmatch(r'\[(\S+) \+/- (\S+)\]', s).groups())
    assert mid > rad >= 0
    return mid-rad, mid+rad


def main(source):
    data = Tables(source)
    result = {}
    direct = data.read('cubic62_explicit_inputs.tsv')
    companions = data.read('companion62_explicit_inputs.tsv')
    combinations = Counter()
    x = pari('x')
    for side, rows in [('A', direct), ('C', companions)]:
        keys = {(r['D'], int(r['direction'])) for r in rows}
        assert len(keys) == len(rows) == 248
        assert all((d, i) in keys for d, _ in keys for i in range(1, 5))
        for r in rows:
            kind, D = r['kind'], int(r['D'])
            combinations[side+' '+kind] += 1
            if kind == 'direct_norm':
                alpha, X, t, z, u, v = [Q(r[k]) for k in ('alpha','X','t','z','u','v')]
                assert not cube(alpha) and z and t**3+8*D
                assert X**3-alpha*t**3-alpha**2*z**3-3*alpha*X*t*z == 8*alpha*D
                assert (u,v) == (z*X,alpha*z**3)
                assert v**2+3*t*u*v+(t**3+8*D)*v == u**3
            elif kind == 'reverse':
                u,v = Q(r['u']),Q(r['v'])
                assert v**2 == u**3+16*D**4
            elif kind == 'cyclic_norm':
                coeff = degree_three(r['field_coefficients'])
                f = evaluate(coeff,x)
                assert pari.polisirreducible(f)
                a0 = pari.Mod(x,f)
                sigma = degree_three(r['sigma_coefficients'])
                a1 = evaluate(sigma,a0)
                a2 = evaluate(sigma,a1)
                assert evaluate(coeff,a1)==0
                assert a0 != a1 and evaluate(sigma,a2)==a0
                b = degree_three(r['beta_coefficients'])
                beta, sbeta = evaluate(b,a0),evaluate(b,a1)
                t,u,v = [pari(str(Q(r[k]))) for k in ('t','u','v')]
                assert pari.norm(beta)==-8*D and pari.trace(beta)==3*t
                h=3*t-2*beta-sbeta
                assert pari.trace(h**2)==6*u and pari.norm(h)==2*v
                a3=t**3+8*D
                assert a3 and 4*v**2==4*u**3-27*(a3-t*u)**2
                assert all(6*D%int(p)==0 for p in pari.factor(abs(pari.nfdisc(f)))[0])
    result['visibility_table_classes'] = dict(combinations)
    indices = data.read('cubic_rank1_marked_exact_indices.csv')
    marks,images,exceptions,Dindex=Counter(),Counter(),set(),{}
    for r in indices:
        a,b,D = map(int,(r['a'],r['b'],r['D']))
        m,n = int(r['Eprime_marked_index']),int(r['C_marked_index'])
        assert b>0 and gcd(a,b)==1 and max(abs(a),b)<=200
        assert D == prod(p**(v%3) for p,v in (factor(abs(a))+factor(b)+factor(abs(a-b))).items())
        z=Q(a,b)
        assert z==Q(r['lambda']) and n==m*(3 if any(map(cube,(z,z-1,z/(z-1)))) else 1)
        marks[m]+=1; images[n]+=1
        if m!=1: exceptions.add(z)
        assert Dindex.setdefault(D,n//m)==n//m
    expected=set()
    for z in map(Q,('-125/3','-27/5','-128/7','-125/64')):
        expected.update((z,1-z,1/z,1/(1-z),z/(z-1),(z-1)/z))
    assert exceptions==expected
    result['cubic_marked_indices']={'count':len(indices),'models':len(Dindex),'P':dict(marks),'phiP':dict(images),'phi_indices':dict(Counter(Dindex.values()))}
    hist=Counter()
    for r in data.read('rank0_395_full_sha_table.tsv'):
        l,h = interval(r['L1_rigorous'])
        lo,hi = interval(r['Omega_rigorous'])
        scale=Q(int(r['torsion_order'])**2,int(r['Tamagawa_product']))
        n=int(r['full_Sha_order_exact'])
        assert isqrt(n)**2==n and ceil(l*scale/hi)==floor(h*scale/lo)==n
        hist[r['family'],isqrt(n)]+=1
    result['rank_zero_unique_BSD_square_roots']={f'{k[0]} {k[1]}':v for k,v in sorted(hist.items())}
    for name,points,rank in [('quartic_rank2_analytic_table.tsv','basis_exact','algebraic_rank'),('quartic_even_sign_bases.tsv','basis_exact_rational_points','rank')]:
        rows=data.read(name); counts=Counter();points_checked=0
        for r in rows:
            D,n=int(r['D']),int(r[rank]);basis=json.loads(r[points]);assert len(basis)==n
            for pair in basis:
                a,b=map(Q,pair);assert b*b==a**3-D*a
                points_checked+=1
            counts[n]+=1
            if 'L_second_derivative_over_2_rigorous_interval' in r:
                assert interval(r['L_second_derivative_over_2_rigorous_interval'])[0]>0
        result[name]={'ranks':dict(counts),'points_checked':points_checked}
    aux=data.read('cubic62_heegner_auxiliaries.tsv')
    assert {r['D'] for r in aux}=={r['D'] for r in companions}
    for r in aux:
        d,q,N=int(r['d']),int(r['q']),int(r['N'])
        assert d==-q and q%4==3 and pari.isprime(q) and gcd(N,q)==1
        assert all(pari.kronecker(d,p)==1 for p in pari.factor(N)[0])
    result['split_Heegner_auxiliaries']=len(aux)
    result['original_sha256']=data.digests
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    main(parser.parse_args().source)
