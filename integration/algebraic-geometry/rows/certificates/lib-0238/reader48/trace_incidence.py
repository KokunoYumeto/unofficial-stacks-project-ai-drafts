"""Reconstruct the two rational trace-incidence certificates from the integer matrix.
Requires NumPy, SciPy, SymPy. The optional output stores a support and exact integer solution.
"""
import os,sys
os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
from itertools import combinations,product,permutations
from pathlib import Path
from math import gcd,isqrt,prod
from fractions import Fraction
import gzip,json,numpy as np
import sympy as sp
from scipy.sparse import csr_matrix
from threadpoolctl import threadpool_limits
threadpool_limits(2)
P=524287 # prime small enough for all double-precision integer dot products below
def matchings(v):
    if not v:yield ();return
    for j in range(1,len(v),2):
        for l in matchings(v[1:j]):
            for r in matchings(v[j+1:]):
                yield ((v[0],v[j]),)+l+r
def incidence():
    four=list(combinations(range(8),4));ix={x:i for i,x in enumerate(four)}
    H=sp.Matrix(8,8,lambda a,b:408*int(a==b)-102+(32-4*a)*(b+1))
    assert H.T*H==408**2*sp.eye(8) and H.det()==408**8
    C=sp.zeros(70,14)
    for j,mm in enumerate(matchings(tuple(range(8)))):
        for ch in product(range(2),repeat=4):
            sub=tuple(sorted(m[k] for m,k in zip(mm,ch)))
            C[ix[sub],j]=(-1)**sum(ch)
    minor=sum(C[j,0]*H[:4,list(I)].det()*H[4:,list(I)].det() for j,I in enumerate(four) if C[j,0])
    assert Fraction(int(minor),408**8)==Fraction(49,41616)
    base=list(C.T.rref()[1]);ci=C[base,:].inv();Ds=[];small=[]
    for k,l in combinations(range(8),2):
        idx=[ix[tuple(sorted((l if y==k else k if y==l else y) for y in I))] for I in four]
        R=ci*C[[idx[u] for u in base],:];assert C*R==C[idx,:] and R**2==sp.eye(14)
        D=sp.eye(14)-R;rr=list(D.T.rref()[1]);assert len(rr)==5
        Ds.append(np.array(D,dtype=np.int64));small.append(rr)
    H=np.asarray(H,dtype=np.int64);pairs=list(combinations(range(8),2));dim=(6272,2688)
    a=np.zeros(dim,dtype=np.int32);rhs=np.zeros(dim[0],dtype=np.int64);keep=[]
    trans=list(product(range(4),range(4,8)))
    for w,(c,d) in enumerate(trans):
        for j,(k,l) in enumerate(pairs):
            off=(w*28+j)*14;ss=slice(off,off+14)
            rhs[ss]=(H[c,k]*H[d,l]+H[d,k]*H[c,l])*Ds[j][:,0];keep.extend(off+t for t in small[j])
    for block,inds in enumerate((range(4),range(4,8))):
        for jj,(c,d) in enumerate(combinations(inds,2)):
            for phase,z in enumerate((1,-1,1j,1j)):
                v=H[c,:]-z*H[d,:]
                for q in range(4):
                    opp=q+4*(1-block)
                    i=((block*6+jj)*4+phase)*4+q
                    for rownum,(c0,d0) in enumerate(trans):
                        if opp not in (c0,d0):continue
                        other=d0 if opp==c0 else c0
                        if other not in (c,d):continue
                        f=1 if other==c else -np.conjugate(z)
                        for j,(k,l) in enumerate(pairs):
                            y=v[k]*v[l]*f
                            val=int(y.imag if phase==3 else y.real)
                            off=(rownum*28+j)*14
                            a[off:off+14,14*i:14*i+14]=val*Ds[j]
    return csr_matrix(a),rhs,np.array(keep)
def inv_block(a):
    n=a.shape[0];d=np.hstack((a.copy().astype('int64'),np.eye(n,dtype='int64')))
    for i in range(n):
        non=np.flatnonzero(d[i:,i]%P); assert len(non)
        k=i+non[0];d[[i,k]]=d[[k,i]]
        v=(d[i]*pow(int(d[i,i]),-1,P))%P
        d=(d-d[:,i,None]*v)%P;d[i]=v
    return d[:,n:].astype('float64')
def solve_mod(matrix):
    a=matrix.astype('float64')%P;m,n=a.shape
    w=np.concatenate([a,np.eye(m)],axis=1);row=np.arange(m);rank=0;cols=[]
    for lo in range(0,n,40):
        hi=min(n,lo+40);panel=w[rank:,lo:hi].astype('int64').copy()
        im=np.arange(panel.shape[0]);pc=[]
        for j in range(panel.shape[1]):
            k=len(pc);pos=np.flatnonzero(panel[k:,j]%P)
            if not len(pos):continue
            q=k+pos[0];im[[q,k]]=im[[k,q]];panel[[q,k]]=panel[[k,q]]
            pivot=(panel[k,j:]*pow(int(panel[k,j]),-1,P))%P
            panel[k+1:,j:]=(panel[k+1:,j:]-panel[k+1:,j,None]*pivot)%P;pc.append(j+lo)
        if not pc:continue
        w[rank:]=w[rank:][im];row[rank:]=row[rank:][im]
        end=rank+len(pc);u=inv_block(w[rank:end,pc])
        targets=np.r_[hi:n,n:n+m]
        pivot=(u@w[rank:end,hi:])%P
        coef=w[:,pc].copy()
        w[:rank,hi:]=(w[:rank,hi:]-coef[:rank]@pivot)%P
        w[end:,hi:]=(w[end:,hi:]-coef[end:]@pivot)%P
        w[rank:end,hi:]=pivot
        cols.extend(pc);rank=end
        if lo%400==0: print('modular elimination panel',lo,'rank',rank,flush=True)
    # Each resulting nonzero pivot row represents the corresponding unit pivot column.
    # The selected original rows span the row space; the lower unused RHS columns of
    # the augmented identity are zero on the selected RREF rows.
    inv=w[:rank,n:][:,row[:rank]]
    return row[:rank],np.array(cols),inv
def get_den(x,mod):
    # Extended Euclidean rational reconstruction of one solution coordinate.
    bound=isqrt(mod//2);r0,r1=mod,x%mod;t0,t1=0,1
    while r1>bound:
        q,r=divmod(r0,r1);r0,r1=r1,r;t0,t1=t1,t0-q*t1
    if t1 and abs(t1)<=bound and gcd(t1,r1)==1:return abs(t1)
    return 1
def run(out):
    A,b,keep=incidence()
    if out.exists():
        data=json.loads(gzip.decompress(out.read_bytes()) if out.suffix=='.gz' else out.read_bytes());col=data['columns'];num=data['numerators'];den=data['denominator']
    else:
        M=A[keep].toarray();r,col,inv=solve_mod(M);print('rank and pivots',len(col),flush=True)
        assert len(col)==2224
        # Verify that RREF tracking produced the inverse of the selected minor.
        B=M[np.ix_(r,col)].astype('float64');assert np.array_equal((inv@(B%P))%P,np.eye(len(r)))
        z=((inv@(b[keep[r]]%P).astype('float64'))%P).astype('int64')
        assert np.all((A[:,col]@z-b)%P==0), 'obstruction in augmented matrix modulo prime'
        X=[0]*len(col);power=1;rhs=b[keep[r]].copy();small=csr_matrix(B.astype('int64'));take=0
        for step in range(1,1801):
            digit=((inv@(rhs%P).astype('float64'))%P).astype('int64')
            residual=rhs-small@digit
            assert not np.any(residual%P);rhs=residual//P
            X=[xx+power*int(v) for xx,v in zip(X,digit)];power*=P
            if step%40:continue
            print('Dixon lift',step,'digits',power.bit_length(),flush=True)
            den=1
            for x in X:
                qx=(x*den+power//2)%power-power//2
                if abs(qx).bit_length()<power.bit_length()//2-16:continue
                d=get_den(x,power);den=den*d//gcd(den,d)
                if den.bit_length()>power.bit_length()//2:break
            if den.bit_length()>power.bit_length()//2:continue
            print('common denominator candidate bits',den.bit_length(),flush=True)
            num=[(x*den+power//2)%power-power//2 for x in X]
            if max(abs(k).bit_length() for k in num)>power.bit_length()//2:continue
            q=A[:,col].tocsr()
            if all(sum(int(q.data[j])*num[q.indices[j]] for j in range(q.indptr[i],q.indptr[i+1]))==den*int(b[i]) for i in range(q.shape[0])):break
        else:raise ValueError('Dixon reconstruction limit')
        obj=json.dumps({'columns':[int(j) for j in col],'numerators':num,'denominator':den}).encode();out.write_bytes(gzip.compress(obj,mtime=0) if out.suffix=='.gz' else obj)
    q=A[:,col].tocsr()
    for i in range(len(b)):
        assert sum(int(q.data[j])*num[q.indices[j]] for j in range(q.indptr[i],q.indptr[i+1]))==den*int(b[i])
    m4=sp.Matrix([[1,-1,0,-1],[1,1,1,0],[1,-1,0,1],[1,1,-1,0]])
    k=sp.Rational(1,2)
    m6=sp.Matrix([[1,-1,k,-k],[1,1,1,0],[1,-1,k,k],[1,1,-k,k]])
    T=sp.Matrix([[6,0,-3,-3],[0,6,1,-1],[0,0,8,4],[0,0,0,12]])/6
    assert m6*T==m4 and (m6.det(),m4.det())==(3,8)
    G=np.fromfunction(lambda i,j:408*(i==j)-102+(32-4*i)*(j+1),(8,8),dtype=int)
    transfer=np.array(T*6,dtype=int)
    count=0
    for inds in (range(4),range(4,8)):
        for c,d in combinations(inds,2):
            for k,l in combinations(range(8),2):
                for at in (c,d):
                    zs=(1,-1,1j)
                    v=[(G[c,k]-z*G[d,k])*(G[c,l]-z*G[d,l])*(1 if at==c else -z.conjugate()) for z in zs]
                    four=np.array((v[0].real,v[1].real,v[2].real,v[2].imag),dtype=int)
                    def mul(a,b):
                        return (a[0]*b[0]-3*a[1]*b[1],a[1]*b[0]+a[0]*b[1])
                    def ev(x,y):
                        def vi(j):return (2*G[c,j]+x*G[d,j],-y*G[d,j])
                        return mul(mul(vi(k),vi(l)),(2,0) if at==c else (x,y))
                    plus=ev(-2,0);minus=ev(2,0);zz=ev(-1,1)
                    six=np.array((plus[0],minus[0],zz[0],zz[1]))
                    assert np.array_equal(six@transfer,48*four)
                    count+=1
    lambdas=(-4,-3,-2,-1,1,2,3,4)
    square_sum=sum(prod(ls[j]-ls[j+1] for j in (0,2,4,6))**2 for ls in permutations(lambdas))
    assert square_sum==2563605504 and square_sum//16==160225344
    t=sp.symbols('t0:4');rr=((2,1),(1,2),(-1,1),(-1,1),(1,2),(2,1))
    matrix=sp.Matrix([[a for c in (1,t[i]*t[j],-t[i]-t[j]) for a in (c*row[0],c*row[1])] for (i,j),row in zip(combinations(range(4),2),rr)])
    det=matrix.det(method='domain-ge')
    assert sp.expand(det+54*prod(t[i]-t[j] for i,j in combinations(range(4),2)))==0
    print('Direct Gaussian-to-Eisenstein root coefficient identities:',count,flush=True)
    ev=[int(2*((2+1j)**j*(2-1j)**(8-j)).real) for j in range(5)]
    assert ev==[-1054,-1170,-350,750,1250]
    assert np.prod([int(ev[0])-int(q) for q in ev[1:]],dtype='int64')==-339429556224
    print('Exact row products:',len(b),'denominator bits:',den.bit_length(),'exact Eisenstein transfer checked.',flush=True)
if __name__=='__main__': run(Path(sys.argv[1]))
