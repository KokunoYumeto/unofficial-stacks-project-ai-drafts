"""Compare the unfiltered two-sided targets of orders 8 and 9."""
from pathlib import Path
import hashlib,sys,json,subprocess,tempfile
p=Path(__file__).resolve().parent;o=Path(sys.argv[1]);audit=p.parent/'monoid-audit'
subprocess.run(['g++','-std=c++17','-O3',str(audit/'band_tables.cpp'),'-o',str(o/'band_tables')],check=True)
proof={}
for n in (8,9):
 src=p/'replayed' if n==8 else o
 tsv=sorted(src.glob(f'r*_n{n}.all.tsv'))
 data=b''.join(f.read_bytes() for f in tsv);orig=subprocess.run([str(o/'normalize')],input=data,capture_output=True,check=True).stdout.splitlines()
 families=subprocess.run([sys.executable,str(audit/'band_families.py'),str(n)],capture_output=True,check=True).stdout.splitlines()
 # The fourth column controls only word emission and a separate positive-total statistic.
 families=[x.split() for x in families]; inp=b'\n'.join(b' '.join(f[:3]+[b'1']+f[4:]) for f in families)+b'\n'
 independent=subprocess.run([str(o/'band_tables'),'words'],input=inp,capture_output=True,check=True).stdout.splitlines()
 matches=[f.split()[-1] for f in independent if f.startswith(b'word ')]
 assert sorted(matches)==sorted(orig)
 if n==9:
  from importlib import import_module
  sys.path.insert(0,str(audit));mod=import_module('rees_ideal_counts')
  for bit in (0,1):
   # The two band-free C2 ideals with identity adjoined were compared in compare_positive.py.
   I=mod.ideal(bit);t=[row+[i]for i,row in enumerate(I)]+[list(range(9))]
   word=''.join(str(x) for row in t for x in row).encode()
   orig.append(word);matches.append(word)
 assert len(orig)==len(set(orig))==(1205 if n==8 else 21920)
 proof[n]={'word_count':len(orig),'complete_target_sets_equal':True,'canonical_sha256':hashlib.sha256(b'\n'.join(sorted(orig))+b'\n').hexdigest()}
print(json.dumps(proof,indent=2))
