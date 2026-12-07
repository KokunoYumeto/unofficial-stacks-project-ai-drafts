"""Check local inputs for the full character computation; requires its companion check.py."""
import json
from fractions import Fraction
from affine153_character import test,affine_test,residue_thirds,TARGETS
from check import charpoly,tensor_mult,divpol,times_three,pell,fp,triples

def quotient_norm(f,u):
    n=len(f)-1;b=[[int(i==j) for i in range(n)] for j in range(n)]
    m=list(map(list,zip(*(tensor_mult(x,u+[0]*(n-len(u)),f) for x in b))))
    return (-1)**n*charpoly(m)[-1]

def vp(z,p):
    a=0
    while z%p==0:z//=p;a+=1
    return a,z

def check():
    data={}
    for s,y in TARGETS:
        u=[-70,1] if s==-608 else [-1156,0,0,1]
        n=quotient_norm(divpol(s),u)
        order,_=vp(n,17);assert order%3==1
        data[str(s)]=dict(p=17,norm_element=u,valuation=order)
    f=divpol(-608);n=quotient_norm(f,[-162,0,0,1]);assert vp(n,3)[0]==44
    g=[-9480,-63756,17172,339323,-89181,6321,-36,-39,0,1]
    den=96467861266529275
    u=[5*1843081206352678738128,80681280451074558235248,144986791479679562846676,
       -5*8417804119845143120924,3078492589389212008108,-27068363030354043136,-18954623802062220596,
       244179471840478208,489176675026696972]
    b=[[int(i==j) for i in range(9)] for j in range(9)]
    m=list(map(list,zip(*(tensor_mult(v,u,g) for v in b))))
    assert charpoly(m)==[v*den**j for j,v in enumerate(reversed(divpol(93024)))]
    norm=quotient_norm(g,[-7,1]);v,red=vp(norm,3)
    assert norm==-12886977 and (v,red%9)==(1,5)
    # Verify fast third tests independently against the complete groups at small good odd primes.
    primes=[p for p in range(5,200) if p not in (17,19) and all(p%j for j in range(2,int(p**0.5)+1))]
    for p in primes:
        tripleimage={times_three(P,p) for P in pell(p)}
        assert residue_thirds(p)==[fp(Q,p) in tripleimage for Q in TARGETS]
    cases=[(1,1),(Fraction(97,43),Fraction(7,43)),(Fraction(97,43)**2,Fraction(7,43)**2),
           (Fraction(97,43)**3,Fraction(7,43)**3),(2,1),(2**3,1),(1,2),(3,1)]
    for U,V,W in triples:cases.append((Fraction(U,W),Fraction(V,W)))
    answers=[test(*pair) for pair in cases]
    assert [(q['locally_soluble'],q['global_obstruction']) for q in answers[:4]]==[(True,0),(True,1),(True,2),(True,0)]
    assert not answers[4]['locally_soluble'] and answers[5]['in_full_affine_image']
    assert all(a['in_full_affine_image'] for a in answers[-2:])
    assert affine_test(Fraction(139638969,79507),Fraction(-52136,79507))['global_obstruction']==1
    assert not affine_test(1,1)['first_cube_conditions']
    return dict(bad_17=data,K0_at_3={'valuation':44,'norm':n},Kinf_at_3={'polynomial':g,'numerator':u,'denominator':den,'norm_z_minus_7':norm,'valuation':v,'unit_mod9':red%9},
                small_prime_crosschecks=primes,examples=answers)
if __name__=='__main__':print(json.dumps(check(),indent=2))
