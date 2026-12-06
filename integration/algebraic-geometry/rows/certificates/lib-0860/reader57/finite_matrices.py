"""Direct enumeration of the commutator and simultaneous hexagon tests of 860.5/26."""
from itertools import product
from math import gcd

I = (1, 0, 0, 1)
def mul(a, b, n):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%n for i in range(2) for j in range(2))
def det(a):
    return a[0]*a[3]-a[1]*a[2]
def inv(a,n):
    d=pow(det(a),-1,n)
    return tuple((d*x)%n for x in (a[3],-a[1],-a[2],a[0]))
def subgroup(identity,generators,multiply):
    seen={identity}
    todo=[identity]
    while todo:
        a=todo.pop()
        for g in generators:
            b=multiply(a,g)
            if b not in seen:
                seen.add(b)
                todo.append(b)
    return seen
def commutator(a,b,n):
    return mul(mul(a,b,n),mul(inv(a,n),inv(b,n),n),n)
def power(a,m,n):
    if m<0:return power(inv(a,n),-m,n)
    r=I
    for _ in range(m):r=mul(r,a,n)
    return r
def commutators(n):
    gl=[a for a in product(range(n),repeat=4) if gcd(det(a),n)==1]
    sl=[a for a in gl if det(a)%n==1]
    for z0 in [(0,1,-1,1),(0,-1,1,0)]:
        z=tuple(x%n for x in z0)
        tz=(z[0]+z[3])%n
        target={a for a in sl if sum(mul(a,z,n)[::3])%n==tz}
        print('commutators',n,z,'target',len(target),'missing GL/SL',
              *[sorted(target-{commutator(a,z,n) for a in g}) for g in (gl,sl)])
def hexagons(n,residues):
    def prod(t,u):return tuple(mul(a,b,n) for a,b in zip(t,u))
    x=tuple(k%n for k in (-1,2,0,-1))
    y=tuple(k%n for k in (-1,0,-2,-1))
    z=inv(mul(x,y,n),n)
    a=(x,y,z,y); b=(y,x,x,z)
    l=subgroup((I,)*4,[a,b],prod)
    c=tuple(commutator(A,B,n) for A,B in zip(a,b))
    conjugates=[prod(prod(g,c),tuple(inv(v,n) for v in g)) for g in l]
    der=subgroup((I,)*4,conjugates,prod)
    k=subgroup(I,[x,y],lambda u,v:mul(u,v,n))
    counts=[]
    for lam in residues:
        m=(lam-1)//2
        ct=0
        for fxy,fyx,fzx,fyz in der:
            if mul(fyx,fxy,n)!=I:continue
            w=I
            for factor in (fzx,power(z,m,n),fyz,power(y,m,n),fxy,power(x,m,n)):
                w=mul(w,factor,n)
            if w!=I:continue
            X=power(x,lam,n)
            Y=mul(mul(inv(fxy,n),power(y,lam,n),n),fxy,n)
            images={I:I};todo=[I]
            while todo:
                node=todo.pop()
                for g,G in ((x,X),(y,Y)):
                    v=mul(node,g,n);V=mul(images[node],G,n)
                    if v in images:assert images[v]==V
                    else:images[v]=V;todo.append(v)
            assert len(set(images.values()))==len(k)
            ct+=1
        counts.append(ct)
    return len(k),len(l),len(der),counts
if __name__=='__main__':
    for n in (2,3,4):commutators(n)
    for n,lams,expected in ((2,[1],(1,1,1,[1])),(3,[1,5,7,11],(24,24,8,[3]*4)),(4,[1,3],(4,4,1,[1]*2)),(6,[1,5,7,11],(24,24,8,[3]*4)),(12,[1,5,7,11],(96,96,8,[3]*4))):
        actual=hexagons(n,lams)
        print('hexagons',n,lams,actual)
        assert actual==expected

def congruence_words():
    """Test the three displayed words using F8=F2[t]/(t³+t+1)."""
    def times(a,b):
        value=0
        while b:
            if b&1:value^=a
            a<<=1
            if a&8:a^=11
            b>>=1
        return value
    def mm(a,b):
        return tuple(times(a[2*i],b[j])^times(a[2*i+1],b[j+2])
                     for i in range(2) for j in range(2))
    a=(0,1,1,0)
    b=(0,2,5,1)
    assert times(2,5)==1
    choices={'a':a,'b':b,'B':mm(b,b)}
    for t,word in ((1,'abaBabaBabaBa'),(2,'aBababaBaBabaB'),(4,'aBabaBaba')):
        current=I
        for letter in word:current=mm(current,choices[letter])
        assert current==(1,t,0,1)
    assert len(subgroup(I,[a,b],mm))==504
    print('SL2(F8): three unipotent words; subgroup order 504.')
if __name__=='__main__':congruence_words()
