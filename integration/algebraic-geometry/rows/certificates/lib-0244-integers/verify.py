"""Compare the eleven directed pairing values and their rational norm witnesses."""
import gzip,json,re,sys
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile
def main(nov,dec):
    tex=Path('integration/units/sources/lib-0244/cubic_cassels_tate.tex').read_text()
    txt=tex.split(r'\label{thm:integer-cubic-primary}')[1].split(r'\end{theorem}')[0]
    pat=r'^(\d+)&(\d+)&\\\((\d+),(\d+)\\\)&([12])'
    source={int(d):(int(t),[int(a),int(b)],int(k)) for t,d,a,b,k in re.findall(pat,txt,re.M)}
    assert len(source)==11 and all(d==t*(t-1) for d,(t,*_) in source.items())
    with ZipFile(nov) as z:
        name=next(n for n in z.namelist() if n.endswith('/cubic_integer_twin_pairings_independent.json'))
        one={r['D']:r for r in json.loads(z.read(name))['records']}
    with ZipFile(dec) as z:
        name=next(n for n in z.namelist() if n.endswith('height200_psi_certificate.jsonl.gz'))
        with z.open(name) as raw,gzip.GzipFile(fileobj=raw) as lines:
            two={r['D']:r for r in map(json.loads,lines) if r['D'] in source}
    output=[]
    for d,(lam,classes,exponent) in sorted(source.items()):
        r,v=one[d],two[d];a,b,c=map(F,r['norm_preimage']['xi'])
        assert a**3+d*b**3+d**2*c**3-3*d*a*b*c==classes[0]
        assert r['classes']==classes==v['classes']
        assert sum(x['exponent'] for x in r['local'])%3==exponent==r['pairing_exponent']
        assert v['matrix']==[[0,exponent],[-exponent%3,0]]
        output.append(dict(parameter=lam,D=d,classes=classes,pairing=exponent,novemberSupport=r['support']))
    r=one[2550]
    assert sorted(r['support'])==[2,3,5,17,97]
    assert pow(1217,3,3**8)==40832%3**8 and pow(50,3,97)==40804%97
    assert 3**32%97==35 and pow(35,-1,97)==61
    return output
if __name__=='__main__':print(json.dumps(main(*sys.argv[1:]),indent=2))
