"""Validate the signed normalized relative-bar map on two three-corner categories.

All Hom(i,j) for i<=j are copies of a fixed finite group, with multiplication
as composition; the relative subcategory omits the middle object. A tensor
state is (final crossing/block or None, middle actors, initial block or None).
"""
from collections import Counter
from itertools import permutations,product
import json

def product_permutations(left,right):
    return tuple(left[i] for i in right)

def inspect(group,max_degree):
    identity=group[0]
    nonidentity=group[1:]

    def mul(i,j):
        return product_permutations(i,j)

    def blocks(states):
        # A tensor generator's optional final and initial blocks are in
        # right-coefficient-first order, as are the middle actors.
        left,middle,right=states
        l=[(2,2,n) for n in left[:-1]]+[(1,2,left[-1])] if left else []
        r=[(0,1,right[0])]+[(0,0,n) for n in right[1:]] if right else []
        return l+[(1,1,m) for m in middle]+r

    def orient(states):
        left=states[0]
        d=len(blocks(states))
        q=(len(left)-1) if left else 0
        return (-1)**(d*(d+1)//2+q)

    def put(counter,states,coeff):
        if coeff:
            counter[tuple(blocks(states))]+=coeff*orient(states)

    def relative_boundary(st):
        words=blocks(st)
        out=Counter()
        for i in range(len(words)+1):
            if i==0:
                word=words[1:]
                visit=words[0][0]==1 or any(a==1 or b==1 for a,b,m in word)
            elif i==len(words):
                word=words[:-1]
                visit=words[-1][1]==1 or any(a==1 or b==1 for a,b,m in word)
            else:
                (a,b,g),(aa,bb,h)=words[i-1:i+1]
                assert bb==a
                word=words[:i-1]+[(aa,b,mul(g,h))]+words[i+1:]
                visit=any(a==1 or b==1 for a,b,m in word)
            if visit and all(a!=b or g!=identity for a,b,g in word):
                # Words are stored from terminal end, but this is the ordinary
                # chronological nerve boundary on the signed image.
                out[tuple(word)]+=(-1)**(len(words)-i)*orient(st)
        return +out,-out

    def product_list(seq,i):
        m=mul(seq[i-1],seq[i])
        return None if m==identity else seq[:i-1]+(m,)+seq[i+1:]

    def on_bar(st):
        left,middle,right=st
        out=Counter()
        a=len(left) if left else 0
        r=len(middle)
        # d_{C_T}: either +epsilon or the negative shifted final bar.
        if left:
            ns,t=left[:-1],left[-1]
            if not ns:put(out,(None,middle,right),1)
            else:
                put(out,(left[1:],middle,right),-1)
                for i in range(1,len(ns)):
                    nxt=product_list(ns,i)
                    if nxt is not None:put(out,(nxt+(t,),middle,right),-(-1)**i)
                put(out,(ns[:-1]+(mul(ns[-1],t),),middle,right),-(-1)**len(ns))
        # (-1)^a times middle-bar endpoint actions and internal products.
        if r:
            newleft=left[:-1]+(mul(left[-1],middle[0]),) if left else None
            put(out,(newleft,middle[1:],right),(-1)**a)
            for i in range(1,r):
                nxt=product_list(middle,i)
                if nxt is not None:put(out,(left,nxt,right),(-1)**(a+i))
            newright=(mul(middle[-1],right[0]),)+right[1:] if right else None
            put(out,(left,middle[:-1],newright),(-1)**(a+r))
        # (-1)^(a+r) times the negative source-bar differential / epsilon.
        if right:
            s,ps=right[0],right[1:]
            sign=(-1)**(a+r+1)
            if not ps:put(out,(left,middle,None),sign)
            else:
                put(out,(left,middle,(mul(s,ps[0]),)+ps[1:]),sign)
                for i in range(1,len(ps)):
                    nxt=product_list(ps,i)
                    if nxt is not None:put(out,(left,middle,(s,)+nxt),sign*(-1)**i)
                put(out,(left,middle,right[:-1]),sign*(-1)**len(ps))
        return +out,-out

    def edge_terms(length,final):
        if length==0:
            yield None
        else:
            for actors in product(nonidentity,repeat=length-1):
                for s in group:yield actors+(s,) if final else (s,)+actors

    counts=[]
    for d in range(1,max_degree+1):
        total=0
        for a in range(d+1):
            for r in range(d-a+1):
                b=d-a-r
                for st in product(edge_terms(a,True),product(nonidentity,repeat=r),edge_terms(b,False)):
                    assert on_bar(st)==relative_boundary(st),(st,on_bar(st),relative_boundary(st))
                    total+=1
        counts.append(total)
    return counts

if __name__=="__main__":
    ans={"C2":inspect(list(permutations(range(2))),6),"noncommuting_S3":inspect(list(permutations(range(3))),4)}
    print(json.dumps(ans,indent=2))
