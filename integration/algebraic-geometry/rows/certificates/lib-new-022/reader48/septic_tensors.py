"""The Hodge and Tate character counts in tensor degrees one through three."""
from collections import Counter
from itertools import product
p=Counter({(0,0,0):1})
for a in product(range(1,7),repeat=5):
    b=(-sum(a))%7
    if b==0:continue
    triple=tuple(sum((s*x)%7 for x in (*a,b))//7-3 for s in (1,2,4))
    p[triple]+=1
assert sum(p.values())==6667
base=Counter({(0,0,0):1})
for n,(h,t) in enumerate([(1861,2221),(5149687,10160419),(18633305359,55335415375)],1):
    new=Counter()
    for v,a in base.items():
        for w,b in p.items():new[tuple(x+y for x,y in zip(v,w))]+=a*b
    base=new
    assert base[0,0,0]==h and sum(v for k,v in base.items() if sum(k)==0)==t
print('Exact multivariate and status-after-reduction tensor ranks agree in degrees 1, 2, 3.')
