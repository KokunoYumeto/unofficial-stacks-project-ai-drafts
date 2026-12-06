"""Run the historical PC presentation under GAP and compare its independently obtained values."""
from pathlib import Path
import hashlib,json,re,shutil,subprocess,sys,tempfile
def sha(b):return hashlib.sha256(b).hexdigest()
def check(src,stdout):
    target=src/'check_source_centralizer_affine_verified.out';expected=target.read_bytes()
    def norm(x):return x.replace(b'\r\n',b'\n')
    assert norm(expected)==norm(stdout)
    txt=re.sub(r'\\\r?\n','',stdout.decode())
    pcs=re.search(r'WITNESS PC COORDINATES:\s*\[([^\]]+)\]',txt).group(1)
    vec=[int(k) for k in pcs.split(',')]
    size=[int(x) for x in re.findall(r'CENTRALIZER: order=([0-9]+)',txt)]
    image=[int(x) for x in re.findall(r'image order=([0-9]+)',txt)]
    assert len(vec)==39 and size==[294912,18432] and image==[2,1] and 'ALL PURE-CENTRALIZER IMAGE TESTS COMPLETED' in txt
    names=['check_source_centralizer_affine.g','check_central_certificate_replay.g','check_source_centralizer_affine_verified.out']
    return dict(input_sha256={k:sha((src/k).read_bytes()) for k in names},historical_stdout_sha256=sha(expected),new_stdout_sha256=sha(stdout),lf_normalized_sha256=sha(norm(stdout)),group_order=9393093476352,centralizer_orders=size,A4_image_orders=image,odd_witness_pc_vector=vec,GAP_version='4.14.0',verified=['relative PC presentation consistent','source generators and order','positive lift automorphism bijective','both frame equalities','derived-pure correction','fixed odd vector pure and centralizes involution','odd vector has prescribed A4 image'])
if __name__=='__main__':
    source=Path(sys.argv[1]);gap=sys.argv[2] if len(sys.argv)>2 else 'gap'
    if gap=='--read-run':output=Path(sys.argv[3]).read_bytes()
    else:
        with tempfile.TemporaryDirectory() as temp:
            wd=Path(temp);t=wd/'work/centralizer_code';t.mkdir(parents=True)
            for n in ('check_source_centralizer_affine','check_central_certificate_replay'):shutil.copyfile(source/(n+'.g'),t/(n+'.g'))
            output=subprocess.check_output([gap,'-q','-b','-A','-m','12m','-o','96m','-K','120m',*sys.argv[3:],'work/centralizer_code/check_source_centralizer_affine.g'],cwd=wd)
    print(json.dumps(check(source,output),sort_keys=True,indent=2))
