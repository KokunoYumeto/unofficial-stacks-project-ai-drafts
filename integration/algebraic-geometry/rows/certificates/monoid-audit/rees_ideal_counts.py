"""Normalized bar homology for monoids with minimal Rees ideal 2 x C2 x 2."""
from itertools import product, permutations
from collections import Counter
from sympy.polys.matrices import DomainMatrix
from sympy import ZZ

def ideal(b):
    def multiply(x,y):
        i,g,j=x//4,(x//2)%2,x%2
        k,h,l=y//4,(y//2)%2,y%2
        return 4*i+2*(g^h^(b*j*k))+l
    return [[multiply(x,y) for y in range(8)] for x in range(8)]

def relabel(T,p):
    inv=sorted(range(len(T)),key=p.__getitem__)
    return tuple(tuple(p[T[x][y]] for y in inv) for x in inv)

def group(I):
    idem=tuple(x for x in range(8) if I[x][x]==x)
    rest=tuple(x for x in range(8) if x not in idem)
    for a,b in product(permutations(idem),permutations(rest)):
        mapping=dict(zip(idem+rest,a+b))
        p=tuple(mapping[x] for x in range(8))
        if all(p[I[x][y]]==I[p[x]][p[y]] for x,y in product(range(8),repeat=2)):
            yield p

def betti2(T):
    all_nonidentity=tuple(x for x in range(len(T)) if x!=8)
    def boundary_rank(k):
        short=list(product(all_nonidentity,repeat=k-1))
        indices={v:i for i,v in enumerate(short)}
        entries={}
        for col,bar in enumerate(product(all_nonidentity,repeat=k)):
            faces=[bar[1:]]
            faces.extend(bar[:i]+(T[bar[i]][bar[i+1]],)+bar[i+2:] for i in range(k-1))
            faces.append(bar[:-1])
            for j,v in enumerate(faces):
                if 8 not in v:
                    ij=(indices[v],col)
                    entries[ij]=entries.get(ij,0)+(-1)**j
        mat=DomainMatrix.from_dok({k:ZZ(v) for k,v in entries.items() if v},(len(short),len(all_nonidentity)**k),ZZ)
        return mat.rank()
    return len(all_nonidentity)**2-boundary_rank(2)-boundary_rank(3)

def counts(b,emit=False):
    I=ideal(b)
    small=[line+[x] for x,line in enumerate(I)] + [list(range(9))]
    G=list(group(I))
    # For L, image of (i,0,0) determines the image of its product with (0,g,j).
    # For R, use (0,0,j) on the right, and (i,g,0) on the left.
    left=set()
    right=set()
    for xy in product(range(8),repeat=2):
        left.add(tuple(I[xy[x//4]][x%4] for x in range(8)))
        right.add(tuple(I[2*(x//2)][xy[x%2]] for x in range(8)))
    pairs=[]
    for L,R in product(left,right):
        if all(R[L[x]]==L[R[x]] for x in range(8)) and all(I[x][L[y]]==I[R[x]][y] for x,y in product(range(8),repeat=2)):
            pairs.append((L,R))
    classes=set();labelled=0
    for L,R in pairs:
        for sq in range(10):
            T=[list(row)+[R[i] if i<8 else 9] for i,row in enumerate(small)]
            T.append(list(L)+[9,sq])
            if all(T[T[x][y]][z]==T[x][T[y][z]] for x,y,z in product(range(10),repeat=3)):
                labelled+=1
                classes.add(min(relabel(T,p+(8,9)) for p in G))
    hsmall=betti2(small)
    ranks={t:betti2(t) for t in classes}
    if emit:
        if hsmall:
            print("word",len(small),b,"".join(str(x) for row in small for x in row))
        for t in sorted(ranks):
            if ranks[t]:
                print("word",len(t),b,"".join(str(x) for row in t for x in row))
    return hsmall,len(pairs),labelled,len(classes),Counter(ranks.values())

if __name__=='__main__':
    import sys
    for b in range(2):
        print(b,counts(b,sys.argv[1:]==['words']),flush=True)
