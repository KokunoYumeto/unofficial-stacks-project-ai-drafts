"""Recover the original per-orbit exact twisted modular symbols in its archived basis.
Usage: python original_symbol_coordinates.py research/ogg central_reconstruction.tsv result.jsonl
Uses PARI to evaluate each of the archived basis columns on the p+1 Manin paths.
The original expensive per-rational-path call is then replaced by exact addition.
"""
import sys,subprocess,tempfile,pathlib,json,csv
from fractions import Fraction
try:
 from cypari2 import Pari
 P=Pari()
except ImportError:
 from cypari import pari as P
R=pathlib.Path(sys.argv[1]);basis=json.loads((R/'modular_symbol_bases.json').read_text());ref={(int(z['level']),int(z['discriminant'])):int(z['all_central_values_nonzero']) for z in csv.DictReader(open(sys.argv[2]),delimiter='\t')};keys=sorted(ref);X=pathlib.Path(__file__).with_name('manin_paths.cpp'); inf=P('oo')
with tempfile.TemporaryDirectory() as tmp:
 tool=pathlib.Path(tmp)/'paths';subprocess.run(['g++','-std=c++17','-O2',str(X),'-o',str(tool)],check=True);vectors=subprocess.check_output([str(tool)],input=''.join(f'{p} {d}\n' for p,d in keys),text=True).splitlines()
maps={};direct={}
for r in basis:
 p,s,i=r['level'],r['sign'],r['orbit'];M=P.msinit(p,2,s);cols=[P.Col([P(v) for v in c]) for c in r['basis_columns']];assert all(P.msissymbol(M,c) for c in cols); vecs=[]
 for col in cols:
  vals=[P.mseval(M,col,P([P(0),inf] if j==0 else [P(0),P(1)/j] if j<p else [inf,P(0)])) for j in range(p+1)];vecs.append([Fraction(str(v)) for v in vals]);
 maps.setdefault((p,s),[]).append((i,r['hecke_charpolys'],vecs));direct[(p,s,i)]=(M,cols)
with open(sys.argv[3],'w') as out:
 for raw in vectors:
  p,d,*weights=map(int,raw.split());sign=1 if d>0 else -1;orbitrows=[]
  for i,h,vs in maps[p,sign]:
   ans=[sum(c*w for c,w in zip(v,weights) if w) for v in vs];yes=any(ans)
   if d in (1,-3,-4,5,-7,8,17,-19):
    M,cols=direct[p,sign,i];m=abs(d);expected=[str(P.mseval(M,c,P([P(0),inf]))) if d==1 else str(sum(P.kronecker(d,a)*P.mseval(M,c,P([P(a)/m,inf])) for a in range(m))) for c in cols];assert list(map(str,ans))==expected,(p,d,i,ans,expected)
   orbitrows.append(dict(orbit=i,hecke_charpolys=h,functional_values=list(map(str,ans)),all_conjugate_central_values_nonzero=yes))
  allnonzero=all(z['all_conjugate_central_values_nonzero'] for z in orbitrows);assert allnonzero==ref[p,d]
  row=dict(level=p,fundamental_discriminant=d,sign=sign,orbits=orbitrows,all_central_values_nonzero=allnonzero,arithmetic='exact rational modular symbols');out.write(json.dumps(row)+'\n')
print('reconstructed',len(keys),'signed level/discriminant rows in archived orbit bases')
