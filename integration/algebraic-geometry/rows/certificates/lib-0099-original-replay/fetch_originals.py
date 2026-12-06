"""Fetch and check only the named original inputs into a caller-specified research directory."""
from pathlib import Path
import hashlib,json,sys,urllib.request,concurrent.futures
D=Path(__file__).resolve().parent
manifest=json.loads((D/'provenance.json').read_text())
dest=Path(sys.argv[1]);dest.mkdir(parents=True,exist_ok=True)
def one(entry):
    r=entry['file'];path=dest/r;path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists() and hashlib.sha256(path.read_bytes()).hexdigest()==entry['sha256']:return
    url=f"https://raw.githubusercontent.com/{manifest['repository']}/{manifest['commit']}/{manifest['root']}{r}"
    content=urllib.request.urlopen(url,timeout=60).read()
    assert len(content)==entry['bytes'] and hashlib.sha256(content).hexdigest()==entry['sha256']
    assert hashlib.sha1(f'blob {len(content)}\0'.encode()+content).hexdigest()==entry['git_blob']
    path.write_bytes(content)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:list(ex.map(one,manifest['members']))
print(len(manifest['members']),'authenticated original members')
