"""Independent finite checks supporting the November CM163 proofs (no BSD inference)."""
from collections import Counter
from pathlib import Path
from math import prod
import json
import sympy as s
def half_sum():
    p=163; qs=(7,11,19,127); f=prod(qs); m=p*f
    # Group a by its residue b modulo f; the half interval cuts a single suffix
    # out of the p values b+jf. Precompute its two possible weighted sums.
    chi=[set(pow(x,2,q) for x in range(1,q)) for q in qs]
    suf={}
    for b0 in range(p):
        for lo in (81,82):
            xx=[(b0+j*f)%p for j in range(lo,p)]
            suf[b0,lo]=(sum(pow(x,121,p) for x in xx),sum(x!=0 for x in xx))
    tot=n=0
    for b in range(1,f+1):
        if any(b%q==0 for q in qs):continue
        sg=prod(1 if b%q in v else -1 for q,v in zip(qs,chi))
        j=(m//2-b)//f+1
        w,ct=suf[b%p,j]
        tot+=sg*w;n+=ct
    assert tot%p==109
    return dict(modulus=m,terms=n,integer_sum=tot,residue=tot%p)
def cartans():
    out=[]
    for p,q in [(7,47),(11,41),(19,41),(127,43)]:
        A=-2174420;B=1234136692
        ys=Counter((y*y+y)%q for y in range(q))
        pts=1+sum(ys[(x**3+A*x+B)%q] for x in range(q)); tr=q+1-pts
        assert pow((tr*tr-4*q)%p,(p-1)//2,p)==p-1
        # Literal orbit of the scalar 1 under the companion matrix of Frobenius.
        v=(1,0); order=0
        while True:
            v=(-q*v[1]%p,(v[0]+tr*v[1])%p);order+=1
            if v==(1,0):break
            assert order<p*p
        assert order==p*p-1
        out.append(dict(p=p,q=q,curve_points=pts,trace=tr,cartan_order=order))
    return out
def norm_cubes():
    a=s.Symbol('a'); mod=s.Poly(a**4-21*a*a-12,a)
    Z=265695430*a**3+1232603834*a**2+147897596*a+686163093
    A1=(4430012-1887012*a-206691*a**2+85485*a**3)/4
    B1=(49212+2652*a-2283*a**2-123*a**3)/4
    A2=(360470-753519*a-35925*a**2+30814*a**3)/2
    B2=(5736-5669*a-266*a**2+263*a**3)/2
    X=[A1,A2];Y=[B1,B2]
    # Extract the printed cube roots from the checked statement without importing witness files.
    file=Path(__file__).with_name('data.json')
    roots=json.loads(file.read_text())['pair_roots']; answers=[]
    for x,y,cs in zip(X,Y,roots):
        root=sum(s.Rational(v)*a**j for j,v in enumerate(cs))
        reduced=s.rem(s.Poly(x*x-Z*y*y-root**3,a),mod)
        assert reduced.is_zero
        answers.append(True)
    return answers
if __name__=='__main__':print(json.dumps(dict(stickelberger=half_sum(),residual=cartans(),two_pair_norms=norm_cubes()),indent=2))
