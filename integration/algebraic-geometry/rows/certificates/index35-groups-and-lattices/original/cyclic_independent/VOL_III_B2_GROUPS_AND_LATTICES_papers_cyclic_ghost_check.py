#!/usr/bin/env python3
"""Independent exact tests from the defining Witt ghost recurrence.
Python 3 standard library only. Writes a JSON certificate in the current directory.
The expected bounds are used only after constructing and inverting the logarithm.
"""
from fractions import Fraction as Q
from math import factorial
from itertools import product
from pathlib import Path
import json

def valuation(x,p):
    if not x:return None
    a,b=x.numerator,x.denominator;z=0
    while a%p==0:a//=p;z+=1
    while b%p==0:b//=p;z-=1
    return z

def add(a,b,scale=Q(1)):
    c=a.copy()
    for e,v in b.items():
        x=c.get(e,Q(0))+scale*v
        if x:c[e]=x
        elif e in c:del c[e]
    return c

def mul(a,b,N):
    c={}
    for e,v in a.items():
        for f,w in b.items():
            g=tuple(x+y for x,y in zip(e,f))
            if sum(g)>N:continue
            c[g]=c.get(g,Q(0))+v*w
    return {e:v for e,v in c.items() if v}

def power(a,d,N,dim):
    r={(0,)*dim:Q(1)}
    while d:
        if d&1:r=mul(r,a,N)
        d//=2
        if d:a=mul(a,a,N)
    return r

def ghost(w,n,p):
    return sum((p**j)*(w[j]**(p**(n-j))) for j in range(min(n+1,len(w))))

def log_arrows(p,h,A,units,N):
    out=[]
    for a in A:
        u=1
        while p**u<=N:
            b=(a+u)%h
            if b in A:
                count=sum(((a+t)%h) in A for t in range(u))
                unit=1
                for t in range(u):unit*=ghost(units[(a+t)%h],u-1-t,p)
                out.append((A.index(a),A.index(b),p**u,Q(unit,p**count)))
            u+=1
    return out

def exponential(p,h,A,units,N,axis=None):
    dim=len(A) if axis is None else 1
    zeros=(0,)*dim
    T=[]
    for i in range(len(A)):
        if axis is None:
            e=list(zeros);e[i]=1;T.append({tuple(e):Q(1)})
        else:T.append({(1,):Q(1)} if i==axis else {})
    arrows=log_arrows(p,h,A,units,N)
    E=[x.copy() for x in T]
    for iteration in range(N+2):
        nxt=[x.copy() for x in T]
        cache={}
        for a,b,d,lam in arrows:
            key=(a,d)
            if key not in cache:cache[key]=power(E[a],d,N,dim)
            nxt[b]=add(nxt[b],cache[key],-lam)
        if nxt==E:break
        E=nxt
    else:raise AssertionError('Formal inversion did not stabilize')
    # Verify the defining logarithm composed with E, without using any expected valuation.
    check=[x.copy() for x in E]
    for a,b,d,lam in arrows:check[b]=add(check[b],power(E[a],d,N,dim),lam)
    assert check==T
    return E,iteration+1

def indices(dim,N):
    out=[]
    def rec(pre,left):
        if len(pre)==dim:out.append(tuple(pre));return
        for x in range(left+1):rec(pre+[x],left-x)
    rec([],N)
    return sorted(out,key=lambda a:(sum(a),a))

def slope(p,h,A,i):
    return Q(sum(p**((i-b)%h) for b in range(h) if b not in A),p**h-1)

def ceilq(x):return -((-x.numerator)//x.denominator)

def floor_direction(p,h,A,i,n):
    ans=0;u=1
    while p**u<=n:
        if (i+u)%h not in A:ans+=n//(p**u)
        u+=1
    return ans

def gap(h,A,a):
    for d in range(1,h+1):
        if (a+d)%h in A:return d
    raise AssertionError

def mixed_case(p,h,A,units,N):
    A=tuple(A);dim=len(A);ell=h-dim
    E,it=exponential(p,h,A,units,N)
    inds=indices(dim,N)
    powers={(0,)*dim:{(0,)*dim:Q(1)}}
    minima={n:None for n in inds};witness={}
    moments=0
    for j in inds:
        if sum(j):
            a=next(a for a,x in enumerate(j) if x)
            prev=list(j);prev[a]-=1
            powers[j]=mul(powers[tuple(prev)],E[a],N)
        for n,coef in powers[j].items():
            value=coef
            for x in n:value*=factorial(x)
            v=valuation(value,p)
            moments+=1
            if minima[n] is None or v<minima[n]:minima[n]=v;witness[n]=j
    rows=[]
    for n in inds:
        weight=sum(slope(p,h,A,a)*n[k] for k,a in enumerate(A))
        mixed=max(0,ceilq(weight-ell))
        directional=sum(floor_direction(p,h,A,a,n[k]) for k,a in enumerate(A))
        actual=minima[n]
        assert actual is not None and actual>=max(mixed,directional),(p,h,A,n,actual,mixed,directional)
        rows.append({'order':n,'minimum_valuation':actual,'witness_monomial':witness[n],
                     'mixed_bound':mixed,'composed_directional_bound':directional})
    terminal=tuple(p**gap(h,A,a)-1 for a in A)
    terminal_v=sum(valuation(Q(factorial(x)),p) for x in terminal)
    weight=sum(slope(p,h,A,a)*terminal[k] for k,a in enumerate(A))
    assert Q(terminal_v)==weight-ell
    false=max(0,ceilq(weight-(ell-1)))
    assert terminal_v<false
    # The terminal principal-symbol value is independent of a truncation too short to hold it.
    if sum(terminal)<=N:
        value=powers[terminal].get(terminal,Q(0))
        for x in terminal:value*=factorial(x)
        assert valuation(value,p)==terminal_v
    return {'p':p,'h':h,'A':A,'witt_units':units,'degree':N,'inverse_iterations':it,
            'nonzero_moments':moments,'orders_checked':len(rows),'rows':rows,
            'adverse_loss_control':{'order':terminal,'actual':terminal_v,'false_loss_ell_minus_one_bound':false,'false_claim_rejected':True}}

def axis_case(p,h,A,units,axis,N):
    A=tuple(A);i=A[axis];q=p**h;ell=h-len(A)
    E,it=exponential(p,h,A,units,N,axis)
    rows=[];r=1
    while q**r<=N:
        n=q**r;coef=E[axis].get((n,),Q(0));actual=valuation(coef*factorial(n),p)
        expected=slope(p,h,A,i)*(n-1)
        assert actual==expected,(p,h,A,i,n,actual,expected)
        rows.append({'order':n,'actual':actual,'predicted':int(expected)})
        r+=1
    f={(0,):Q(1)}
    for a,e in zip(A,E):f=mul(f,power(e,p**gap(h,A,a)-1,N,1),N)
    n=q-1;actual=valuation(f.get((n,),Q(0))*factorial(n),p)
    expected=slope(p,h,A,i)*n-ell
    assert actual==expected,(p,h,A,i,n,actual,expected)
    return {'p':p,'h':h,'A':A,'witt_units':units,'axis':i,'degree':N,'inverse_iterations':it,
            'power_equalities':rows,'directional_optimal_loss':{'order':n,'actual':actual,'predicted':int(expected)}}

def main():
    specs=[
      (2,3,(0,1),[[1,1],[3,2],[5,1]],12),
      (2,4,(0,2),[[1,2],[3,1],[5,3],[7,1]],10),
      (2,5,(0,2,4),[[1,1],[3,2],[5,1],[7,3],[9,1]],7),
      (3,3,(0,2),[[2,1],[4,2],[5,1]],10),
      (2,4,(0,1,3),[[1,3],[3,1],[5,2],[7,1]],7),
    ]
    mixed=[]
    for spec in specs:mixed.append(mixed_case(*spec))
    axes=[]
    for i in [0,1]:axes.append(axis_case(2,3,(0,1),[[1,1],[3,2],[5,1]],i,64))
    for i in [0,1]:axes.append(axis_case(3,3,(0,2),[[2,1],[4,2],[5,1]],i,27))
    summary={'mixed_configurations':len(mixed),'mixed_orders_checked':sum(c['orders_checked'] for c in mixed),
             'nonzero_moments_checked':sum(c['nonzero_moments'] for c in mixed),
             'false_loss_controls_rejected':len(mixed),'axis_configurations':len(axes),
             'exact_power_equalities':sum(len(c['power_equalities']) for c in axes),
             'exact_directional_loss_equalities':len(axes),'all_checks_pass':True}
    out={'summary':summary,'mixed_cases':mixed,'axis_cases':axes}
    Path('VOL_III_B2_GROUPS_AND_LATTICES_papers_cyclic_ghost_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(summary,sort_keys=True),flush=True)
if __name__=='__main__':main()
