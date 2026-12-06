"""Verify the two relative Frobenius certificates. Run with Python 3 and NumPy."""
from itertools import product
from math import isqrt, prod
import numpy as np

# Field digits use the basis 1,a,a² and a³=a+1.
def multiply(x, y):
    result = 0
    while y:
        if y & 1:
            result ^= x
        y >>= 1
        x <<= 1
        if x & 8:
            x ^= 11
    return result

mul = np.array([[multiply(x, y) for y in range(8)] for x in range(8)], dtype=np.uint8)
inv = [0] + [next(y for y in range(1, 8) if mul[x, y] == 1) for x in range(1, 8)]

def matmul(left, right):
    return np.bitwise_xor.reduce(mul[left[:, :, None], right[None, :, :]], axis=1)

def cartier_coefficients(monomials, s):
    # Apply C to a product of two basis monomials. For y² times x^a,
    # Cartier pulls the square outside, so the output is y C(x^a dx).
    def trace(m, n):
        a, b = m[0] + n[0], m[1] + n[1]
        if b in (0, 2):
            return (a // 2, b // 2) if a % 2 else None
        return (a // 2, 1) if a % 2 else (a // 2 + 1, 0)
    d = len(monomials)
    powers = []
    for a in monomials:
        mat = np.zeros((d,d), dtype=np.uint8)
        for j,b in enumerate(monomials):
            c = trace(a,b)
            if c is not None:
                mat[monomials.index(c), j] = 1
        powers.append(mat)
    M = np.zeros((d*d,d*d),dtype=np.uint8)
    for i,k in product(range(d),repeat=2):
        M ^= np.kron(powers[i],powers[k]) * s[i*d+k]
    assert not np.bitwise_xor.reduce(mul[M,np.array(s,dtype=np.uint8)],axis=1).any()
    return M

def charpoly(M):
    """Hessenberg similarity over F8, followed by last-column expansion."""
    H = M.copy()
    n = len(H)
    for j in range(n-2):
        hits = np.flatnonzero(H[j+1:,j])
        if not len(hits):
            continue
        r = j+1+int(hits[0])
        H[[j+1,r],:] = H[[r,j+1],:]
        H[:,[j+1,r]] = H[:,[r,j+1]]
        for r in range(j+2,n):
            c = mul[H[r,j],inv[H[j+1,j]]]
            H[r,:] ^= mul[c,H[j+1,:]]
            H[:,j+1] ^= mul[c,H[:,r]]
    assert not np.tril(H,-2).any()
    D = [np.array([1],dtype=np.uint8)]
    for k in range(n):
        coeff = np.zeros(k+2,dtype=np.uint8)
        coeff[1:] = D[k]
        coeff[:k+1] ^= mul[H[k,k],D[k]]
        factor = 1
        for i in reversed(range(k)):
            factor = mul[factor,H[i+1,i]]
            coeff[:i+1] ^= mul[mul[H[i,k],factor],D[i]]
        D.append(coeff)
    assert all(c in (0,1) for c in D[-1])
    return sum(int(c) << i for i,c in enumerate(D[-1]))

def rank(M):
    M = M.copy()
    r = 0
    for c in range(M.shape[1]):
        hits = np.flatnonzero(M[r:,c])
        if not len(hits):
            continue
        i = r + int(hits[0])
        M[[r,i],:] = M[[i,r],:]
        factors = mul[M[r+1:,c], inv[M[r,c]]]
        M[r+1:,:] ^= mul[factors[:,None], M[r,:]]
        r += 1
    return r

def remainder(f,g):
    while f and f.bit_length() >= g.bit_length():
        f ^= g << (f.bit_length()-g.bit_length())
    return f

def polyprod(a,b):
    out=0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
    return out

def power_of_T(k,modulus):
    ans,base=1,2
    while k:
        if k&1:
            ans = remainder(polyprod(ans,base),modulus)
        base = remainder(polyprod(base,base),modulus)
        k >>= 1
    return ans

def gcd(a,b):
    while b:
        a,b=b,remainder(a,b)
    return a

def verify_factor(f,prime_factors=None):
    d = f.bit_length()-1
    assert power_of_T(1 << d,f)==2
    assert all(gcd(power_of_T(1 << j,f)^2,f)==1 for j in range(1,d//2+1))
    if prime_factors:
        assert prod(prime_factors)==(1 << d)-1
        assert all(all(q%p for p in range(2,isqrt(q)+1)) for q in prime_factors)
        assert all(power_of_T(((1 << d)-1)//q,f)!=1 for q in prime_factors)

B1=[(0,0),(1,0),(0,1)]
B3=[(0,0),(1,0),(0,1),(2,0),(1,1),(3,0),(2,1),(4,0),(3,1)]
B3_GROUPED=sorted(B3,key=lambda v:(v[1],v[0]))
prime8=[3,5,17]
prime80=[3,5,5,11,17,31,41,257,61681,4278255361]
p8,p7,p80,p79=333,167,1820833520684237166386675,912888032570741061416175
points=[
 ('S1',B1,'533 304 662',p8,False,prime8),
 ('S2',B1,'074 070 157',p7,True,[127]),
 ('S3',B3,'402563371 227275575 602350046 615731641 370310254 114742771 062254216 045771744 301337744',p80,False,prime80),
 ('S4',B3,'025145561 162504453 326637303 666040747 235574714 734012066 471426215 726157013 640117631',p79,True,None),
 ('A1',B1,'037 211 227',p8,False,prime8),
 ('A2',B1,'067 171 470',p7,True,[127]),
 ('A3',B3_GROUPED,'566555044 571104257 367273443 230515327 454360574 203236770 321155015 725644405 221324642',1711881712824751605477025,False,prime80),
 ('A4',B3_GROUPED,'102721546 514321631 046600530 507106761 006444263 527230645 664213666 351335470 670673574',836116537373366189355357,True,None),
]
printed_norms=[
 '055401630 101176737 220737625 757340461 411407747 317465522 146623777 013666406 404407651',
 '740540000 600660400 611661460 755440500 532212572 126034446 262637500 403771102 044057453'
]

if __name__=='__main__':
    for name,basis,digits,f,has_linear,primes in points:
        M = cartier_coefficients(basis,list(map(int,digits.replace(' ',''))))
        M2 = mul[M,M]
        N = matmul(mul[M2,M2],matmul(M2,M))
        n=len(M)
        if name in ('S1','S2'):
            assert ''.join(str(x) for x in N.flat)==printed_norms[int(name[-1])-1].replace(' ','')
        cp = charpoly(N)
        assert cp == (polyprod(3,f) if has_linear else f) << 1
        assert rank(N) == rank(matmul(N,N)) == n-1
        verify_factor(f,primes)
        print(name,n-1,cp,f)
