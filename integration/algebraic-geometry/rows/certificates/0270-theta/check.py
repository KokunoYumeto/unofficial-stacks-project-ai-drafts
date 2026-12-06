"""Check eight theta coefficients by enumerating paths that contribute to each monomial."""
from collections import Counter
from itertools import product
labels = 'abcd'
steps = [(1,0), (0,1), (1,1), (1,2)]
def point(i):return divmod(i,3)
def shift(i,x,y):
    a,b=point(i)
    return ((a+x)%3)*3+(b+y)%3
def middle(i,j):
    a,b=point(j)
    c,d=point(i)
    return 3*((-a-c)%3)+(-b-d)%3
def direction(i,j):
    return next(k for k,(a,b) in enumerate(steps) if shift(i,a,b)==j or shift(i,-a,-b)==j)
def entry(i,j):
    if i==j:return i,[]
    return middle(i,j),[labels[direction(i,j)]]
def pair(c,k):
    a,b=steps[k]
    return [shift(c,a,b),shift(c,-a,-b)]
def coefficient(i,j,monomial,special=False):
    terms=Counter()
    def add(indices,word):
        if sorted(indices)!=sorted(monomial):return
        exprs=[[]]
        for w in word:
            if not special or len(w)==1: subs=[[w]]
            elif w[0]=='w':subs=[[w[1]]*2]
            elif w[0]=='t':subs=[[]]
            elif w[0]=='u':subs=[]
            elif w[0]=='e':subs=[[w[1]]*4,[w[1]]]
            exprs=[a+b for a in exprs for b in subs]
        for e in exprs:terms[' '.join(sorted(e))]+=1
    for l,r in product(range(9),repeat=2):
        if l==r:continue
        s,a=entry(i,l); t,b=entry(r,j); c=middle(l,r); m=direction(l,r); label=labels[m]
        add([s,t,c,c],a+b+['w'+label])
        for k in range(4):
            add([s,t]+pair(c,k),a+b+[('t'+label if k==m else 'u'+label+labels[k])])
    for k in range(4):
        add([i,i]+pair(j,k),['e'+labels[k]])
        add([j,j]+pair(i,k),['e'+labels[k]])
    return {t for t,n in terms.items() if n%2}
checks=[
(0,3,[0,3,6,6],['wa','a a ta']),
(0,3,[3,3,3,6],['a a wa','a ta','ea']),
(0,3,[0,3,7,8],['uab','d d uca','c c uda']),
(0,4,[1,3,8,8],['b b wa','a a wb','c c ucd']),
(0,1,[2,7,7,7],['a b wa','a d ubc','b d wd']),
(0,3,[2,4,7,8],['c c tb','c c td','b b ucb','d d ucd']),
(0,3,[3,3,5,7],['b b b d','c c c d','d d d d','d']),
(0,3,[2,5,7,7],['a a b b','c d'])]
for n,(i,j,x,expected) in enumerate(checks,1):
    assert coefficient(i,j,x,n>=7)=={' '.join(sorted(term.split())) for term in expected}
print('Eight theta coefficient identities verified.')
