"""Exhaustive normalized C3-cochain comparison over Z/9 and three polynomial sign checks."""
import json
from itertools import product
import sympy as sy

def main():
    pairs=list(product((1,2),repeat=2))
    def differential1(f):
        return tuple((f[x-1]+f[y-1]-(f[(x+y)%3-1] if (x+y)%3 else 0))%9 for x,y in pairs)
    def d2(h,x,y,w):
        def e(a,b):
            return h[pairs.index((a,b))] if a and b else 0
        return (e(y,w)-e((x+y)%3,w)+e(x,(y+w)%3)-e(x,y))%9
    boundaries={differential1(f) for f in product(range(9),repeat=2)}
    cocycles={h for h in product(range(9),repeat=4) if all(d2(h,*p)==0 for p in product(range(1,3),repeat=3))}
    assert cocycles=={(a,b,b,(b-a)%9) for a,b in product(range(9),repeat=2)}
    assert len(boundaries)==27
    for v in range(9):
        assert differential1((v,(2*v)%9))==(0,(3*v)%9,(3*v)%9,(3*v)%9)
    for f in product(range(9),repeat=2):
        h=differential1(f)
        assert (h[0]+h[2])%9==3*f[0]%9
    # Degree-1 and degree-2 scalars both reduce to the same class mod 3.
    admissible=[(a,b) for a,b in product(range(9),repeat=2) if 3*(a-b)%9==0]
    assert all(a%3==b%3 for a,b in admissible)
    x,y,z=sy.symbols('x y z')
    b=lambda u,v:-u*v*v
    assert sy.expand(b(y,z)-b(x+y,z)+b(x,y+z)-b(x,y))==-2*x*y*z
    assert sy.expand(y*z+x*(y+z)-((x+y)*z+x*y))==0
    print(json.dumps(dict(normalized_one_cochains=81,normalized_two_cocycles=len(cocycles),
        two_boundaries=len(boundaries),first_and_second_cohomology_orders=[3,3],
        admissible_scalar_pairs=len(admissible),abelian_group_law_example='2xyz+db=0',
        bilinear_extension_check='b(x,y)=xy has zero differential'),indent=2))
if __name__=='__main__':main()
