"""Check complete canonically normalized positive sets against the independent census."""
from pathlib import Path
import hashlib,sys,json,subprocess
p=Path(__file__).resolve().parent
o=Path(sys.argv[1])
sys.path.insert(0,str(p.parent/'monoid-audit'))
from rees_ideal_counts import ideal,group,relabel
ds=json.loads((p.parent/'monoid-audit/band_digests.json').read_text())
result={}
for n in range(5,11):
 d=p/'replayed' if n<9 else o
 tsv=sorted(d.glob(f'r*_n{n}.positive.tsv'))
 b=b''.join(f.read_bytes() for f in tsv)
 run=subprocess.run([str(o/'normalize')],input=b,capture_output=True,check=True)
 ws=run.stdout.decode().splitlines()
 if n>=9:
  every=json.loads((p/'replayed/source10_c2_rees.json').read_text())
  for bit in (0,1):
   if n==9:old=[(p/'replayed'/f'c2_rees_{bit}.table.tsv').read_text().strip()]
   else:old=[c['canonical_table'] for c in every['classes'] if c['sandwich_bit']==bit and c['H2_Q']]
   for word in old:
    orig=[[int(x) for x in word[i*n:(i+1)*n]] for i in range(n)]
    perm=(8,)+tuple(range(8))+((9,)if n==10 else ())
    rewritten=relabel(orig,perm)
    if n==10:rewritten=min(relabel(rewritten,q+(8,9))for q in group(ideal(bit)))
    ws.append(''.join(str(v)for row in rewritten for v in row))
 assert len(ws)==len(set(ws))==ds[str(n)]['count']
 sha=hashlib.sha256(('\n'.join(sorted(ws))+'\n').encode()).hexdigest()
 assert sha==ds[str(n)]['sha256_sorted_rows_ascii_one_line_per_multiplication_word'],(n,sha)
 result[n]={'count':len(ws),'sha256_common_normalization':sha,'original_vs_independent_set_equal':True,'source_files':{f.name:hashlib.sha256(f.read_bytes()).hexdigest()for f in tsv}}
print(json.dumps(result,indent=2))
