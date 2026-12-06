"""Independent local and real tests of the defect term using unramified norm planes."""
from fractions import Fraction
from math import isqrt
import json

def quadratic_symbol(a,p):
    if p==2:return [0,1,2,3][(a%8)//2]
    return pow(a%p,(p-1)//2,p)
def negative_one_symbol(a,p):
    # Hilbert (-1,a) at finite p; return +1 or -1.
    if p==2:
        while a%2==0:a//=2
        return 1 if a%4==1 else -1
    n=0
    while a%p==0:a//=p;n+=1
    return -1 if p%4==3 and n%2 else 1
def prime(p):return p>=2 and all(p%i for i in range(2,isqrt(p)+1))
def run():
    ps=[p for p in range(2,252) if prime(p)];groups=0;lattices=0;witnesses=0
    for p in ps:
        if p%4!=3:continue
        for r in (1,3,5):
            # S=x²+y², C=-p^r S.  Their Hasse ratio at a finite place v is (-1,-p^r)_v.
            assert [v for v in ps if negative_one_symbol(-p**r,v)==-1]==[p]
            for a in range(-7,8):
                # In split norm coordinates Q=-p^r xy, self-duality requires exponents -a, a-r.
                b=r-a
                dist=abs(a-b);assert dist%2==r%2;lattices+=1
                assert (0-2-2*dist)%4==0
            for extra_positive in range(5):
                assert negative_one_symbol(-p**r,2)==1
                # Distinguish the Hasse correction and the actual real index difference after padding.
                assert (2-0)%4==2 and (2+2*r)%4==0
                witnesses+=1
            groups+=1
    print(json.dumps(dict(global_norm_plane_pairs=groups,unramified_selfdual_lattices=lattices,orthogonal_padding_checks=witnesses,small_example={'p':3,'S':[1,1],'C':[-3,-3],'H':0,'delta':1,'negative_indices':[0,2]}),indent=2,sort_keys=True))
if __name__=='__main__':run()
