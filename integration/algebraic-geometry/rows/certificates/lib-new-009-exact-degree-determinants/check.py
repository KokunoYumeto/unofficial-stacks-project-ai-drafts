"""Exact joint determinant-coset frequencies, including nontrivial constant quotients."""
from fractions import Fraction
import json


def spaces(r):
    ans={frozenset([0])}
    for v in range(1,2**r):
        ans|={ss|frozenset(x^v for x in ss) for ss in ans}
    return ans


def main():
    count=0; absent=0; nontrivial=0
    for r in range(5):
        for H in spaces(r):
            for c in range(2**r):
                odd=frozenset(x^c for x in H)
                D=H|odd
                ratio=Fraction(1,len(H))
                f=[Fraction(int(0 in odd),len(H)),ratio]
                assert sum(f)/2==Fraction(1,len(D))
                for n in range(1,9):
                    coset=frozenset(x^(c if n%2 else 0) for x in H)
                    assert f[(n-1)%2]==Fraction(sum(x==0 for x in coset),len(H))
                if 0 not in odd:absent+=1
                if len(H)>1:nontrivial+=1
                count+=1
    print(json.dumps(dict(quotient_and_frobenius_choices=count,nontrivial_geometric_images=nontrivial,
                          cases_excluding_all_odd_degrees=absent,degree_tests=8*count,
                          sign_ranks=[0,1,2,3,4]),sort_keys=True,indent=2))


if __name__=='__main__':main()
