"""Recompute mod-37 Kummer tests in every odd weight class, with no dependencies."""
from math import isqrt
from pathlib import Path
import json

p, q = 37, 5477
assert all(q % divisor for divisor in range(2, isqrt(q)+1))
assert q-1 == 4*p*p
g = next(value for value in range(2,q) if all(pow(value,(q-1)//d,q)!=1 for d in (2,p)))
root = pow(g,(q-1)//p,q)
assert root!=1 and pow(root,p,q)==1
logs = {pow(root,k,q): k for k in range(p)}
witnesses=[]
for m in range(1,36,2):
    value=1
    for a in range(1,p):
        value=value*pow(1-pow(root,a,q),pow(a,m-1,p),q)%q
    symbol=pow(value,(q-1)//p,q)
    assert symbol!=1, (m,value)
    witnesses.append({'odd_weight_mod_36':m,'unit_residue':value,'power_symbol':symbol,'log_to_root':logs[symbol]})
assert witnesses[0]['unit_residue']==37
path=Path(__file__).with_name('soule37-certificate.json')
path.write_text(json.dumps({'p':p,'q':q,'primitive_root_of_q':g,'root_order_37':root,'rows':witnesses},indent=2)+'\n')
print(f'{len(witnesses)} of 18 odd residues have nontrivial symbols mod {q}; g={g}, r={root}.')
print([w['log_to_root'] for w in witnesses])
