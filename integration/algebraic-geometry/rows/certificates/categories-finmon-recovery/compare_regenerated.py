"""Compare released FINMON producers with independent checked evidence."""
from itertools import permutations
from pathlib import Path
import hashlib,json,sys
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'monoid-audit'))
from rees_act_counts import acts
R=p/'replayed'
old=json.loads((p.parents[2]/'base/rows/certificates/small-monoids-and-connected-categories.json').read_text())
result={'monoids':{},'acts':{}}
for n in range(1,6):
 words=[r.split('\t')[0] for r in (R/f'n{n}.canonical.tsv').read_text().splitlines()[1:]]
 assert words==sorted(set(words))
 digest=hashlib.sha256(''.join(w+'\n' for w in words).encode()).hexdigest()
 assert digest==old['orders'][str(n)]['sha256_sorted_ordinary_words']
 result['monoids'][str(n)]={'ordinary':len(words),'sha256_sorted_ordinary_words':digest,'previous_RESIDUE_receipt_agrees':True}
for bit in (0,1):
 for n in (4,5):
  stem=f'c2_rees_{bit}_s{n}'
  hist=json.loads((R/(stem+'.json')).read_text())['normal_forms']
  canonical=[]
  for rec in hist:
   maps=rec['maps']
   canonical.append(tuple(tuple(maps[j]) for j in (1,3,5,2)))
  all_lifts=set()
  for pmt in permutations(range(n)):
   inv=sorted(range(n),key=pmt.__getitem__)
   for act in canonical:all_lifts.add(tuple(tuple(pmt[m[i]] for i in inv) for m in act))
  independent=acts(n,bit)
  assert all_lifts==independent
  recv=json.loads((R/(stem+'.verified.json')).read_text())
  digest=hashlib.sha256((R/(stem+'.rights.tsv')).read_bytes()).hexdigest()
  assert digest==recv['right_input_sha256']
  result['acts'][stem]={'classes':len(hist),'all_labelled_acts':len(all_lifts),'literal_tuple_sets_equal':True,'sha256_regenerated_input':digest}
print(json.dumps(result,indent=2))
