"""Recompute the finite class-group quotient witnesses of AC-G184, G197, G199 and G201.
cypari with PARI/GP is required. The flag-one receipt certifies generation by
the stated factor base. It suffices to exclude a prime not dividing the quotient.
"""
import json
from pathlib import Path
from cypari import pari
base=Path(__file__).resolve().parent
pari.allocatemem(160_000_000,720_000_000,silent=True)
pari('default(realprecision,100);setrand(269)')
def compositum(poly, right):
    return 'polresultant('+poly+','+right+',y)'
rc='y^3+y^2-2*y-1'
fields=[]
def add(label, polynomial, expected, slots):
    fields.append((label,polynomial,expected,slots))
add('seven-real-cubic-minus3',compositum(rc,'(x-y)^2+3'),[],[115])
add('seven-cyclotomic-sqrt2',compositum('polcyclo(7,y)','(x-y)^2-2'),[2],[141])
add('real-conductor84','x^12-11*x^10+44*x^8-78*x^6+60*x^4-16*x^2+1',[],[179])
for d in (6,14):add('real-seven-sqrt'+str(d),compositum(rc,'(x-y)^2-'+str(d)),[],[179])
for d,e in zip([2,3,7,42,5,10,15,30,35,70,105,210],[0,0,0,1,0,1,1,1,1,1,1,2]):
    slots=[187]+({2:[141],42:[179]}.get(d,[]))
    add('real-seven-sqrt'+str(d),compositum(rc,'(x-y)^2-'+str(d)),[2]*e,slots)
for a,e in zip([1,2,3,6,7,14,21,42],[0,0,0,1,0,1,2,2]):
    add('real-seven-quartic-'+str(a),compositum(rc,f'(x-y)^4-{5*a}*(x-y)^2+{5*a*a}'),[2]*e,[187])
for label,formula,expected,slots in fields:
    p=pari(formula)
    assert p.polisirreducible()==1
    b=p.bnfinit(1)
    cyc=list(map(int,b.bnf_get_cyc()))
    assert cyc==expected,(label,cyc,expected)
    assert b.bnfcertify(1)==1,label
    result={'field':label,'chapter_ordinals':slots,'polynomial':str(p),'discriminant':int(p.nfdisc()),'class_quotient_cyclic_factors':cyc,'bnfcertify_flag1':1,'pari':str(pari('version()'))}
    print(json.dumps(result),flush=True)
