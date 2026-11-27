#!/usr/bin/env python3
"""Record exact statement starts in scratch source PDFs, without exporting text.

Usage: python3 programs/inspect_source_locators.py --attached /abs/work/sources
       --scratch /abs/tmp/source-builds
PDFs and extracted text stay in scratch; only numeric locators and hashes print.
"""
import argparse,hashlib,json,re
from pathlib import Path
import fitz
p=argparse.ArgumentParser();p.add_argument('--attached',type=Path,required=True)
p.add_argument('--scratch',type=Path,required=True);a=p.parse_args()
specs={
 'jiang':{'folder':'jiang_2303.16083','tex':'report.tex','pdf':'report.pdf',
          'url':'https://arxiv.org/abs/2303.16083v1',
          'targets':['Theorem 2.1.','Remark 2.4.','Proposition 6.2.','Theorem 6.3.','Theorem B.5.'],
          'build':'Scratch omission of unused siunitx; unchanged EC metrics, substituted LM outlines.'},
 'bzn':{'folder':'ben-zvi_nevins_math0212094v3','tex':'main.tex','pdf':'main.pdf',
        'url':'https://arxiv.org/abs/math/0212094v3',
        'targets':['Remark 2.7 (','Proposition 2.11.','Theorem 3.11.','Theorem 4.3 (','Remark 4.5.'],
        'build':'Unmodified attached source compiled.'},
 'tz':{'folder':'tonini_zhang_1605.01332v2','tex':'Tannakian_Gerbes.tex','pdf':'Tannakian_Gerbes.pdf',
       'url':'https://arxiv.org/abs/1605.01332v2',
       'targets':['Theorem 6.8.','Lemma 6.10.','Proposition 6.12.','Lemma 6.15.'],
       'build':'Scratch omission of unavailable mathabx, bbm, stmaryrd, mathtext; unchanged EC metrics, substituted LM outlines. Locator aid, not asserted publisher PDF.'}}
results=[]
for key,spec in specs.items():
    src=a.attached/spec['folder']/spec['tex'];pdf=a.scratch/key/spec['pdf']
    doc=fitz.open(pdf);matches=[]
    for target in spec['targets']:
        pages=[]
        for i,page in enumerate(doc):
            if re.search(r'(?:^|\n)'+re.escape(target),page.get_text()):pages.append(i+1)
        matches.append({'statement_start':target.rstrip('. ('),'pages':pages})
    results.append({'key':key,'source_path':str(src),'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),
                    'citation_url':spec['url'],'scratch_pdf_pages':len(doc),'build_qualification':spec['build'],
                    'locators':matches})
print(json.dumps(results,indent=2))
