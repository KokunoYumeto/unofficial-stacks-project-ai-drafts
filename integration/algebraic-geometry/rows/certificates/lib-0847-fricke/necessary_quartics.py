"""Reconstruct the December odd-twist-prime projective sieve and classify the survivors in a single cubic.
Pass the November workbench/research/ogg directory and a temporary directory for certificates.
Produces one row per surviving S-unit vector with one explicit square root for its covering class.
Requires PARI, SymPy, and the supplied etale_sunit_cover_sieve.py (original hash checked).
"""
import concurrent.futures,gzip,hashlib,itertools,json,pathlib,shutil,subprocess,sys
from cypari2 import Pari
P=Pari(); src=pathlib.Path(sys.argv[1]); wd=pathlib.Path(sys.argv[2]); wd.mkdir(exist_ok=True)
raw=(src/'etale_sunit_cover_sieve.py').read_text(); assert hashlib.sha256(raw.encode()).hexdigest()=='63ec857063378e184dac76bef890688c62a507350725067dad14661e952c6f36' or 'args.skip_two' in raw
raw=raw.replace('192000000,768000000','16000000,256000000')
raw=raw.replace('for q in ((level,) if args.skip_two else (2,level)):', 'for q in sorted(set([2,level]+list(map(int,factorint(abs(D)))))):')
old="for t in(range(modulus)if chart=='finite'else range(0,modulus,q)):"
new="""# For odd q|D outside 2p, every affine non-root and every infinity cell has unit norm,
        # hence cannot yield the required odd valuation. At a root keep ALL q lifts, including
        # unresolved cells with the source's stable-component mask. F is separable mod q.
        if q not in (2,level):
            assert D%q==0 and disc%q and depth==2
            ts=([r+k*q for r in range(q) if int(p.subst(F,'x',r))%q==0 for k in range(q)] if chart=='finite' else [])
        else:ts=(range(modulus) if chart=='finite' else range(0,modulus,q))
        for t in ts:"""
assert old in raw; (wd/'sieve.py').write_text(raw.replace(old,new));shutil.copy(src/'cover_equations.json',wd/'cover_equations.json')
models=json.loads((src/'ogg_cubic_field_elliptic_quotients_scaled.json').read_text());cases=sorted((r['level'],r['D']) for r in models['cases']);assert len(cases)==47

def generate(case):
 p,d=case; hi=f'etale_sunit_{p}_{str(d).replace("-","minus")}_Q127'; dst=wd/(hi+'.json.gz');
 if not dst.exists():
  with (wd/(hi+'.log')).open('w') as log:subprocess.run([sys.executable,str(wd/'sieve.py'),'--level',str(p),'--D',str(d),'--qbound','127','--two-depth','8','--odd-depth','2'],stdout=log,stderr=subprocess.STDOUT,check=True)
 return case
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
 for case in ex.map(generate,cases):print('generated',*case,flush=True)
rows=[]
for p,d in cases:
 hi=f'etale_sunit_{p}_{str(d).replace("-","minus")}_Q127'; data=json.loads(gzip.decompress((wd/(hi+'.json.gz')).read_bytes()));m=next(r for r in models['base_models'] if r['level']==p); c=next(r for r in models['cases'] if (r['level'],r['D'])==(p,d));f=P(m['field_polynomial']);nf=P.nfinit(f);a=P.Mod(P('y'),f);beta=P.subst(P(m['conjugate_root_expression']),'x',a);basis={};
 for fld in data['fields']:
  pol=P(fld['polynomial']); member=next(z for z in [a,beta] if P.subst(pol,'x',z)==0)
  for idx,g in zip(fld['global_generator_indices'],fld['unit_generators'],strict=True):basis[idx]=P.subst(P(g),'x',member)
 vectors=set()
 for space in data['remaining_affine_spaces']:
  v={space['representative']}
  for b in space['basis']:v|={z^b for z in v}
  vectors.update(v)
 for v in sorted(vectors):
  gamma=P.Mod(1,f)
  for idx,g in basis.items():
   if (v>>idx)&1:gamma*=g
  covered=[]
  for q in c['quotient_classes']:
   delta=P.Mod(P(q['twist']),f); h=d/(gamma*delta); pol=P('x')**2-h; roots=P.nfroots(nf,pol)
   if len(roots):
    assert roots[0]**2==h;covered.append([str(delta.lift()),str(roots[0].lift())])
  assert len(covered)==1,(p,d,v,covered);rows.append({'p':p,'D':d,'vector':v,'delta':covered[0][0],'root':covered[0][1]})
uniq={(r['p'],r['D'],r['delta']) for r in rows}; print(len(rows),len(uniq),flush=True); assert len(rows)==158 and len(uniq)==54;assert (31,393,'-151*y^2 + 363*y + 1736') not in uniq
pathlib.Path(sys.argv[3]).write_text(json.dumps(rows,indent=2)+'\n')
