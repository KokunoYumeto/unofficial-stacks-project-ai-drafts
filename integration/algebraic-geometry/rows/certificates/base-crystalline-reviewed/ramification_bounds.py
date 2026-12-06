"""Reproduce the exact finite break restrictions and images without a stored group table."""
from itertools import product
from math import prod
from fractions import Fraction
import json

def exponents(A,obs):
    choices={2+max([A]+[d for b,d in obs])}
    for b,d in obs:choices.update([d-b,A+4*b])
    good=[]
    for j in choices:
        if j<=A or j%5==0:continue
        if all(min(A+5*b,j+b)==d or (A+5*b==j+b and j+b<d) for b,d in obs):good.append(j)
    return good

def pointbreaks():
    allc=0;out=[]
    for E,rows,options in [(1,[(95,3125,59375,'diagonal'),(15,9375,28125,'off')],[('off',606,0),('diagonal',1872,6)]),(2,[(5,3125,59375,'off'),(45,9375,28125,'diagonal')],[('diagonal',624,18),('off',1866,0)])]:
        for last,U,res in options:
            for t in range(1,U):
                if t%24!=res:continue
                u=5*U-4*t;allc+=1; witnesses=[]
                for A,D0,D1,high in rows:
                    obs=[(t,D0),(u,D1)] if high==last else [(t,D0),(t,D1),(u,D0)]
                    witnesses.append(exponents(A,obs))
                if all(witnesses):out.append((E,last,t,u,witnesses))
    assert allc==206
    assert [(e,k,t,u) for e,k,t,u,_ in out]==[(1,'diagonal',606,6936),(2,'off',624,6834)]
    return dict(bounded_candidates=allc,profiles=out)

def fields():
    old=set();quo=set();both=set();res=set();kernel=set();W=0
    for a,w,v,d1 in product(range(25),range(25),range(125),range(5)):
        d=(v*w-a)%5+5*d1
        assert ((1+5*a)*(1+5*d)-5*v*w)%25==1
        o=(5*a%25,v%25,5*w%25,5*d%25);q=(5*a%25,5*v%25,w%25,5*d%25)
        old.add(o);quo.add(q);both.add((o,q));res.add((v%5,w%5));W+=1
        if not any(o+q):kernel.add((a//5,v//25,w,d//5))
    assert [W,len(old),len(quo),len(both),len(res),len(kernel)]==[390625,625,625,3125,25,125]
    assert kernel==set(product(range(5),range(5),[0],range(5)))
    return dict(group_order=W,original_field=len(old),quotient_field=len(quo),compositum=len(both),joint_residual=len(res),terminal_order=len(kernel))

def floors():
    equal=0;one=0;examples=[]
    for m in range(1,100001):
        s=0;a=m
        while a%3==0:s+=1;a//=3
        L=0
        while 3**(L+1)<=m:L+=1
        t=1+min(s,L//2,(L+s)//4);w=1+min(s,(L+1)//2,(L+s+1)//4)
        assert w-t in (0,1)
        if w>t:
            k=w-1;assert k<=s<=2*k-1 and L==4*k-s-1;one+=1
            if k==1:examples.append(m)
        else:equal+=1
        assert 3**max(2*(w-1),4*(w-1)-s)<=3*m
        assert w>s or 3**max(2*w,4*w-s)>3*m
        if m==108:assert w==3
    assert examples==[12,15,21,24]
    return dict(checked_even_indices=200000,distinct_indices=100000,one_level_gaps=one,equal_bounds=equal,first_gap_half_indices=examples)
if __name__=='__main__':print(json.dumps(dict(third_level=pointbreaks(),tracefree=fields(),three_primary=floors()),indent=2))
