#!/usr/bin/env python3
"""Exact integral identification of the twelve-column relation configuration.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not separately exposed;
3 December 2026. Source-exposed definition-based check, not a separate
statement-only reconstruction. CC0 1.0. Requires only Python 3.

Run in an empty directory containing this file. Prints a JSON receipt.
The search starts with the twelve columns of [-A^t I_3] and enumerates
integral basis changes; the final identity and its false control are
checked independently of how the change of basis was found.
"""
from itertools import permutations, product, combinations
import json

B = [(1,1,0),(1,0,1),(0,1,1),(1,1,1),(1,1,2),(2,1,2),
     (2,2,2),(2,2,3),(3,3,3),(1,0,0),(0,1,0),(0,0,1)]
TARGET = [(1,0,0),(2,0,0),(3,0,0)]
TARGET += [(t,1,0) for t in (0,-1,-2)]
TARGET += [(t,0,1) for t in (0,-1)]
TARGET += [(t,1,1) for t in (0,-1,-2,-3)]

def det(M):
    a,b,c=M[0]; d,e,f=M[1]; g,h,i=M[2]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

def apply(M,v):
    return tuple(sum(x*y for x,y in zip(row,v)) for row in M)

def inverse(M):
    a,b,c=M[0]; d,e,f=M[1]; g,h,i=M[2]
    D=det(M)
    assert abs(D)==1
    return tuple(tuple(x//D for x in row) for row in
        ((e*i-f*h,c*h-b*i,b*f-c*e),
         (f*g-d*i,a*i-c*g,c*d-a*f),
         (d*h-e*g,b*g-a*h,a*e-b*d)))

def canon(v):
    first=next(x for x in v if x)
    return v if first>0 else tuple(-x for x in v)

def find_change():
    signed_target=set(map(canon,TARGET))
    for j,k in permutations([i for i in range(12) if i!=3],2):
        for signs in product((1,-1),repeat=3):
            columns=[tuple(s*x for x in B[i])
                     for s,i in zip(signs,(3,j,k))]
            M=tuple(zip(*columns))
            if abs(det(M))!=1:
                continue
            U=inverse(M)
            if set(canon(apply(U,b)) for b in B)==signed_target:
                return U
    raise AssertionError('No integral identification found')

def main():
    U=find_change()
    published_U=((1,2,-2),(0,-1,1),(-1,0,1))
    assert U==published_U
    order=[4,7,9,6,2,11,3,10,8,5,12,1]
    signs=[1,1,1,1,1,-1,1,-1,1,1,1,-1]
    image=[tuple(s*x for x in apply(U,B[j-1]))
           for j,s in zip(order,signs)]
    assert image==TARGET
    all_minors=[abs(det(tuple(zip(*(B[j] for j in subset)))))
                for subset in combinations(range(12),3)]
    assert max(all_minors)==3 and 1 in all_minors
    identity=((1,0,0),(0,1,0),(0,0,1))
    assert inverse(identity)==identity and det(identity)==1
    wrong_U=((1,2,-1),(0,-1,1),(-1,0,1))
    false_image=[tuple(s*x for x in apply(wrong_U,B[j-1]))
                 for j,s in zip(order,signs)]
    assert false_image!=TARGET
    print(json.dumps({
        'change_of_basis':U,'determinant':det(U),
        'signed_column_order':[s*j for s,j in zip(signs,order)],
        'result_columns':image,'ordered_identity':'PASS',
        'maximal_absolute_minor':max(all_minors),
        'unit_minor_present':True,'identity_known_case':'PASS',
        'altered_entry_false_control':'REJECTED',
        'status':'PASS'},indent=2))

if __name__=='__main__':
    main()
