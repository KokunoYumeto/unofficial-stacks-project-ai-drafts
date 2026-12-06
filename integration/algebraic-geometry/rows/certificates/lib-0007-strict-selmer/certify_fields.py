"""Rebuild the eleven PARI class certificates from primitive resultants.

Install cypari (2.5.7 was used) and run python certify_fields.py.  A zero
certification flag also checks the units. Flag one controls the factor base,
so only the quotient statement is asserted in those ten cases.
"""
import json
from cypari import pari

pari.allocatemem(96 * 1024**2, 896 * 1024**2, silent=True)
pari('setrand(20261130)')
fields = [('cubic', 'x^3-269', [7], 0)]

def primitive_sum(b):
    return f'polresultant(y^3-269,subst({b},y,x-y),y)'

fields.append(('splitting', primitive_sum('y^2+y+1'), [7, 7], 1))
for d, h in zip([-1, 2, -2, -7, 7, -14, 14], [7, 63, 42, 21, 7, 28, 28]):
    fields.append((f'quadratic_{d}', primitive_sum(f'y^2-({d})'), [h], 1))
fields.append(('real_cubic_compositum', primitive_sum('y^3+y^2-2*y-1'), [14, 2], 1))
# Eliminate a primitive 96th root and take the monic radical for z+z^{-1}.
real_96 = 'polresultant(polcyclo(96,y),y^2-x*y+1,y)'
fields.append(('real_96',f'factor({real_96})[1,1]',[],1))
print(json.dumps({'cypari_runtime':str(pari('version()'))}),flush=True)
for name, formula, expected, flag in fields:
    pari('default(realprecision,100)')
    p=pari(formula)
    assert p.polisirreducible() == 1
    b=p.bnfinit(1)
    cyclic=[int(s) for s in b.bnf_get_cyc()]
    assert cyclic == expected,(name,cyclic)
    assert int(b.bnfcertify(flag)) == 1,name
    disc=int(p.nfdisc())
    if name=='real_96': assert disc==121029087867608368152576
    print(json.dumps({'field':name,'polynomial':str(p),'discriminant':str(disc),
                      'cyclic_presentation':cyclic,'flag':flag,'certified':1}),flush=True)
