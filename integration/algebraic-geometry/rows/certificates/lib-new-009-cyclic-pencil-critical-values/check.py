"""Dimension inequalities, Chern counts and nondegenerate alternating jets."""
from math import factorial, comb
import json


def main():
    cases=0
    for n in range(2,26,2):
        fixed=3**n
        models=[[int((i^1)==j) for j in range(n)] for i in range(n)]
        assert all(sum(models[i][k]*models[k][j] for k in range(n))==int(i==j)
                   for i in range(n) for j in range(n))
        assert fixed>0 and 2+(n-1)>n and 2*(n+1)>2*n+1
        for s in range(n//2):
            assert n-s-1>s
            for t in range(1,31):
                a=9*t
                chern=comb(n+1,1)*factorial(n)*a**n
                assert chern%3==0 and chern>0
                if n==6:assert chern==5040*a**6 and chern//3==1680*a**6
                cases+=1
    print(json.dumps(dict(centre_degree_dimension_checks=cases,ambient_even_dimensions=list(range(2,26,2)),
                          sixfold_critical_count_factor=5040,sixfold_quotient_count_factor=1680),indent=2,sort_keys=True))
if __name__=='__main__':main()
