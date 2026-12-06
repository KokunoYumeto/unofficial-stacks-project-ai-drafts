"""Enumerate all normalized sign-matrix solutions, including the labelled quotient table."""
from itertools import product
import numpy as np

def matrices(n, fixed):
    free = [(i,j) for i in range(n) for j in range(n) if not fixed(i,j)]
    choices = np.array(list(product((-1,1), repeat=len(free))), dtype=np.int16)
    result = np.ones((len(choices),n,n),dtype=np.int16)
    for k,(i,j) in enumerate(free):
        result[:,i,j] = choices[:,k]
    return result

def check(n):
    aa = matrices(n,lambda i,j: i==0 or j==0)
    bb = matrices(n,lambda i,j: i==0)
    cc = matrices(n,lambda i,j: False) if n==2 else None
    count = 0
    tables = set()
    for a in aa:
        ab = a @ bb
        if n==2:
            pairs = [(b,c) for b in bb[(ab==0).all(axis=(1,2))] for c in cc]
        else:
            valid = (np.abs(ab)==abs(2-n)).all(axis=(1,2))
            pairs = [(b, (m.T//(2-n))) for b,m in zip(bb[valid],ab[valid])]
        for b,c in pairs:
            if not np.array_equal(b@c,(2-n)*a.T) or not np.array_equal(c@a,(2-n)*b.T):
                continue
            signs=a[:,:,None]*b[None,:,:]*c.T[:,None,:]
            assert ((signs==1).sum(axis=2)==1).all()
            table=tuple(signs.argmax(axis=2).ravel())
            tables.add(table)
            count+=1
    assert count==len(tables)=={1:1,2:2,4:144}[n]
    print(f'c={n}: {len(aa)} normalized A, {len(bb)} first-row-normalized B; {count} solutions, {len(tables)} distinct labelled tables.')

if __name__=='__main__':
    for size in (1,2,4):
        check(size)
