"""Cross the independently calculated marked local exponents with the December rank records."""
from collections import Counter
from pathlib import Path
from zipfile import ZipFile
import gzip,json,sys
read=lambda s:json.loads(s)
by_d=dict(read(Path('integration/rows/certificates/lib-0244-cubic/marked_indices.json').read_text())['perModel'])
with ZipFile(sys.argv[1]) as archive:
    def rows(kind):
        name=next(n for n in archive.namelist() if n.endswith('height200_'+kind+'.jsonl.gz'))
        with archive.open(name) as raw,gzip.GzipFile(fileobj=raw) as f:
            yield from map(read,f)
    selected={r['D'] for r in rows('points_certificate') if r['rank_lower']==1}
    bins=Counter();mins=Counter();marks=0
    for rec in rows('spaces'):
        d=rec['D']
        if d not in selected:continue
        v=by_d[d];k,num=map(int,v.split('='))
        bins[k]+=1;marks+=num
        if rec['s_phi']+rec['s_psi']==2:mins[k]+=1
    assert [bins[k] for k in range(4)]==[3424,328,77,30]
    assert [mins[k] for k in range(4)]==[1601,192,55,20]
    assert marks==15582 and len(selected)==3859
    for d,k in [(51,1),(205,2),(826,3)]:assert by_d[d].startswith(str(k)+'=')
print(json.dumps({'models':len(selected),'parameters':marks,'orders':[1,3,9,27],'all':[bins[k] for k in range(4)],'minimal':[mins[k] for k in range(4)]}))
