"""Count affine-support stabilizers by enumerating signed adjoints over Z/N."""
from itertools import product
from math import gcd

def signed_adjoint(a, b, c, d, modulus):
    return tuple(x % modulus for x in (
        a*d+b*c, -a*c, b*d, -2*a*b, a*a, -b*b, 2*c*d, -c*c, d*d
    ))

def apply(matrix, point, modulus):
    return tuple(sum(matrix[3*i+j]*point[j] for j in range(3)) % modulus for i in range(3))

for modulus, expected in [(9, (648,18,4,18,1)), (15, (1440,30,8,18,1))]:
    group = {signed_adjoint(a,b,c,d,modulus) for a,b,c,d in product(range(modulus), repeat=4)
             if (a*d-b*c) % modulus in (1,modulus-1)}
    v0, v1, v2 = (0,modulus-1,0), (0,0,1), (1,modulus-1,1)
    def on_line(v):
        return v[0]==0 and (v[2]-v[1]-1) % modulus==0
    def on_plane(v):
        return (v[2]-v[0]-v[1]-1) % modulus==0
    counts = [0]*4
    for g in group:
        u,v,w = (apply(g, p, modulus) for p in (v0,v1,v2))
        point = u==v0
        line = on_line(u) and on_line(v)
        plane = all(on_plane(t) for t in (u,v,w))
        for i,hit in enumerate((point,line,plane,point and line and plane)):
            counts[i] += hit
    outcome=(len(group),*counts)
    assert outcome==expected, (modulus,outcome)
    print(f"N={modulus}: |H|={len(group)}; stabilizer orders for the point, line, plane and full flag: {counts}.")
