"""Verify the univariate radical and Bézout evidence for the eleven-polarization theorem."""
import json
from pathlib import Path
from functools import reduce
from operator import xor

def mul(a,b):
    if a.bit_length()<b.bit_length():a,b=b,a
    c=0
    while b:
        bit=b&-b
        c ^= a<<(bit.bit_length()-1)
        b-=bit
    return c

def divrem(a,b):
    q=0
    while a.bit_length()>=b.bit_length():
        j=a.bit_length()-b.bit_length()
        a^=b<<j
        q^=1<<j
    return q,a

def exact(a,b):
    q,r=divrem(a,b)
    assert r==0
    return q

def gcd(a,b):
    while b:a,b=b,divrem(a,b)[1]
    return a

def rad(a):
    if a==1:return 1
    # Squarefree part of a: f/gcd(f,f') supplies the odd multiplicities.
    odds=int('10'*((a.bit_length()+1)//2),2)
    d=(a&odds)>>1
    if d:
        g=gcd(a,d)
        f=exact(a,g)
    else:
        g=a;f=1
    # g is a square; sqrt(g) has exactly its prime support.
    gr=int(bin(g)[2:][::-1][::2][::-1],2)
    rg=rad(gr)
    return mul(f,exact(rg,gcd(rg,f)))

def translate(a):
    p=0
    for c in bin(a)[2:]:p=(p<<1)^p^int(c)
    return p

p=Path(__file__).resolve().parents[3]/'base/rows/certificates/theta-eleven.json'
data=json.loads(p.read_text())
rs=list(map(lambda z:int(z,16),data['L_resultants_in_same_order']))
s=int(data['S'],16);den=int(data['denominator_N'],16)
third=exact(mul(mul(rs[2],rs[2]),reduce(mul,[s]*27,1)),reduce(mul,[den]*6,1))
assert third==int(data['R3'],16)
degrees=[n.bit_length()-1 for n in rs[:2]+[third]]
assert degrees==[121104,3944,3540]
h4=(1<<4)|2
g10=sum(1<<j for j in [10,7,5,3,0])
b=rad(reduce(mul,[rad(n) for n in rs[:2]+[third,g10]],1))
b=exact(b,gcd(b,h4))
assert b==int(data['radical_after_excluding_F4'],16) and b.bit_length()==3355
parts=[sum((b>>j&1)<<j for j in range(k,b.bit_length(),3)) for k in range(3)]
five=[b,translate(b),int(bin(b)[2:][::-1],2),parts[0]^parts[2],parts[1]^parts[2]]
coeff=[int(v,16) for v in data['bezout_coefficients_for_one']]
assert reduce(xor,(mul(f,v) for f,v in zip(five,coeff)),0)==1
assert reduce(gcd,five)==1
print('Eliminant degrees',degrees,'reduced radical degree',b.bit_length()-1,'five-term Bezout identity = 1')
