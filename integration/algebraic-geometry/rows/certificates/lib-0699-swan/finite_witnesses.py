"""Finite checks for the integral induction trace and the F_3 orthogonal form example."""
from itertools import product

# Elements of F9 are a+bi with i^2=-1, encoded a+3b.
def add(x, y):
    return (x % 3 + y % 3) % 3 + 3 * ((x // 3 + y // 3) % 3)

def mul(x, y):
    a, b, c, d = x % 3, x // 3, y % 3, y // 3
    return (a*c - b*d) % 3 + 3*((a*d+b*c) % 3)

def tot(terms):
    result = 0
    for term in terms:
        result = add(result, term)
    return result

def pullback_matrix(v):
    norm = tot(mul(c,c) for c in v)
    if not norm:
        return None
    norm_inv = next(z for z in range(1,9) if mul(z,norm)==1)
    # The reflection I - 2*vv^t/(v^tv), where -2=1.
    g = [[add(int(i==j),mul(norm_inv,mul(v[i],v[j]))) for j in range(3)] for i in range(3)]
    basis = [(i,i) for i in range(3)] + [(0,1),(0,2),(1,2)]
    def coefficient(i,j,a,b):
        entry=mul(g[i][a],g[j][b])
        return entry if a==b else add(entry,mul(g[i][b],g[j][a]))
    return [[coefficient(i,j,a,b) for a,b in basis] for i,j in basis]

def advance(pivots, row):
    row = [x%3 for x in row]
    for j in sorted(pivots):
        c=row[j]
        if c:
            row=[(a-c*b)%3 for a,b in zip(row,pivots[j])]
    if any(row):
        j=next(j for j,a in enumerate(row) if a)
        pivots[j]=[(row[j]*a)%3 for a in row]

def check_orthogonal():
    pivots={}
    tested=0
    for v in product(range(9),repeat=3):
        g=pullback_matrix(v)
        if g is None:
            continue
        tested+=1
        for i,j in product(range(6),repeat=2):
            row=[0]*36
            for k in range(6):
                row[6*i+k]=add(row[6*i+k],g[k][j])
                row[6*k+j]=add(row[6*k+j],mul(2,g[i][k]))
            advance(pivots,[x%3 for x in row])
            advance(pivots,[x//3 for x in row])
        if len(pivots)==34:
            break
    assert len(pivots)==34
    # Independent universal commutants I and N:A -> tr(A)I; N^2=0 and both are self-adjoint.
    invertible=list(product([1,2],range(3)))
    def pullback(form,unit):
        a,b=form;c,d=unit
        return a*c*c%3,(b*c*c+2*a*c*d)%3
    orbits={frozenset(pullback(form,u) for u in invertible) for form in invertible}
    assert len(orbits)==2 and {len(o) for o in orbits}=={3}
    print('F3 Sym²: reflection constraints of rank 34 from',tested,'reflections over F9; centralizer dimension 2; two form orbits of size 3.')

def check_swan():
    # Coefficients of 1, epsilon, epsilon^2 in Z/9[epsilon]/(3epsilon,epsilon^3).
    vals=list(product(range(9),range(3),range(3)))
    def plus(x,y):
        return ((x[0]+y[0])%9,(x[1]+y[1])%3,(x[2]+y[2])%3)
    def times(x,y):
        return ((x[0]*y[0])%9,(x[0]*y[1]+x[1]*y[0])%3,(x[0]*y[2]+x[1]*y[1]+x[2]*y[0])%3)
    for x,y,z in product(vals,repeat=3):
        assert times(x,times(y,z))==times(times(x,y),z)
        assert plus(x,plus(y,z))==plus(plus(x,y),z)
        assert times(x,plus(y,z))==plus(times(x,y),times(x,z))
    u=(1,1,0);u2=times(u,u)
    assert times(u2,u)==(1,0,0) and plus(u,u2)==(2,0,1)
    powers=[(1,0,0),u,u2]
    # An element is diag(u^a,u^-a) times a possible transposition.
    for a,b,c,d in product(range(3),range(2),range(3),range(2)):
        for i in (0,1):
            sign = 1 if i==0 else -1
            actual=times(powers[sign*a%3],powers[sign*((-1)**b)*c%3])
            assert actual==powers[sign*(a+(-1)**b*c)%3]
    print('S3: 81-element coefficient ring, all 531441 associativity/distributivity triples and 36 group products; tr(g)=2+epsilon^2.')

def check_mod_nine_forms():
    # The equivariant operator (a,b) stands for aI+bK with K^2=3K.
    elements = list(product(range(9), repeat=2))
    def times(x,y):
        a,b=x
        c,d=y
        return a*c%9, (a*d+b*c+3*b*d)%9
    units = {x for x in elements if any(times(x,y)==(1,0) for y in elements)}
    assert units == {x for x in elements if x[0]%3}
    assert [x for x in elements if times(x,x)==x] == [(0,0),(1,0)]
    orbits = {frozenset(times(x,times(u,u)) for u in units) for x in units}
    assert sorted(map(len,orbits)) == [27,27]
    assert not any({(1,0),(2,0)}<=orbit for orbit in orbits)
    print('Z/9 Sym²: 81 endomorphisms, 54 units, only the two trivial idempotents; symmetric unit orbits of size 27 and 27.')

if __name__=='__main__':
    check_orthogonal()
    check_swan()
    check_mod_nine_forms()
