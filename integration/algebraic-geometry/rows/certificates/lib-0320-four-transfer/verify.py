"""Integer cutoff and triangular basis checks for the two physical ranges."""
import json

def triangulation(p, q, n, max_i):
    d=q+6
    L=d+1
    edge=p**L
    def red(exponent):
        return exponent if exponent<p*edge else edge+(exponent-edge)%((p-1)*edge)
    # F(G)=0 in the X chain, with both top coefficients nonzero.
    G=((p**(L-1),0,1),(p**L,0,-1))
    S=G+((0,p**(q-1),1),)
    powers=[{(0,0):1}]
    for _ in range(1,p):
        current={}
        for (x,y),z in powers[-1].items():
            for i,j,v in S:
                key=(red(x+i),y+j)
                current[key]=(current.get(key,0)+z*v)%p
        powers.append({k:v for k,v in current.items() if v%p})
    pivots=set()
    for i in range(max_i):
        shift=p**(2*n)*i
        for j,sj in enumerate(powers):
            terms={}
            for (x,y),z in sj.items():
                key=(red(shift+x),y)
                terms[key]=(terms.get(key,0)+z)%p
            peak=max(y for (x,y),v in terms.items() if v)
            top=[(x,y) for (x,y),v in terms.items() if v and y==peak]
            assert top==[(shift,p**(q-1)*j)]
            assert top[0] not in pivots
            pivots.add(top[0])
    # Wrapping also occurs while forming S^j only when j is large enough;
    # explicitly check one unit higher in the pure X direction.
    assert red(p*edge)==edge
    return len(pivots)

def main():
    params=0
    for p in (5,7,11):
        m=p*p-1;m3=p**6-1
        P=p**4;Q=p**3
        for E in range(2,18):
            A=m*P*E
            for w in range(E+1,p*E-1):
                for b in sorted({w+1,p*E-1,(p*E+w)//2}):
                    if not w<b<p*E:continue
                    T=A+(m3-m)*p*p*w
                    Jc=T-m3*b+1;J2=T-p*m3*b+1
                    L0=A+m3*((2*p-1)*w-b);J0=L0+1
                    B=A+(m3-m)*Q*w
                    assert 0<J0<Jc<T<B<2*p**9*w
                    assert J2==A-m*p*p*w+1+p*m3*(p*w-b)
                    assert Jc-J2==(p-1)*m3*b
                    assert Jc+m*w>A+J2>0
                    j=J0
                    while j<Jc:
                        inc=min(j+L0,T-m3*b)+1
                        assert inc>j
                        j=inc
                    j=min(A+1,J2)
                    while j<J2:
                        inc=min(A+j,J2)
                        assert inc>j
                        j=inc
                    params+=1
    ranks=[]
    for p in (5,7):
        for q,n,power in ((3,2,2),(4,2,3),(4,3,2)):
            rank=triangulation(p,q,n,p**power)
            assert rank==p**(power+1)
            ranks.append([p,q,n,rank])
    print(json.dumps(dict(abstract_weight_triples=params,triangular_basis_ranks=ranks),sort_keys=True))

if __name__=="__main__":
    main()
