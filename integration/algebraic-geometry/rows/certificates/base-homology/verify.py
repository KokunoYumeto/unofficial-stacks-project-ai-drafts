"""Integral identities and finite closures in six first-pass homology entries."""
from itertools import product, combinations
from collections import Counter
import json
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
def check():
    orders=[]
    for a,b,c,d in product(range(2),repeat=4):
        if a*d==b*c: continue
        D=S.Matrix([[b,-a],[d,-c]])
        for n in range(1,7):
            E=D**n
            if E[0,1]==E[1,0]==0 and E[0,0]==E[1,1]:
                orders.append(n); break
    assert Counter(orders)=={2:4,3:2}
    # The quaternion norm element spans a central summand and satisfies N²=8N.
    n=S.symbols('n')
    Q=S.Matrix([[1-8*n,21*n],[-3*n,8*n]])
    assert all(S.rem(x,n**2-8*n,n)==0 for x in Q*Q-Q)
    assert S.Matrix([[3,-8]])*Q==S.Matrix([[3,-n]])
    # Cyclic group ring computed as polynomials modulo g^23-1.
    g=S.symbols('g')
    omega=sum(g**k for k in (0,1,2,3,4,6,8,9,12,13,16,18))
    N=sum(g**k for k in range(23))
    assert S.rem(omega**2-omega+6-6*N,g**23-1,g)==0
    C=S.Matrix([[4+8*N,omega-1+N],[2*omega-46*N,-3-8*N]])
    assert all(S.rem(x,g**23-1,g)==0 for x in C*C-C)
    # Opposite composition is used on columns.
    t=(0,0,1)
    actors={(s,u) for s in product(range(3),repeat=3) for u in product(range(2),repeat=2)
            if all(t[s[i]]-t[s[0]]==(u[1]-u[0])*t[i] for i in range(3))}
    def mul(a,b):
        s,u=a;v,w=b
        return tuple(s[j] for j in v),tuple(w[j] for j in u)
    base={((i,i,i),(j,j)) for i in range(3) for j in range(2)}|{((0,1,2),(0,1))}
    for i in range(2):base.update({((i,i,2),(0,1)),((2,2,i),(1,0))})
    solutions=[];tests=0
    for k in range(3):
        for elements in combinations(sorted(actors-base),k):
            tests+=1;H=base|set(elements)
            if all(mul(a,b) in H for a,b in product(H,repeat=2)):solutions.append(elements)
    assert tests==92 and len(actors)==24
    expect=[(),(((1,0,2),(0,1)),)]
    for e in (0,1):expect.append(tuple(sorted([((0,0,1),(e,e)),((1,1,0),(1-e,1-e))])))
    assert set(solutions)==set(expect)
    # Primitive difference columns in the terminal example.
    D=S.Matrix([[1,0,-1,-1],[0,1,0,1],[0,1,-1,-1],[1,0,1,0]])
    smith=[abs(int(s)) for s in smith_normal_form(D,domain=ZZ).diagonal()]
    assert D.det()==3 and D[:3,:3].det()==-1 and smith==[1,1,1,3]
    assert D*S.Matrix([1,1,-1,-1])==S.Matrix([3,0,3,0])
    z=S.symbols('z');L=S.Matrix([[z-1,z**2-1],[z**2-1,z-1]])
    assert S.expand(L.det()+z*(z-1)**2*(z+2))==0
    assert L*S.Matrix([1,1])==S.Matrix([z**2+z-2]*2)
    return dict(binary_pencil_projective_orders=orders,quaternion_idempotent=True,cyclic23_idempotent=True,balanced_actors=len(actors),subsets_tested=tests,closed_additions=solutions,smith=smith,laurent_determinant=str(S.factor(L.det())))
if __name__=='__main__':print(json.dumps(check(),indent=2))
