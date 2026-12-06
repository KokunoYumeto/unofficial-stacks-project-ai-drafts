"""Reconstruct the two 16^6 evaluations from the Fermat quartic period matrix.

Run python theta_inputs.py path/to/workdir [precision bits], then run
theta_contract on each generated file. Outputs are integer tensor centres.
Requires Python 3 and mpmath. The small transcendental sums are evaluated by interval arithmetic with
the analytic tail bounds given in the source and outward error intervals.
Individually checks every Gaussian-integer coordinate enclosure within 1/Q.
"""
import itertools
from functools import lru_cache
from pathlib import Path
import sys
from mpmath import mp as centre, iv
mp = iv

mp.prec = int(sys.argv[2]) if len(sys.argv) > 2 else 248
centre.prec = mp.prec

def disk(z, radius):
    e = mp.mpf([-1,1])*mp.mpf(radius)
    return z+mp.mpc(e,e)

def expjpi(x):
    return mp.exp(mp.j*mp.pi*x)

def sincpi(x):
    return mp.mpf(1) if x==0 else mp.sin(mp.pi*x)/(mp.pi*x)

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
scale = 2 ** 46

def indices(n):
    return itertools.product(range(n), repeat=3)

vectors = []
for x, y, z in itertools.product(range(-24, 25), repeat=3):
    q = x*x+y*y+z*z-x*z+y*z
    if q <= 240:
        b = x*x+y*y+2*z*z-2*x*y-2*x*z+2*y*z
        par = 4*(x%2)+2*(y%2)+(z%2)
        vectors.append((x,y,z,q,b,par))

@lru_cache(maxsize=None)
def radial(a):
    return mp.exp(-mp.pi*a/8)

@lru_cache(maxsize=None)
def phase(b):
    return expjpi(mp.mpf(b)/8)

def w(a,b):
    return radial(a)*phase(b%16)

thetanulls = {}
for a in indices(2):
    for b in indices(2):
        if sum(x*y for x,y in zip(a,b))%2:
            continue
        par = 4*a[0]+2*a[1]+a[2]
        terms = [w(2*q,f+4*(x*b[0]+y*b[1]+z*b[2])) for x,y,z,q,f,c in vectors if c==par]
        thetanulls[a,b] = abs(disk(mp.fsum(terms),'1e-45'))
log_T = mp.fsum(mp.log(x) for x in thetanulls.values())
assert mp.mpf('-3.523285086726') < log_T < mp.mpf('-3.523285086724')
print('enclosure of log |T|',str(log_T),flush=True)
# Preserve the outward rounded rational dyadic endpoints for the report.
import json
(out/'log_T.json').write_text(json.dumps(log_T._mpi_))

rows = [[mp.mpc(0) for j in range(8)] for i in range(8)]
for x,y,z,q,f,c in vectors:
    if q>120:
        continue
    term=w(4*q,2*f)
    for i,m in enumerate([1,x*x,x*y,x*z,y*y,y*z,z*z,(-1)**(x%2)]):
        rows[i][c]+=m*term
rows=[[disk(z,'1e-45') for z in rr] for rr in rows]
mat=mp.matrix(rows[:7])
rhs=mp.matrix([-mat[i,7] for i in range(7)])
co=list(mp.lu_solve(mat[:,:7],rhs))+[mp.mpc(1)]
norm=mp.fprod(t for (a,b),t in thetanulls.items() if a[0]==1)/abs(mp.fdot(rows[7],co))
co=[v*norm for v in co]
assert max(map(abs,co))<1

def coeffs(D):
    jj=list(indices(D))
    raw=[]
    for l,m,n in jj:
        r=(-2*l-m+n,-2*l+m-n,-2*n)
        t=(m+n,-m-n,-2*n)
        arr=[]
        for x,y,z,q,f,c in vectors:
            if q>30*D:
                continue
            a=(16*q+8*(x*t[0]+y*t[1]+z*t[2])+4*(m*m+n*n))//D
            b=(8*f+8*(x*r[0]+y*r[1]+z*r[2])+4*(-m*m+n*n))//D
            arr.append(w(a,b)*(co[c] if D==4 else 1))
        raw.append(disk(mp.fsum(arr),'1e-30' if D==2 else '1e-20'))
    S=[mp.fsum(mp.exp(-mp.pi*k*k/D) for k in range(-48,49) if k%D==r)+mp.mpf([0,'1e-100']) for r in range(D)]
    return {r:mp.fsum(v*phase(-16*sum(x*y for x,y in zip(r,j))//D%16) for j,v in zip(jj,raw))/(D**3*mp.fprod(S[x] for x in r)) for r in jj}

C2=coeffs(2)
C4=coeffs(4)

def rounded(z):
    def coord(v):
        scaled=v*scale
        u=int(centre.nint(centre.make_mpf(scaled.mid._mpi_[0])))
        if not(abs(scaled-u) < 1):
            raise ValueError(('input failed the individual 1/Q radius',str(scaled),u))
        return u
    return coord(z.real),coord(z.imag)

def write(name,top,axes):
    with (out/(name+'.txt')).open('w') as f:
        for z in itertools.chain(top,*axes):
            print(*rounded(z),file=f)

def b4(r,x,y):
    return disk(mp.fsum(mp.exp(-mp.pi*(k+4*y)**2/4)*expjpi(2*k*x)
                   for k in range(-48,49) if k%4==r),'1e-100')

origins=[(1,37,1,41),(2,43,3,47),(3,53,5,59)]
def grid_axis(origin):
    ax,bx,ay,by=origin
    x0=mp.mpf(ax)/bx
    y0=mp.mpf(ay)/by
    for i,j in itertools.product(range(16),repeat=2):
        x=x0+mp.mpf(i)/16
        y=y0+mp.mpf(j)/16
        if y>mp.mpf('0.5'):
            y-=1
        for r in range(4):
            yield b4(r,x,y)
write('grid',(C4[r] for r in indices(4)),[grid_axis(o) for o in origins])
print('grid coefficients ready',flush=True)

@lru_cache(maxsize=None)
def gram_x(i,d):
    x=mp.mpf(2*i+1)/32-mp.mpf('0.5')
    return expjpi(2*d*x)*sincpi(mp.mpf(d)/16)*mp.exp(-mp.pi*d*d/4)
@lru_cache(maxsize=None)
def erf_at(j):
    # Evaluate erf(2 sqrt(pi) j/16), an odd function. On the tail use
    # erfc(x) <= exp(-x²)/(x sqrt(pi)). At smaller x an alternating
    # Maclaurin series, stopped after terms decrease, encloses its tail.
    if j<0:
        return -erf_at(-j)
    if j==0:
        return mp.mpf(0)
    x=2*mp.sqrt(mp.pi)*j/16
    if x>=9:
        return 1-mp.mpf([0,1])*mp.exp(-x*x)/(x*mp.sqrt(mp.pi))
    term=x
    acc=term
    for n in range(1,1000):
        term *= -x*x*(2*n-1)/(n*(2*n+1))
        if n>83 and abs(term)<mp.mpf('1e-43'):
            return (acc+mp.mpf([0,1])*term)*2/mp.sqrt(mp.pi)
        acc+=term
    raise ValueError('erf remainder did not converge')
@lru_cache(maxsize=None)
def gram_y(j,s):
    return 4*(erf_at(j-7+4*s)-erf_at(j-8+4*s))
def gram_axis():
    for i,j in itertools.product(range(16),repeat=2):
        v=[mp.mpc(0) for _ in range(4)]
        for k,l in itertools.product(range(-16,17),repeat=2):
            v[2*(k%2)+l%2]+=gram_x(i,k-l)*gram_y(j,k+l)
        yield from (disk(z,'1e-90') for z in v)
gram=list(gram_axis())
def conj(z):
    return mp.mpc(z.real,-z.imag)
T=(C2[tuple(a//2 for a in t)]*conj(C2[tuple(a%2 for a in t)])/mp.sqrt(2) for t in indices(4))
write('boxes',T,[gram]*3)
print('box coefficients ready',flush=True)


# On the same sampled points obtain the degree-two values used for Hermite
# quadrature. Zero-pad the residue tensor to reuse the fixed contraction.
def grid2_axis(origin):
    ax,bx,ay,by=origin
    for i,j in itertools.product(range(16),repeat=2):
        x=mp.mpf(ax)/bx+mp.mpf(i)/16
        y=mp.mpf(ay)/by+mp.mpf(j)/16
        if y>mp.mpf('0.5'):
            y-=1
        for r in range(4):
            if r>=2:
                yield mp.mpc(0)
            else:
                yield disk(mp.fsum(mp.exp(-mp.pi*(k+2*y)**2/2)*expjpi(2*k*x)
                         for k in range(-48,49) if k%2==r),'1e-100')
write('moments',(C2.get(r,mp.mpc(0)) for r in indices(4)),[grid2_axis(o) for o in origins])
