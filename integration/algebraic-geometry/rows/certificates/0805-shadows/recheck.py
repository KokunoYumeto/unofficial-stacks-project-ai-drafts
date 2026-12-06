"""Finite checks of the class-two, dessin, distribution and projective examples.

Run with Python 3. No external packages or source files are required.
Products of permutations act from left to right. Projective lifts have determinant one.
"""
from collections import deque
from itertools import product
from math import gcd
import json


def closure(identity, generators, multiply):
    seen = {identity}
    todo = deque(seen)
    while todo:
        value = todo.popleft()
        for g in generators:
            result = multiply(value, g)
            if result not in seen:
                seen.add(result)
                todo.append(result)
    return seen


def class_two():
    # x^i (yx^-1)^j w^k, with sign of w chosen by this multiplication
    def multiply(a, b):
        return ((a[0]+b[0]) % 9, (a[1]+b[1]) % 3, (a[2]+b[2]+a[1]*b[0]) % 3)
    x,y=(1,0,0),(1,1,0)
    cube=lambda a: multiply(multiply(a,a),a)
    pure=closure((0,0,0),(x,y),multiply)
    assert len(pure)==81 and cube(x)==cube(y)==(3,0,0) and multiply(x,y)!=multiply(y,x)
    # A class modulo 27 prime to 3 can be lifted independently at 2 to a
    # profinite multiplier. Work with m instead, and choose m integral at 3.
    reports=[]
    for d,ord_n in ((3,9),(9,9),(1,9)):
        shadows={(m,k) for m in range(ord_n) if gcd(2*m+1,ord_n)==1
                 for k in range(d) if (3*k-m*(m+1)//2)%d==0}
        arithmetic={(m%ord_n,m*(m+1)//6%d) for m in range(6*ord_n)
                    if gcd(2*m+1,3)==1}
        assert arithmetic<=shadows
        reports.append([ord_n,d,len(shadows),len(arithmetic)])
    assert reports==[[9,3,18,6],[9,9,18,18],[9,1,6,6]]
    return {'pure_order':len(pure),'braid_order':6*len(pure),'order_d_shadow_arithmetic':reports}


def perm_mul(a,b):
    return tuple(b[i] for i in a)


def power(a,n,mul,one):
    b=one
    while n:
        if n&1:
            b=mul(b,a)
        a=mul(a,a)
        n//=2
    return b


def inverse(a):
    return tuple(a.index(i) for i in range(len(a)))


def cycles(a):
    left=set(range(len(a)))
    result=[]
    while left:
        i=min(left)
        length=0
        while i in left:
            left.remove(i)
            length+=1
            i=a[i]
        result.append(length)
    return sorted(result)


def dessins():
    e9=tuple(range(9))
    def points(d):
        return tuple(3*((i+1)%3)+(j+d[i])%3 for i,j in product(range(3),repeat=2))
    x=points((0,0,0))
    def cyc(d):
        return min(d,d[1:]+d[:1],d[2:]+d[:2])
    ds=[cyc(t) for t in ((1,0,0),(2,2,0),(1,1,2))]
    for d in ds:
        y=points(d)
        w=perm_mul(perm_mul(perm_mul(x,y),inverse(x)),inverse(y))
        modified=perm_mul(perm_mul(inverse(w),y),w)
        actual=tuple(modified[3*i]%3 for i in range(3))
        assert cyc(actual)==cyc(tuple((i+1)%3 for i in d)) and cyc(actual)!=d
        assert [cycles(a) for a in (x,y,perm_mul(x,y))]==[[3]*3,[9],[9]]
    units=[u for u in range(9) if gcd(u,9)==1]
    es=[e for e in range(1,19) if pow(e,9,19)==1 and pow(e,3,19)!=1]
    witnessed=set()
    d=ds[0]
    y=points(d)
    w=perm_mul(perm_mul(perm_mul(x,y),inverse(x)),inverse(y))
    def action(lam,k):
        x1=power(x,lam,perm_mul,e9)
        f=power(w,k%3,perm_mul,e9)
        y1=perm_mul(perm_mul(inverse(f),power(y,lam,perm_mul,e9)),f)
        # Identify each resulting pair with a named representative by enumerating
        # pointed equivariant maps between connected permutation representations.
        for candidate in ds:
            z=points(candidate)
            for origin in range(9):
                maps={0:origin}
                todo=[0]
                valid=True
                for i in todo:
                    for a,b in ((x1,x),(y1,z)):
                        j,im=a[i],b[maps[i]]
                        if j in maps:
                            valid &= maps[j]==im
                        else:
                            maps[j]=im
                            todo.append(j)
                if valid and len(set(maps.values()))==9:
                    return ds.index(candidate)
        raise AssertionError("No named class")
    genuine=set()
    for lam in units:
        m=next(m for m in range(54) if (2*m+1)%9==lam and m*(m+1)%6==0)
        idx=action(lam,m*(m+1)//6)
        assert (idx==0)==(lam in (1,8))
        genuine.add((idx,pow(es[0],lam,19)))
        for k in range(3):
            witnessed.add((action(lam,k),pow(es[0],lam,19)))
    assert len(es)==6 and len(witnessed)==18 and len(genuine)==6
    return {'passport':[[3,3,3],[9],[9]],'fake_cycle':[ds[0],ds[2],ds[1]],'affine_order_9_multipliers':es,
            'paired_dessin_degree':9*19,'shadow_pairs':len(witnessed),'genuine_pairs':len(genuine)}


def rank_mod(rows,p):
    basis={}
    for row in rows:
        v=[a%p for a in row]
        for i in sorted(basis):
            a=v[i]
            if a:
                v=[(x-a*y)%p for x,y in zip(v,basis[i])]
        i=next((i for i,x in enumerate(v) if x),None)
        if i is not None:
            u=pow(v[i],-1,p)
            basis[i]=[u*x%p for x in v]
    return len(basis)


def distributions():
    cases=0
    for size in range(2,67):
        phi=sum(gcd(j,size)==1 for j in range(size))
        primes=[p for p in range(2,size+1) if size%p==0 and all(p%i for i in range(2,int(p**.5)+1))]
        r=1 if size==2 else phi//2+len(primes)-1
        rows=[]
        for d in range(2,size):
            if size%d:
                continue
            for i in range(1,size//d):
                row=[0]*(size//2)
                row[min(d*i,size-d*i)-1]+=1
                for j in range(i,size,size//d):
                    row[min(j,size-j)-1]-=1
                rows.append(row)
        for p in (3,5,7,11):
            assert size//2-rank_mod(rows,p)==r,(size,p)
            cases+=1
    return {'conductors':[2,66],'primes':[3,5,7,11],'verified_ranks':cases}


def projective(p,k):
    one=(1,0,0,1)
    def norm(a):
        v=tuple(x%p for x in a)
        return min(v,tuple((-x)%p for x in v))
    def mul(a,b):
        i,j,l,m=a
        r,s,t,u=b
        return norm((i*r+j*t,i*s+j*u,l*r+m*t,l*s+m*u))
    s=norm((0,-1,1,0))
    triples={}
    for a,b,c in product(range(p),repeat=3):
        if (a*(1-a)-b*c)%p!=1:
            continue
        rr=norm((a,b,c,1-a))
        sr=mul(s,rr)
        if power(sr,k,mul,one)!=one or any(power(sr,j,mul,one)==one for j in range(1,k) if k%j==0):
            continue
        t=(sr[0]+sr[3])**2%p
        triples.setdefault(t,rr)
    assert len(triples)==sum(gcd(i,k)==1 for i in range(k))//2
    for rr in triples.values():
        assert len(closure(one,(s,rr),mul))==p*(p*p-1)//2
    return {'prime':p,'order':k,'trace_squared':sorted(triples),'group_order':p*(p*p-1)//2}


def modular(q):
    one=(1,0,0,1)
    neg_one=((q-1),0,0,q-1)
    def multiply(a,b):
        i,j,k,l=a
        u,v,x,y=b
        return tuple(n%q for n in (i*u+j*x,i*v+j*y,k*u+l*x,k*v+l*y))
    matrices=[a for a in product(range(q),repeat=4) if (a[0]*a[3]-a[1]*a[2])%q==1]
    fibres={}
    for lam in range(4*q):
        if gcd(lam,4*q)!=1:
            continue
        U=(1,lam%q,0,1)
        allowed=set()
        for a,b,c,d in matrices:
            # (b,d) is the second column of a determinant-one matrix representing f^-1.
            V=tuple(i%q for i in (1-lam*b*d,lam*b*b,-lam*d*d,1+lam*b*d))
            W=multiply(U,V)
            if power(W,3,multiply,one)!=neg_one or multiply(W,U)!=multiply(V,W):
                continue
            assert (W[0]+W[3])%q==1 and (lam*d)**2%q==1
            allowed.add(b*pow(d,-1,q)%q)
        assert allowed==set(range(q))
        fibres[lam]=len(allowed)
    return {'q':q,'verified_multipliers':len(fibres),'affine_coordinates':sum(fibres.values())}


def dihedral():
    # The square root of 2 in Q(zeta_8) is zeta_8+zeta_8^-1.
    # In the cyclotomic action its sign is positive exactly at 1 and 7 mod 8.
    out=[]
    for n in (4,6,8,12,16,18,24):
        pairs={(u,k) for u in range(2*n) if gcd(u,2*n)==1 for k in range(n//2)
               if n%4 or k%2==(u%8 not in (1,7))}
        expected=sum(gcd(u,2*n)==1 for u in range(2*n))*(n//(4 if n%4==0 else 2))
        assert len(pairs)==expected
        assert all(((u*v)%(2*n),(k+u*l)%(n//2)) in pairs for u,k in pairs for v,l in pairs)
        out.append([n,len(pairs)])
    return out


if __name__=='__main__':
    result={'class_two':class_two(),'dessins':dessins(),'distribution':distributions(),
            'modular':[modular(q) for q in (5,7)],'dihedral':dihedral(),
            'projective':[projective(p,k) for p,k in [(13,7),(41,21),(41,7)]]}
    print(json.dumps(result,indent=2))
