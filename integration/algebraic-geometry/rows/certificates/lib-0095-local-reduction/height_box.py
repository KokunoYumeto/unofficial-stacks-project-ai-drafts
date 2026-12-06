"""Enumerate every reduced marked parameter and form both first-isogeny matrices over F3."""
from collections import Counter
from functools import lru_cache
from math import gcd, prod
import hashlib
import json
from pathlib import Path

@lru_cache(None)
def factor(n):
    v=Counter()
    for p in range(2,n+1):
        while n%p==0:
            v[p]+=1
            n//=p
        if n==1:break
    return v

@lru_cache(None)
def chi(p,n):
    if p==3:return {1:0,8:0,2:1,7:1,4:2,5:2}[n%9]
    root=next(pow(i,(p-1)//3,p) for i in range(2,p) if pow(i,(p-1)//3,p)!=1)
    return {1:0,root:1,root*root%p:2}[pow(n,(p-1)//3,p)]

def kernel(rows,cols):
    m=[[v%3 for v in row] for row in rows]
    piv=[]
    for j in range(cols):
        k=len(piv)
        i=next((i for i in range(k,len(m)) if m[i][j]),None)
        if i is None:continue
        m[i],m[k]=m[k],m[i]
        m[k]=[v*m[k][j]%3 for v in m[k]]
        for l in range(len(m)):
            if l!=k:m[l]=[(a-m[l][j]*b)%3 for a,b in zip(m[l],m[k])]
        piv.append(j)
    free=[j for j in range(cols) if j not in piv]
    result=[]
    for j in free:
        col=[int(i==j) for i in range(cols)]
        for i,p in enumerate(piv):col[p]=-m[i][j]%3
        result.append(col)
    assert all(sum(x*y for x,y in zip(r,z))%3==0 for r in rows for z in result)
    return result

def selmer_spaces(D,fs):
    ps=list(sorted(fs));ch=[3]+[p for p in ps if p%3==1]
    psi=[];phi=[]
    for p,e in fs.items():
        if p%3==2:phi.append([chi(q,p) for q in ch])
        if p%3==1:
            u=D//p**e
            psi.append([-chi(p,u) if q==p else e*chi(p,q) for q in ps])
            phi.append([-chi(p,u) if q==p else e*chi(q,p) for q in ch])
    a=fs.get(3,0); b=chi(3,D//3**a)
    basis = ([(0,1)] if b else []) if a==0 else ([(1,0),(0,1)] if a==1 else [(2,b)])
    orth = ([(1,0)] if b else [(1,0),(0,1)]) if a==0 else ([] if a==1 else [(b,-2)])
    for v,w in basis:phi.append([-w]+[v*chi(q,3) for q in ch[1:]])
    for v,w in orth:psi.append([v if q==3 else w*chi(3,q) for q in ps])
    P=kernel(phi,len(ch));Q=kernel(psi,len(ps))
    inert=sum(p%3==2 for p in ps)
    eps=(1 if a==1 else -1 if (a,b)==(0,0) else 0)
    assert len(Q)-len(P)==inert+eps
    return ch,P,ps,Q

def main():
    curves={}; quartic=Counter();n=0
    for b in range(1,201):
        for a in range(-200,201):
            if a==0 or a==b or gcd(a,b)!=1:continue
            n+=1
            A,B,C=factor(abs(a)),factor(b),factor(abs(a-b));v=A+B+C
            D=prod(p**(e%3) for p,e in v.items());q=prod(p**(e//3) for p,e in v.items())*(1 if a*(a-b)>0 else -1)
            assert D*q**3==a*b*(a-b)
            if D not in curves:curves[D]=[{p:e%3 for p,e in v.items() if e%3},0]
            curves[D][1]+=1
            w=v+B;sign=1 if a*(a-b)>0 else -1
            d=sign*prod(p**(e%4) for p,e in w.items());c=prod(p**(e//4) for p,e in w.items())
            assert d*c**4==a*b*b*(a-b);quartic[d]+=1
    hist=Counter();h=hashlib.sha256()
    for D,(fs,k) in sorted(curves.items()):
        ch,p,qs,q=selmer_spaces(D,fs)
        h.update((json.dumps([D,k,ch,p,qs,q],separators=(',',':'))+'\n').encode())
        hist[f'{len(p)},{len(q)}']+=1
    result={'parameters':n,'cubic_models':len(curves),'quartic_models':len(quartic),'negative_quartic':sum(d<0 for d in quartic),'quartic_max_abs_D':max(map(abs,quartic)),'cubic_phi_psi_dimensions':dict(sorted(hist.items())),'cubic_embedded_bases_sha256':h.hexdigest()}
    assert [n,len(curves),len(quartic),result['negative_quartic'],result['quartic_max_abs_D']]==[48925,11538,29789,6017,3160159800]
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
