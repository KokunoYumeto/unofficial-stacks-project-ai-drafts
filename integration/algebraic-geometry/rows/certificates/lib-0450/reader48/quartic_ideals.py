"""Check the base-point, rank, pairwise-independence and exceptional-triangle calculations."""
from itertools import product, combinations
from sympy import Matrix, groebner, symbols, resultant, expand
from sympy.polys.matrices import DomainMatrix
from sympy import GF

A = [Matrix(b) for b in (
    [[-3,-5,5],[-3,-5,-2],[-5,3,-3],[5,1,-3]],
    [[-4,4,-1],[3,5,2],[-5,0,-1],[0,2,-5]],
    [[0,-1,-1],[0,-2,4],[-1,1,-4],[-5,-1,-3]],
    [[0,-4,1],[-5,-4,-4],[-1,5,1],[4,2,5]]
)]
degrees = {d:[v for v in product(range(3), repeat=4) if sum(v)==d] for d in (3,4)}
matrix=[]
for a in A:
    for u in degrees[3]:
        row=[]
        for k in range(3):
            for v in degrees[4]:
                j=next((j for j in range(4) if all(v[p]-u[p]==int(p==j) for p in range(4))), None)
                row.append(0 if j is None else a[j,k])
        matrix.append(row)
first = DomainMatrix.from_Matrix(Matrix(matrix[:57])).convert_to(GF(101))
assert int(first.det()) == 47
columns = [Matrix([list(a[:,k]) for a in A]) for k in range(3)]
assert [m.det() for m in columns] == [-36,4,200]

# A pair of columns proportional on W forces (s*C_i+t*C_j)w=0,
# where both endpoints of the parameter line are invertible.
# For z on the plane quartic the corresponding matrix is its full pencil.
def empty_on_kernel(params, mat, equations):
    det=expand(mat.det())
    base=groebner(equations+[det],*params,modulus=101)
    if list(base)==[1]:return True
    # If rank falls below three the entire adjugate vanishes and is retained.
    # Where the rank is three its nonzero columns span the sought-for kernel.
    adj=mat.adjugate()
    additional=[]
    for col in range(4):
        v=[base.reduce(expand(adj[r,col]))[1] for r in range(4)]
        powers=[base.reduce(expand(c*c))[1] for c in v]
        f=base.reduce(expand(sum(c*c for c in powers)))[1]
        additional.append(f)
    return list(groebner(list(base)+additional,*params,modulus=101))==[1]

t,x,y,a=symbols('t x y a')
for k in range(3):
    point=[None]*3
    point[k]=1
    other=[i for i in range(3) if i!=k]
    point[other[0]]=x
    point[other[1]]=y
    M=sum((point[i]*columns[i] for i in range(3)), Matrix.zeros(4))
    assert empty_on_kernel((x,y),M,[1+x**4+y**4])
for i,j in combinations(range(3),2):
    assert empty_on_kernel((t,),columns[i]+t*columns[j],[])
    assert columns[j].det()%101
g=t**4+a*t**3+1
assert resultant(g,g.diff(t),t)==256-27*a**4
assert (256-27*2**4)%229==53
M=Matrix([[1 if i!=j else -3 for i in range(3)] for j in range(3)])
assert M.det()==-16
print("Rank minor 47 mod 101, three source matrices and six projective kernel tests passed; triangle checks passed.")
