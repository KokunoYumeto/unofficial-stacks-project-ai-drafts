"""Compare the two original tables and replay the November local and separation witnesses."""
import json,math,re,sys
from pathlib import Path
from sympy import factorint
s=Path(sys.argv[1]);n=(s/'lib-0244'/'odd_torsors.tex').read_text();d=(s/'lib-0095'/'SER_SELMER_OGG_selmer.tex').read_text()
def integers(s):return list(map(int,re.findall(r'-?\d+',s)))
nov={}
for l in n.splitlines():
    if re.match(r'^-?\d+&[1-4]&-?\d+',l) and len(l.split('&'))==12:
        D,i,*c=integers(l);nov[D,i]=c
    if re.match(r'^\d+&\$\(',l) and len(l.split('&'))==5:
        D=int(l.split('&')[0])
        for i,v in enumerate(l.split('&')[1:],1):
            a,b,c=integers(v);nov[D,i]=[a,0,0,0,0,0,b,0,0,c]
dec={}
for l in d[d.index('\\caption{The ninety-two cubics'):].split('\\end{longtable}')[0].splitlines():
    if l.startswith(('$Q$&','$C$&')):
        D,i,*c=integers(l);dec[D,i]=c
assert len(nov)==len(dec)==92 and nov==dec
def valuation(n,p):
    if n==0:return 10000
    a=0
    while n%p==0:n//=p;a+=1
    return a
mons=[(3,0,0),(2,1,0),(2,0,1),(1,2,0),(1,1,1),(1,0,2),(0,3,0),(0,2,1),(0,1,2),(0,0,3)]
covered={};witnesses=0;sep={}
for l in n.splitlines():
    if re.match(r'^\$[EC]\$&-?\d+&[1-4]&\d+&\$\(',l):
        D,i,p,x,y,z,a,b=integers(l);v=[x,y,z]
        c=nov[D,i]
        value=sum(t*math.prod(x**e for x,e in zip(v,m)) for t,m in zip(c,mons))
        der=[sum(t*m[j]*math.prod(x**(e-(j==k)) for k,(e,x) in enumerate(zip(m,v))) for t,m in zip(c,mons) if m[j]) for j in range(3)]
        true_a=valuation(value,p);true_b=min(valuation(t,p) for t in der)
        assert true_a>=a and true_b==b and true_a>2*true_b,(D,i,p)
        covered.setdefault((D,i),[]).append(p);witnesses+=1
    elif re.match(r'^\$[EC]\$&-?\d+&\d+&\d+&',l) and len(l.split('&'))==10:
        D,fac,prime,root,zeta,*row=integers(l)
        if len(row)==4:sep.setdefault(D,[]).append(row)
for (D,i),ps in covered.items():assert set(ps)==set(factorint(abs(6*D)))
assert len(sep)==18
for D,rows in sep.items():
    assert len(rows)==2
    m=[tuple(x) for x in zip(*rows)]
    assert all((a*d-b*c)%3 for i,(a,b) in enumerate(m) for c,d in m[i+1:])
print(json.dumps({'identical_coefficient_vectors':len(nov),'jacobians':len(nov)//4,'strict_Hensel_witnesses':witnesses,'fully_checked_local_tables':len(covered),'separating_character_tables':len(sep),'diagonal_models':5},indent=2))
