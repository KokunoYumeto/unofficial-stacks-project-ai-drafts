"""Lower bounds on pentagon ranks using exact split Casimir representations.

Each test is on a weight space of four symmetric powers of the standard
representation of gl_r over F_17. The invariant tensor sum E_ab tensor E_ba
induces the infinitesimal braid relations. These relations are also verified
as matrix identities for every test. Intermediate float32 dot products are
integers of absolute value at most 65536*16**2, exactly representable.
"""
import sys
from itertools import product,combinations,permutations
import numpy as np
from weights import basis,ihara,echelon

p=17
def weak(total,boxes):
    if boxes==1:
        yield (total,);return
    for i in range(total+1):
        for tail in weak(total-i,boxes-1):yield (i,)+tail

def casimirs(deg,counts):
    colors=1+len(counts);slots=range(4)
    states=[]
    for remainder in product(*(weak(t,4) for t in counts)):
        x=np.array(remainder).T
        first=np.array(deg)-x.sum(axis=1)
        if min(first)>=0:states.append(tuple(np.column_stack((first,x)).ravel()))
    idx={v:i for i,v in enumerate(states)};mats={}
    for i,j in combinations(slots,2):
        mat=np.zeros((len(states),len(states)),dtype=np.float32)
        for col,state in enumerate(states):
            for a,b in product(range(colors),repeat=2):
                k=state[i*colors+b]*state[j*colors+a]
                if not k:continue
                t=list(state)
                t[i*colors+b]-=1;t[i*colors+a]+=1
                t[j*colors+a]-=1;t[j*colors+b]+=1
                mat[idx[tuple(t)],col]+=k
        mats[i,j]=mats[j,i]=mat%p
    for i,j,k,l in permutations(slots):
        a=mats[i,j];b=mats[k,l];c=mats[i,k]+mats[j,k]
        assert not np.any((a@b-b@a)%p)
        assert not np.any((a@c-c@a)%p)
    return mats

def split_actions(x,y,start,left):
    # Entries of prefix rows out*word or suffix columns word*in, length 8.
    a=start[None,:];dim=len(start)
    for level in range(8):
        b0=(a@(x if left else x.T))%p;b1=(a@(y if left else y.T))%p
        a=np.stack((b0,b1),axis=1).reshape(-1,dim) if left else np.concatenate((b0,b1))
    return a

def eval_rows(mats,rng,count):
    a,b,c,d,e=(mats[i,j] for i,j in [(0,1),(1,2),(0,2),(1,3),(2,3)])
    pairs=((1,a,b),(1,a+c,d+e),(1,b,e),(-1,a,b+d),(-1,c+b,e))
    dim=len(a);rows=np.zeros((count,256*256),np.float32)
    for i in range(count):
        start,end=rng.integers(0,p,(2,dim)).astype(np.float32)
        for sign,x,y in pairs:
            left=split_actions(x,y,end,True);right=split_actions(x,y,start,False)
            rows[i]+=sign*((left@right.T)%p).ravel()
    return rows%p

def run(path):
    q=np.load(path)['words'].astype(np.float32)
    W={n:basis(n,p) for n in (3,5,7,9,11,13)}
    bs=[ihara(u,v,p) for i in (3,5,7) for u,v in product(W[i],W[16-i])]
    polys=np.concatenate((q,np.array(bs,dtype=np.float32)))
    rows=[];rng=np.random.default_rng(17513)
    for counts in [(1,),(2,),(1,1),(2,1),(1,1,1),(2,2),(3,1),(2,1,1)]*3:
        deg=rng.integers(sum(counts)+1,17,4);mats=casimirs(deg,counts)
        test=eval_rows(mats,rng,18)
        rows.extend((test@polys.T)%p)
        mat=np.array(rows)
        r=len(echelon(mat[:,:75],p)[2]);rb=len(echelon(mat[:,75:],p)[2])
        print(tuple(deg),counts,'total and bracket lower ranks',r,rb,flush=True)
        if r>70 or rb>32:raise AssertionError('recomputed rank exceeds claimed maximum')
        if r==70:
            assert rb==32
            print('verified image rank 70 and restricted rank 32',flush=True);return
    print('The evaluations give lower bounds only; the universal kernel may be smaller.')
if __name__=='__main__':run(sys.argv[1])
