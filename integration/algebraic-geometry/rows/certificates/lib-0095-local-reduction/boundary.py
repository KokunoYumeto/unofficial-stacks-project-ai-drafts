"""Finite stabilizer restrictions in the degree-162 common splitting group at lambda=153."""
from itertools import product
import json

group=list(product(range(3),range(3),range(3),range(3),range(2)))
vectors=list(product(range(3),repeat=2))
indices=(-1,0,1)

def mul(g,h):
    a,b,z,c,e=g; A,B,Z,C,E=h; sign=(-1)**e
    return ((a+sign*A)%3,(b+sign*B)%3,(z+Z+2*sign*(a*B-b*A))%3,(c+C)%3,(e+E)%2)

def act(g,s,w):
    a,b,z,c,e=g;X,Y=w;sign=(-1)**e
    return ((z+2*a*b+X+a*sign*Y+s*(a*a+c))%3,(b+sign*Y-s*a)%3)

def main():
    fixed={g:[sum(act(g,s,w)==w for w in vectors) for s in indices] for g in group}
    for g in group:
        for h in group:
            gh=mul(g,h)
            for s in indices:
                for w in [(0,0),(1,0),(0,1)]:
                    assert act(gh,s,w)==act(g,s,act(h,s,w))
        for idx,s in enumerate(indices):
            assert (act(g,s,(0,0))==(0,0)) == (g[1]==(s*g[0])%3 and g[2]==(-s*g[3])%3)
        if g[-1]==0 and any(g):
            assert sum(count>0 for count in fixed[g])<=1
    eig=[]
    for line,coeff in [((1,0),(-1,1,1,1)),((1,1),(1,-1,0,0)),((1,-1),(0,0,-1,-1)),((0,1),(0,0,-1,-1))]:
        A,B=line; cases=0;size=0
        for g in group:
            a,b,z,c,e=g
            if (a*B-b*A)%3:continue
            size+=1
            x=(z*coeff[0]+c*coeff[1])%3;y=(z*coeff[2]+c*coeff[3])%3
            for i,(char,goal) in enumerate(zip((x,-x-y,y),(0,c,0))):
                if fixed[g][i]:
                    assert (char-goal)%3==0
                    cases+=1
        assert size==54
        eig.append([A,B,size,cases])
    tau=(0,0,0,0,1)
    assert fixed[tau]==[3,3,3]
    print(json.dumps({'order':len(group),'action_products_checked':len(group)**2,'stabilizers':[sum(act(g,s,(0,0))==(0,0) for g in group) for s in indices],'tau_fixed_counts':fixed[tau],'line_restrictions':[list(v) for v in eig],'nonidentity_3_sylow_elements_checked':80},indent=2))

if __name__=='__main__': main()
