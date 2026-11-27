#!/usr/bin/env python3
"""Map installed EC metrics to Latin Modern outlines in scratch only.

Documented source-locator fallback when cm-super is absent. Preserves EC TFM
metrics and TeX font sizes but substitutes glyph outlines. The resulting PDF
is a locator aid, not asserted to be the publisher's PDF. Never return the map.
Usage: python3 programs/add_scratch_ec_outline_aliases.py /abs/scratch/runtime
"""
import argparse,json,re
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('runtime',type=Path);a=p.parse_args()
mapfile=a.runtime/'maps/pdftex.map'
lm=Path('/usr/share/texmf/fonts/map/dvips/lm/lm-ec.map')
lines={line.split()[0]:line for line in lm.read_text().splitlines()
       if line.strip() and not line.startswith('%')}
families={'ecrm':'lmr','ecbx':'lmbx','ecti':'lmri','ecsl':'lmro','eccc':'lmcsc',
          'ecbi':'lmbxi','ecbl':'lmbxo','ecss':'lmss','ecsi':'lmsso','ecsx':'lmssbx',
          'ectt':'lmtt','ecit':'lmtti','ecst':'lmtto','ecui':'lmu'}
existing={line.split()[0] for line in mapfile.read_text().splitlines() if line.strip()}
added=[]
for tfm in sorted(Path('/usr/share/texlive/texmf-dist/fonts/tfm/jknappen/ec').glob('*.tfm')):
    match=re.fullmatch(r'([a-z]+)([0-9]{4})',tfm.stem)
    if not match:continue
    family,size=match.groups()
    if family not in families or tfm.stem in existing:continue
    prefix='ec-'+families[family]
    candidates=[]
    for key in lines:
        m=re.fullmatch(re.escape(prefix)+r'(\d+)',key)
        if m:candidates.append((abs(int(m.group(1))-int(size)/100),key))
    if not candidates:continue
    key=min(candidates)[1]
    added.append(tfm.stem+' '+lines[key].split(' ',1)[1])
with mapfile.open('a') as f:
    f.write('\n% Scratch-only EC metric / Latin Modern outline aliases.\n')
    f.write('\n'.join(added)+'\n')
print(json.dumps({'added_entries':len(added),'metrics':'unchanged installed EC TFM',
                  'outlines':'substituted installed Latin Modern Type1',
                  'map':str(mapfile)},indent=2))
