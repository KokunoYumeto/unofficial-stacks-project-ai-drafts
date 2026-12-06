"""Finite tests in the subcategory of F2-vector spaces on dimensions 0 and 1."""
from itertools import product
from functools import lru_cache
import json

@lru_cache(None)
def hom(a, b):
    return (0, 1) if a and b else (0,)

def ident(a):
    return a

def stage(n, a, b, marking):
    for middle in product(range(2), repeat=2*n-1):
        objects = (a,) + middle + (b,)
        choices = []
        for j, (u,v) in enumerate(zip(objects, objects[1:])):
            if j % 2:
                choices.append(hom(u,v))
            else:
                choices.append([h for h in hom(v,u) if marking == 'all' or
                                (v==u and (h==ident(u) or marking=='endomorphisms'))])
        for arrows in product(*choices):
            yield objects, arrows

def nat(p, q):
    s, f = p
    t, g = q
    assert (s[0],s[-1])==(t[0],t[-1])
    answer=0
    for coordinates in product(*(hom(a,b) for a,b in zip(s[1:-1],t[1:-1]))):
        components=(ident(s[0]),)+coordinates+(ident(s[-1]),)
        if all((components[j+1]*f[j] == g[j]*components[j]) if j%2 else
               (components[j]*f[j] == g[j]*components[j+1]) for j in range(len(f))):
            answer+=1
    return answer

def main():
    n_initial=n_terminal=n_reindex=0
    counts={}
    for w in ('identities','endomorphisms','all'):
        for n,a,b in product((1,2),range(2),range(2)):
            objects=list(stage(n,a,b,w))
            counts[f'{w}/{n}/{a}/{b}']=len(objects)
            if a==0:
                initial=((0,)*(2*n)+(b,),(0,)*(2*n))
                assert initial in objects
                for p in objects:
                    assert nat(initial,p)==1
                    n_initial+=1
            if b==0:
                terminal=((a,a)+(0,)*(2*n-1),(ident(a),)+(0,)*(2*n-1))
                assert terminal in objects
                for p in objects:
                    assert nat(p,terminal)==1
                    n_terminal+=1
            z=((a,a)+(b,)*(2*n-1),(ident(a),0)+(ident(b),)*(2*n-2))
            assert z in objects
            if n==1:
                padded=(z[0]+(b,b),z[1]+(ident(b),ident(b)))
                assert padded in list(stage(2,a,b,w))
                n_reindex+=1
    print(json.dumps(dict(stage_sizes=counts,initial_arrows=n_initial,
                          terminal_arrows=n_terminal,pointed_transitions=n_reindex),indent=2))

if __name__=='__main__':
    main()
