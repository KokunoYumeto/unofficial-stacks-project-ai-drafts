#!/usr/bin/env python3
"""Merge the four actually audited literature tables; build atomic source inventory.

Run from the task workspace:
  python STACKS_EXT_01_LIBRARY_final/programs/merge_literature.py

The explicit atom/row specifications below are editorial decisions checked in the
source passages, not an automatic inference of mathematical implication. Sources
and extracted text remain outside the deliverable directory.
"""
from __future__ import annotations
import csv
import hashlib
import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve()
OUT = HERE.parent.parent
WORKSPACE = OUT.parent
REV = OUT / 'reviews'
RUN = 'STACKS_EXT_01_LIBRARY'
DATE = '2026-11-28'
REL = {
    'same': 'the same result',
    'special': 'a special case of the unit',
    'general': 'a generalization of the unit',
    'proof': 'a step of the unit’s proof',
    'context': 'the same question in another setting',
}
ALIASES = {'BerthelotOgus': 'BerthelotOgus1978'}
TABLES = ['root', 'core', 'frobenius', 'singular']

CITATION_BASE = {
    'GrothendieckNotes': 'Grothendieck (1966), Lettre Tate (mai 66) (Cristaux), Montpellier archive, cote 6',
    'Grothendieck1968': 'Grothendieck (1968), Crystals and the de Rham cohomology of schemes',
    'EGAFour1967': 'Grothendieck and Dieudonné (1967), EGA IV, quatrième partie',
    'Berthelot1974': 'Berthelot (1974), Cohomologie cristalline des schémas de caractéristique p > 0',
    'BerthelotOgus1978': 'Berthelot and Ogus (1978), Notes on crystalline cohomology',
    'SaavedraRivano1972': 'Saavedra Rivano (1972), Catégories Tannakiennes, Lecture Notes in Mathematics 265',
    'NarvaezMacarro2009': 'Narváez Macarro (2009), Hasse–Schmidt derivations, divided powers and differential smoothness',
    'EsnaultShiho2018': 'Esnault and Shiho (2018), Convergent isocrystals on simply connected varieties',
    'Illusie1976': 'Illusie (1976), Cohomologie cristalline (d’après P. Berthelot), Bourbaki exposé 456',
    'BhattDeJong2011': 'Bhatt and de Jong (2011), Crystalline cohomology and de Rham cohomology',
    'SGAOne1971': 'Grothendieck and Raynaud (1971), SGA 1, Exposé VIII',
    'Vistoli2005': 'Vistoli (2005), Grothendieck topologies, fibered categories and descent theory',
    'Grothendieck1966': 'Grothendieck (1966), On the de Rham cohomology of algebraic varieties',
    'Hartshorne1975': 'Hartshorne (1975), On the de Rham cohomology of algebraic varieties',
    'Ogus1975': 'Ogus (1975), Cohomology of the infinitesimal site',
    'KatzOda1968': 'Katz and Oda (1968), On the differentiation of de Rham cohomology classes with respect to parameters',
    'Fiorot2011': 'Fiorot (2011), Differential complexes and stratified pro-modules',
    'Shiho2000': 'Shiho (2000), Crystalline fundamental groups I',
    'Liu2025': 'Liu (2025), Infinitesimal cohomology and singular cohomology',
    'Jiang': 'Jiang (2023), The derived ring of differential operators',
    'BhattCompletions2012': 'Bhatt (2012), Completions and derived de Rham cohomology',
    'BhattPadic2012': 'Bhatt (2012), p-adic derived de Rham cohomology',
    'Gieseker1975': 'Gieseker (1975), Flat vector bundles and the fundamental group in non-zero characteristics',
    'DosSantos2007': 'dos Santos (2007), Fundamental group schemes for stratified sheaves',
    'Berthelot2010': 'Berthelot (2010), A note on Frobenius divided modules in mixed characteristics',
    'Berthelot2012': 'Berthelot (2012), A note on Frobenius divided modules in mixed characteristics',
    'Katz1970': 'Katz (1970), Nilpotent connections and the monodromy theorem: applications of a result of Turrittin',
    'Seshadri1959': 'Seshadri (1959), L’opération de Cartier. Applications',
    'Berthelot1996': 'Berthelot (1996), D-modules arithmétiques I',
    'Mesablishvili': 'Mesablishvili (2000), Pure morphisms of commutative rings are effective descent morphisms for modules—a new proof',
    'BenZviNevins': 'Ben-Zvi and Nevins (2004), Cusps and D-modules',
    'ToniniZhang': 'Tonini and Zhang (2019), Algebraic and Nori fundamental gerbes',
    'EsnaultSrinivas2016': 'Esnault and Srinivas (2016), Simply connected varieties in characteristic p > 0',
    'LangerZhang2025': 'Langer and Zhang (2025), F-divided bundles on normal F-finite schemes',
    'Yang2021': 'Yang (2021), On the derived ring of differential operators on a singularity',
    'JeffriesEtAl2026': 'Jeffries, Mallory, Miller, Pollitz, and Quinlan-Gallego (2026), Dg models for derived differential operators',
    'Stacks': 'The Stacks Project, attached commit a04446e',
}
VERSIONS = {
    'GrothendieckNotes': 'Supplied transcription of manuscript pp. 4–5, cote 6 images 6–7; archival scan not independently inspected',
    'Grothendieck1968': 'Published 1968 chapter, supplied scan; original pagination',
    'EGAFour1967': 'Published EGA IV-4 (1967), supplied French LaTeX edition; original-page markers',
    'Berthelot1974': 'Published LNM 407 (1974), supplied two-pages-per-image scan; printed pagination',
    'BerthelotOgus1978': 'Published 1978 book, supplied PDF; section-page numbering',
    'SaavedraRivano1972': 'Published Springer LNM 265 (1972), complete book scan from Columbia; printed pagination, not the distinct BSMF 1972 summary article',
    'NarvaezMacarro2009': 'Published AIF 59(7) (2009), pp. 2979–3014',
    'EsnaultShiho2018': 'Published AIF 68(5) (2018), pp. 2109–2148; published equation numbering',
    'Illusie1976': 'Published Bourbaki proceedings (1976), exposé delivered November 1974; printed pp. 53–60',
    'BhattDeJong2011': 'arXiv:1110.5001v1; manuscript pagination',
    'SGAOne1971': 'Original 1971 pagination in supplied English LaTeX and French 2003 edition',
    'Vistoli2005': 'arXiv:math/0412512v4 author manuscript; manuscript pagination, not book pagination',
    'Grothendieck1966': 'Published PMIHES 29 (1966), pp. 95–103',
    'Hartshorne1975': 'Published PMIHES 45 (1975), pp. 5–99',
    'Ogus1975': 'Published ASENS 8(3) (1975), pp. 295–318',
    'KatzOda1968': 'Published J. Math. Kyoto Univ. 8(2) (1968), pp. 199–213',
    'Fiorot2011': 'arXiv:0710.0448v1 (2007 author manuscript of 2011 article); manuscript pagination',
    'Shiho2000': 'Published J. Math. Sci. Univ. Tokyo 7 (2000), pp. 509–656',
    'Liu2025': 'Author preprint dated December 2, 2025; not represented as published',
    'Jiang': 'arXiv:2303.16083v1; manuscript pagination',
    'BhattCompletions2012': 'arXiv:1207.6193v1; manuscript pagination',
    'BhattPadic2012': 'arXiv:1204.6560v1; manuscript pagination',
    'Gieseker1975': 'Published Ann. Scuola Norm. Sup. Pisa 2 (1975), pp. 1–31',
    'DosSantos2007': 'Attached author manuscript of J. Algebra 317 (2007), pp. 691–713; all internal locators use manuscript pagination',
    'Berthelot2010': 'arXiv:1003.2571v1; manuscript pagination',
    'Berthelot2012': 'Published BSMF 140(3) (2012), pp. 441–458',
    'Katz1970': 'Published PMIHES 39 (1970), pp. 175–232',
    'Seshadri1959': 'Séminaire Chevalley 1958–1959, exposé 6; printed exposé-page numbering',
    'Berthelot1996': 'Published ASENS 29(2) (1996), pp. 185–272',
    'Mesablishvili': 'Published TAC 7(3) (2000), pp. 38–42',
    'BenZviNevins': 'arXiv:math/0212094v3 of the published 2004 article; manuscript pagination',
    'ToniniZhang': 'arXiv:1605.01332v2 of the published 2019 article; manuscript pagination',
    'EsnaultSrinivas2016': 'Published Compositio Math. 152(2) (2016), pp. 255–287; supplied fetched journal PDF has cover',
    'LangerZhang2025': 'arXiv:2510.10582v1, October 2025 preprint; v2 was not obtained',
    'Yang2021': 'arXiv:2110.03100v2; exact supplied preprint version',
    'JeffriesEtAl2026': 'arXiv:2610.23778v2, November 2, 2026 preprint',
    'Stacks': 'Attached source commit a04446e; tags rather than printed-page locators',
}

atoms = {}
row_specs = {}

def A(bib, slug, statement, page, kind='claim', *, number=None, path=None, note=''):
    key = f'{bib}:{slug}'
    assert key not in atoms, key
    eid = f'E:{RUN}:{bib}-{slug}' if bib != 'Stacks' else f'E:stacks:{slug}'
    atoms[key] = dict(id=eid, bibkey=bib, statement=statement, printed_page=page,
                      kind=kind, locator_token=number or '', path_override=path,
                      atom_note=note)
    return key

def R(table, numbers, keys, relation):
    if isinstance(numbers, int): numbers = [numbers]
    for n in numbers:
        rid = f'{table}:{n:03d}'
        assert rid not in row_specs, rid
        row_specs[rid] = (keys, relation)

# Each distinct numbered source statement has its own atom. Grouped rows refer
# to several atoms instead of turning several theorems into one index result.
g18=A('GrothendieckNotes','sec-1.8','Section 1.8 (qualified question)','manuscript 4–5; cote 6 images 6–7','conjecture',number='1.8')
g19=A('GrothendieckNotes','sec-1.9','Section 1.9 (Cartier versus stratification)','manuscript 5; cote 6 image 7','claim',number='1.9')
R('root',[1,2,3],[g18],'context'); R('frobenius',11,[g19],'context')
ega16path='input/latex_sources/EGA_FR/source/ega4/ega4-16-fr.tex'
ega17path='input/latex_sources/EGA_FR/source/ega4/ega4-17-fr.tex'
e1612=A('EGAFour1967','def-16.1.2','IV, Definition 16.1.2','5; following transition discussion 5–6','construction',number='16.1.2',path=ega16path)
e1631=A('EGAFour1967','def-16.3.1','IV, Definition 16.3.1','14','construction',number='16.3.1',path=ega16path)
e1632=A('EGAFour1967','par-16.3.2','IV, Paragraph 16.3.2','14','construction',number='16.3.2',path=ega16path)
e1633=A('EGAFour1967','par-16.3.3','IV, Paragraph 16.3.3','14','construction',number='16.3.3',path=ega16path)
e1634=A('EGAFour1967','prop-16.3.4','IV, Proposition 16.3.4','14–15','proposition',number='16.3.4',path=ega16path)
R('root',[4,5],[e1612,e1631,e1632,e1633,e1634],'context')
bo210=A('BerthelotOgus1978','def-2.10','Definition 2.10','2.11–2.12','construction',number='2.10')
R('root',6,[bo210],'special')
b133=A('Berthelot1974','prop-II-1.3.3-i','II, Proposition 1.3.3(i)','96–97','proposition',number='1.3.3',note='Part (i) is the transitivity/triple-cocycle assertion actually used; part (ii) is not silently imported.')
R('root',7,[b133],'proof');R('root',8,[b133],'proof')
b137=A('Berthelot1974','prop-II-1.3.7-i','II, Proposition 1.3.7(i)','99','proposition',number='1.3.7',note='Ordinary nilpotent case; parts (ii) and (iii) are the separately specified PD variants.')
R('root',[9,10],[b137],'proof')
e1684=A('EGAFour1967','prop-16.8.4','IV, Proposition 16.8.4','41','proposition',number='16.8.4',path=ega16path)
e16101=A('EGAFour1967','def-16.10.1','IV, Definition 16.10.1','51','construction',number='16.10.1',path=ega16path)
e16101m=A('EGAFour1967','par-after-16.10.1-monomorphisms','IV, discussion following Definition 16.10.1 (monomorphisms)','51','claim',number='16.10.1',path=ega16path)
e16102=A('EGAFour1967','prop-16.10.2','IV, Proposition 16.10.2','51–52','proposition',number='16.10.2',path=ega16path)
R('root',11,[e1684],'proof');R('root',12,[e16101,e16101m],'context');R('root',13,[e16102],'proof')
b411=A('Berthelot1974','prop-II-4.1.1','II, Proposition 4.1.1','134; proof continues 135','proposition',number='4.1.1')
b412=A('Berthelot1974','prop-II-4.1.2','II, Proposition 4.1.2','135; proof continues 136','proposition',number='4.1.2')
b413=A('Berthelot1974','cor-II-4.1.3','II, Corollary 4.1.3','136','corollary',number='4.1.3')
R('root',14,[b411,b412,b413],'proof')
n214=A('NarvaezMacarro2009','thm-2.14','Theorem 2.14','3008','theorem',number='2.14')
n216=A('NarvaezMacarro2009','cor-2.16','Corollary 2.16','3009','corollary',number='2.16')
n216err=A('NarvaezMacarro2009','cor-2.16-proof-graded-index','Corollary 2.16, proof: graded-index display','3009','claim',note='The theorem remains valid; the displayed graded exponent is the separate erratum, not a refutation of Corollary 2.16.')
R('root',15,[n214,n216],'context')
bo215=A('BerthelotOgus1978','thm-2.15','Theorem 2.15','2.20','theorem',number='2.15')
R('root',16,[bo215],'proof')
g41=A('Grothendieck1968','sec-4.1','Section 4.1 (ordinary infinitesimal site)','331–332','construction',number='4.1')
g42=A('Grothendieck1968','sec-4.2','Section 4.2 (stratifying-site comparison)','332–334','theorem',number='4.2')
R('root',17,[g41],'context');R('root',18,[g41],'special');R('root',[19,20,21],[g42],'context')
e1711=A('EGAFour1967','def-17.1.1','IV, Definition 17.1.1','56; nilpotent-lifting discussion 56–57','construction',number='17.1.1',path=ega17path)
e1716=A('EGAFour1967','prop-17.1.6','IV, Proposition 17.1.6','58; proof 58–59','proposition',number='17.1.6',path=ega17path)
R('root',22,[e1711,e1716],'proof')
bo211=A('BerthelotOgus1978','prop-2.11','Proposition 2.11','2.13–2.14 (statement); proof through 2.16','proposition',number='2.11')
R('root',[23,24,25,27],[bo211],'context');R('root',26,[bo211],'proof')
b136=A('Berthelot1974','def-II-1.3.6','II, Definition 1.3.6','98–99','construction',number='1.3.6')
b4165=A('Berthelot1974','thm-IV-1.6.5','IV, Theorem 1.6.5','247 (statement)','theorem',number='1.6.5',note='The coordinator visually read the statement on p. 247; continuation on p. 248 is not represented as independently read.')
R('root',28,[b136],'context');R('root',29,[b4165],'context')
bo66=A('BerthelotOgus1978','thm-6.6','Theorem 6.6','6.7–6.8 (statement); proof 6.8–6.9','theorem',number='6.6')
bo68=A('BerthelotOgus1978','cor-6.8','Corollary 6.8','6.10','corollary',number='6.8')
R('root',30,[bo66,bo68],'context')
es_eq={}
for n,page in [(13,'2117'),(17,'2119'),(18,'2119'),(19,'2119'),(20,'2119–2120'),(21,'2120'),(22,'2120'),(24,'2121'),(25,'2121'),(26,'2121'),(27,'2122'),(28,'2122')]:
    es_eq[n]=A('EsnaultShiho2018',f'eq-1.{n}',f'Section 1, equation (1.{n}) and its stated functor',page,'construction',number=f'1.{n}')
R('root',31,[es_eq[n] for n in [17,18,19,20,21,22]],'context')
R('root',32,[es_eq[n] for n in [13,24,25,26,27,28]],'context')
illusie=[]
for slug,st,page,kind,num in [
    ('sec-1.0','Section 1.0 (crystalline cohomology setup)','53','construction','1.0'),
    ('sec-1.1-pd-structure','Section 1.1 (PD-structure definition)','53','construction','1.1'),
    ('sec-1.1-pd-envelope','Section 1.1 (PD-envelope construction)','53–54','construction','1.1'),
    ('sec-1.2-site','Section 1.2 (crystalline-site definition)','54','construction','1.2'),
    ('sec-1.2-de-rham','Section 1.2 (PD-envelope de Rham comparison)','54–55','theorem','1.2'),
    ('sec-1.3','Section 1.3 (integral inverse-limit cohomology)','55','construction','1.3'),
    ('sec-2.1','Section 2.1 (proper smooth finiteness and base change)','55','theorem','2.1'),
    ('sec-2.2','Section 2.2 (universal-coefficient exact sequence)','55','theorem','2.2'),
    ('sec-2.3','Section 2.3 (proper smooth lifting comparison)','55','theorem','2.3')]:
    illusie.append(A('Illusie1976',slug,st,page,kind,number=num))
R('root',33,illusie,'context')
bdj32=A('BhattDeJong2011','thm-3.2','Theorem 3.2','7','theorem',number='3.2')
bdj35=A('BhattDeJong2011','notation-3.5','Notation 3.5','8','construction',number='3.5')
bdj36=A('BhattDeJong2011','thm-3.6','Theorem 3.6','8','theorem',number='3.6')
bdj28=A('BhattDeJong2011','lem-2.8','Lemma 2.8','4','lemma',number='2.8')
bdj29=A('BhattDeJong2011','rem-2.9','Remark 2.9','4','claim',number='2.9')
bdj39=A('BhattDeJong2011','rem-3.9','Remark 3.9','9','claim',number='3.9',note='Literal unrestricted algebraic quasi-coherent flat-connection equivalence is refuted in the root erratum; no chapter proof relies on it.')
R('root',34,[bdj32,bdj35,bdj36],'context')
sga11=A('SGAOne1971','thm-VIII-1.1','VIII, Theorem 1.1','196','theorem',number='1.1')
sga12=A('SGAOne1971','cor-VIII-1.2','VIII, Corollary 1.2','196','corollary',number='1.2')
sga13=A('SGAOne1971','cor-VIII-1.3','VIII, Corollary 1.3','196','corollary',number='1.3')
R('root',[35,36,37,38,39],[sga11,sga12,sga13],'proof')
v421=A('Vistoli2005','thm-4.21','Theorem 4.21','manuscript 84; proof 84–85','theorem',number='4.21')
v423=A('Vistoli2005','thm-4.23','Theorem 4.23','manuscript 86','theorem',number='4.23')
R('root',[40,41],[v421,v423],'proof')
gd1=A('Grothendieck1966','thm-1','Theorem 1','95','theorem',number='1')
gd1p=A('Grothendieck1966','thm-1-prime',"Theorem 1'",'96','theorem',number="1'")
R('root',42,[gd1,gd1p],'context')
h411=A('Hartshorne1975','thm-IV-1.1','IV, Theorem 1.1','89; setup 88','theorem',number='1.1')
R('root',43,[h411],'context')
o46=A('Ogus1975','thm-4.6','Theorem 4.6','313','theorem',number='4.6')
o47=A('Ogus1975','cor-4.7','Corollary 4.7','314','corollary',number='4.7')
o49=A('Ogus1975','thm-4.9','Theorem 4.9','315','theorem',number='4.9',note='The printed proof leaves a compatibility unchecked; this assertion is contextual, not a proof input.')
o411=A('Ogus1975','cor-4.11','Corollary 4.11','315','corollary',number='4.11')
o412=A('Ogus1975','rem-4.12','Remark 4.12','315–316','claim',number='4.12')
osite=A('Ogus1975','site-paragraph-before-thm-4.6','Unnumbered site-definition paragraph immediately before Theorem 4.6','313','construction',note='Corrected open-subscheme target is recorded in LITERATURE_ERRATA.tsv; this atom is not the comparison theorem.')
R('root',44,[o46],'context');R('root',45,[o47],'context');R('root',46,[o49,o411],'context');R('frobenius',9,[o412],'proof')
ko1=A('KatzOda1968','thm-1','Theorem 1','204','theorem',number='1')
R('root',47,[ko1],'context')
f210=A('Fiorot2011','thm-2.10','Theorem 2.10','manuscript 5; proof 5–6','theorem',number='2.10')
f56=A('Fiorot2011','thm-5.6','Theorem 5.6','manuscript 12–13 (statement); proof through 14','theorem',number='5.6')
f62=A('Fiorot2011','thm-6.2','Theorem 6.2','manuscript 15','theorem',number='6.2')
R('root',48,[f210,f56,f62],'context')
shi312=A('Shiho2000','def-3.2.12','Definition 3.2.12','578–579','construction',number='3.2.12')
shi313=A('Shiho2000','def-3.2.13','Definition 3.2.13','579','construction',number='3.2.13')
shi314=A('Shiho2000','prop-3.2.14','Proposition 3.2.14','579–580','proposition',number='3.2.14')
R('root',49,[shi312,shi313,shi314],'context')
liu141=A('Liu2025','thm-14.1','Theorem 14.1','58–59','theorem',number='14.1')
liu121=A('Liu2025','lem-12.1','Lemma 12.1','52','lemma',number='12.1')
liu122=A('Liu2025','lem-12.2','Lemma 12.2','53','lemma',number='12.2')
liu123=A('Liu2025','cor-12.3','Corollary 12.3','53; proof 54','corollary',number='12.3')
R('root',50,[liu141],'context');R('root',[51,52],[liu121,liu122,liu123],'context')

jconv=A('Jiang','conventions','Conventions (derived and enhanced categories)','7','construction')
j21=A('Jiang','thm-2.1','Theorem 2.1','16','theorem',number='2.1')
j24=A('Jiang','rem-2.4','Remark 2.4','17','claim',number='2.4')
j62=A('Jiang','prop-6.2','Proposition 6.2','32–33','proposition',number='6.2')
j63=A('Jiang','thm-6.3','Theorem 6.3','33–34','theorem',number='6.3')
jb4=A('Jiang','rem-B.4','Remark B.4','44','claim',number='B.4')
jb5=A('Jiang','thm-B.5','Theorem B.5','44–45','theorem',number='B.5')
for n,key,rel in [(1,jconv,'context'),(2,j21,'proof'),(3,j24,'proof'),(4,j62,'proof'),(5,j63,'proof'),(6,jb4,'context'),(7,jb5,'context')]:R('core',n,[key],rel)
bc={}
for slug,st,page,kind in [('lem-3.11','Lemma 3.11 (Quillen)','6','lemma'),('cor-3.12','Corollary 3.12','6','corollary'),('lem-3.14','Lemma 3.14','6','lemma'),('prop-3.15','Proposition 3.15 (Carlsson)','6–7','proposition'),('thm-4.10','Theorem 4.10','8; proof 11','theorem'),('cor-4.19','Corollary 4.19','11','corollary'),('rem-4.24','Remark 4.24','12','claim'),('cor-4.27','Corollary 4.27','12','corollary'),('rem-4.28','Remark 4.28','12','claim'),('cor-4.30','Corollary 4.30','13','corollary'),('rem-4.31','Remark 4.31','13','claim'),('lem-4.32','Lemma 4.32','13','lemma')]:
    bc[slug]=A('BhattCompletions2012',slug,st,page,kind,number=slug.split('-',1)[1])
for n,slug in enumerate(bc,8):R('core',n,[bc[slug]],'context')
bp321=A('BhattPadic2012','ex-3.21','Example 3.21','11','counterexample',number='3.21')
bp325=A('BhattPadic2012','prop-3.25','Proposition 3.25','12','proposition',number='3.25')
bp327=A('BhattPadic2012','thm-3.27','Theorem 3.27','13; proof 19','theorem',number='3.27')
R('core',20,[bp321],'context');R('core',21,[bp325],'context');R('core',22,[bp327],'context')

gie03=A('Gieseker1975','def-0.3','Definition 0.3','2','construction',number='0.3')
gie11=A('Gieseker1975','def-1.1','Definition 1.1','3','construction',number='1.1')
gie13=A('Gieseker1975','thm-1.3','Theorem 1.3 (Katz)','4–5','theorem',number='1.3')
R('frobenius',1,[gie13,gie03,gie11],'special');R('frobenius',13,[gie13],'proof')
ds4=A('DosSantos2007','def-4','Definition 4','author manuscript 5–6','construction',number='4')
ds6=A('DosSantos2007','lem-6','Lemma 6','author manuscript 6–7','lemma',number='6')
ds8=A('DosSantos2007','thm-8','Theorem 8','author manuscript 7–8','theorem',number='8')
R('frobenius',2,[ds8,ds4],'special');R('frobenius',3,[ds6],'special')
b10s11=A('Berthelot2010','sec-1.1','Section 1.1 (setup and divided modules)','3','construction',number='1.1')
b10s15=A('Berthelot2010','sec-1.5','Section 1.5 (ordinary and finite-level PD stratifications)','5–7','construction',number='1.5')
b10t24=A('Berthelot2010','thm-2.4','Theorem 2.4','13','theorem',number='2.4')
R('frobenius',4,[b10t24,b10s11,b10s15],'context')
b12s11=A('Berthelot2012','sec-1.1','Section 1.1 (setup and divided modules)','443–444','construction',number='1.1')
b12s15=A('Berthelot2012','sec-1.5','Section 1.5 (ordinary stratification/operator comparison)','446–447','construction',number='1.5')
b12r111=A('Berthelot2012','rem-1.11-ii','Remarks 1.11(ii)','451','claim',number='1.11')
b12r22=A('Berthelot2012','rem-2.2','Remark 2.2','453–454','claim',number='2.2')
b12t24=A('Berthelot2012','thm-2.4','Theorem 2.4','454–455','theorem',number='2.4')
R('frobenius',5,[b12t24,b12s11,b12r22],'same')
R('singular',24,[b12s11,b12s15,b12r111,b12r22,b12t24],'same')
k504=A('Katz1970','def-5.0.4','Definition/formula (5.0.4) (p-curvature)','190','construction',number='5.0.4')
k51=A('Katz1970','thm-5.1','Theorem 5.1 (Cartier)','190–191','theorem',number='5.1')
R('frobenius',6,[k51,k504],'proof');R('frobenius',12,[k51],'proof')
ses1=A('Seshadri1959','thm-1','Theorem 1','6-08; proof 6-08–6-10','theorem',number='1')
ses2=A('Seshadri1959','thm-2','Theorem 2','6-14; proof 6-14–6-16','theorem',number='2')
R('frobenius',7,[ses1,ses2],'context')
b96212=A('Berthelot1996','sec-2.1.2','Section 2.1.2','211','construction',number='2.1.2')
b96231=A('Berthelot1996','def-2.3.1','Definition 2.3.1','221–222','construction',number='2.3.1')
b96232=A('Berthelot1996','prop-2.3.2','Proposition 2.3.2','222–223','proposition',number='2.3.2')
R('frobenius',8,[b96231,b96232,b96212],'context')
mes4=A('Mesablishvili','thm-4','Theorem 4','41','theorem',number='4')
R('frobenius',10,[mes4],'proof')
st0bxj=A('Stacks','tag-0BXJ','Divisors, Lemma lemma-Pic-projective-space-UFD (Tag 0BXJ)','attached divisors.tex:7255–7307','lemma',path='input/stacks/divisors.tex')
st08wm=A('Stacks','tag-08WM','Descent, Example example-split-injection-universally-injective (Tag 08WM)','attached descent.tex:916–921','claim',path='input/stacks/descent.tex')
R('frobenius',14,[st0bxj],'proof');R('frobenius',15,[st08wm],'proof')

bz21=A('BenZviNevins','conv-2.1','Convention 2.1','5','construction',number='2.1')
bz26=A('BenZviNevins','rem-2.6','Remark 2.6','6','claim',number='2.6')
bz27=A('BenZviNevins','rem-2.7','Remark 2.7','6','construction',number='2.7')
R('singular',1,[bz21,bz26,bz27],'context')
bz29=A('BenZviNevins','def-2.9','Definition 2.9','7','construction',number='2.9')
bz211a=A('BenZviNevins','prop-2.11-1','Proposition 2.11(1)','7; proof 7–8','proposition',number='2.11')
bz211b=A('BenZviNevins','prop-2.11-2','Proposition 2.11(2)','7; proof 7–8','proposition',number='2.11')
R('singular',2,[bz29,bz211a,bz211b],'proof')
bz311=A('BenZviNevins','thm-3.11-2','Theorem 3.11(2)','11–12','theorem',number='3.11')
bz43=A('BenZviNevins','thm-4.3','Theorem 4.3','14–15','theorem',number='4.3')
bz45=A('BenZviNevins','rem-4.5','Remark 4.5','16','claim',number='4.5')
bz33=A('BenZviNevins','sec-3.3-bang-crystals','Section 3.3 (definition of !-crystals)','12–13','construction',number='3.3')
bz314=A('BenZviNevins','prop-3.14','Proposition 3.14','13; conventions in Section 3.3, 12–13','proposition',number='3.14')
R('singular',3,[bz311],'proof');R('singular',4,[bz43],'proof');R('singular',5,[bz45],'proof');R('singular',6,[bz33,bz314],'context')
bo216=A('BerthelotOgus1978','prop-2.16','Proposition 2.16','2.21–2.22','proposition',number='2.16')
bo217=A('BerthelotOgus1978','note-2.17','Note 2.17','2.22','claim',number='2.17')
R('singular',7,[bo216,bo217],'proof')
sr121=A('SaavedraRivano1972','vi-1.2.1-local-freeness','VI Section 1.2.1, concluding local-freeness paragraph','314; assumptions and definitions 312–313','claim',number='1.2.1')
R('singular',25,[sr121],'proof')
tz51=A('ToniniZhang','def-5.1','Definition 5.1','13','construction',number='5.1')
tz52=A('ToniniZhang','axiom-5.2-A','Axioms 5.2(A)','13','construction',number='5.2')
tz683=A('ToniniZhang','thm-6.8-3','Theorem 6.8(3)','22; proof 24','theorem',number='6.8')
tz684=A('ToniniZhang','thm-6.8-4','Theorem 6.8(4)','22; proof 25','theorem',number='6.8')
tz612=A('ToniniZhang','prop-6.12','Proposition 6.12','23–24','proposition',number='6.12')
tz610=A('ToniniZhang','lem-6.10','Lemma 6.10','23','lemma',number='6.10')
tz624=A('ToniniZhang','lem-6.24','Lemma 6.24','30–31','lemma',number='6.24')
tz625=A('ToniniZhang','cor-6.25','Corollary 6.25','31','corollary',number='6.25')
tz616=A('ToniniZhang','ex-6.16','Example 6.16','26','counterexample',number='6.16')
tz614=A('ToniniZhang','ex-6.14','Example 6.14','24–25','counterexample',number='6.14')
R('singular',8,[tz51,tz52],'proof');R('singular',9,[tz683],'proof');R('singular',10,[tz684],'proof');R('singular',11,[tz612],'proof');R('singular',12,[tz610],'context');R('singular',13,[tz624,tz625],'context');R('singular',14,[tz616],'context');R('singular',15,[tz614],'context')
es31=A('EsnaultSrinivas2016','def-3.1','Definition 3.1','261','construction',number='3.1')
es33=A('EsnaultSrinivas2016','prop-3.3-ii','Proposition 3.3(ii)','261','proposition',number='3.3')
es34=A('EsnaultSrinivas2016','prop-3.4','Proposition 3.4','262','proposition',number='3.4')
R('singular',16,[es31,es33],'context');R('singular',17,[es34],'context')
lz22=A('LangerZhang2025','thm-2.2-bhatt-h-descent','Theorem 2.2 (B. Bhatt), h-descent of Frobenius-divided vector bundles','6–7; setup 5–6','theorem',number='2.2',note='Bhatt’s theorem and proof reproduced with permission in the Langer–Zhang v1 preprint; the separately cited standalone Bhatt note was not obtained. Locally Noetherian F_p-schemes and finite locally free divided objects; no arbitrary-QC claim.')
R('root',[53,54],[lz22],'context')
lz23=A('LangerZhang2025','lem-2.3','Lemma 2.3','7','lemma',number='2.3')
R('singular',18,[lz23],'context')
y16=A('Yang2021','conv-1.6','Convention 1.6','4','construction',number='1.6')
y211=A('Yang2021','thm-2.11','Theorem 2.11','8–9','theorem',number='2.11')
y213=A('Yang2021','prop-2.13','Proposition 2.13','9','proposition',number='2.13')
y214=A('Yang2021','prop-2.14','Proposition 2.14','9–10','proposition',number='2.14')
R('singular',19,[y16,y211,y213],'context');R('singular',20,[y214],'context')
jm63=A('JeffriesEtAl2026','thm-6.3','Theorem 6.3','27; proof begins 28','theorem',number='6.3')
jm27=A('JeffriesEtAl2026','par-2.7','Paragraph 2.7','8–9','construction',number='2.7')
jm71=A('JeffriesEtAl2026','thm-7.1','Theorem 7.1','32','theorem',number='7.1')
jm72=A('JeffriesEtAl2026','thm-7.2','Theorem 7.2','32','theorem',number='7.2')
R('singular',21,[jm63],'context');R('singular',22,[jm27,jm71],'context');R('singular',23,[jm72],'context')

# Additional Stacks steps supply actual coverage for original algebraic units.
# Their primary read receipts are core_stacks_reads.tsv, not invented page data.
stk={}
for tag,label in [('00DV','algebra-lemma-NAK'),('00IP','algebra-lemma-intersect-powers-ideal-module-zero'),('00HR','algebra-lemma-local-flat-ff'),('0H82','more-algebra-lemma-bounded-above-mod-I'),('061Z','more-algebra-example-cohomology-complex-tensored')]:
    file='more-algebra.tex' if label.startswith('more-algebra') else 'algebra.tex'
    stk[tag]=A('Stacks','tag-'+tag,f'{label} (Tag {tag})','attached source, tag '+tag,'lemma' if 'example' not in label else 'claim',path='input/stacks/'+file)

def split_paths(value):
    return [x.strip() for x in value.split(';') if x.strip()]

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    now=datetime.now(timezone.utc).isoformat()
    inputs={}; all_rows={}; source_rows=defaultdict(list)
    for table in TABLES:
        path=REV/(table+'_literature.tsv')
        rows=list(csv.DictReader(path.open(encoding='utf-8',newline=''),delimiter='\t'))
        inputs[table]={'path':str(path.relative_to(WORKSPACE)),'sha256':digest(path),'rows':len(rows)}
        for i,row in enumerate(rows,1):
            rid=f'{table}:{i:03d}'
            row=dict(row);row['bibkey']=ALIASES.get(row['bibkey'],row['bibkey'])
            all_rows[rid]=row;source_rows[row['bibkey']].append((rid,row))
    assert set(all_rows)==set(row_specs),(set(all_rows)-set(row_specs),set(row_specs)-set(all_rows))
    assert len(all_rows)==116,len(all_rows)

    sources={}
    for bib,rows in source_rows.items():
        paths=[];urls=[]
        for _,row in rows:
            paths.extend(split_paths(row['source_path']))
            if row['source_url'].startswith('http'):urls.append(row['source_url'])
        # Archive transcriptions, attached books, and aligned EGA/SGA files are
        # the evidence. A guessed bibliographical URL is not a read receipt.
        attached_only={'GrothendieckNotes','Grothendieck1968','EGAFour1967','SGAOne1971','Berthelot1974','BerthelotOgus1978'}
        if bib in attached_only:urls=[]
        paths.extend(a['path_override'] for a in atoms.values() if a['bibkey']==bib and a['path_override'])
        paths=list(dict.fromkeys(paths));urls=list(dict.fromkeys(urls))
        for p in paths:assert (WORKSPACE/p).exists(),p
        sources[bib]={'citation_base':CITATION_BASE[bib],'source_version':VERSIONS[bib],
                      'source_paths':paths,'source_urls':urls,
                      'sha256':[{'path':p,'sha256':digest(WORKSPACE/p)} for p in paths]}

    relations=[]
    def add(unit,keys,code,detail,hyp,concl,treatment,notes,source_ids,bib=None):
        bs={atoms[k]['bibkey'] for k in keys}
        assert len(bs)<=1,(unit,keys)
        if keys:bib=next(iter(bs))
        relations.append(dict(unit=unit,bibkey=bib or '',row_kind='literature-relation' if keys else 'unit-coverage-only',
            relation_type=REL[code] if code else '',relation_detail=detail,
            hypothesis_comparison=hyp,conclusion_comparison=concl,treatment=treatment,
            notes=notes,result_keys=list(keys),source_row_ids=list(source_ids)))

    for rid,row in all_rows.items():
        keys,code=row_specs[rid]
        assert all(atoms[k]['bibkey']==row['bibkey'] for k in keys),rid
        for unit in [u.strip() for u in row['unit'].split(';')]:
            hyp=row['hypothesis_comparison'];concl=row['conclusion_comparison'];notes=row['notes'];detail=row['relation'];rc=code
            if rid=='root:026':
                hyp='The source assumes smooth X/S and arbitrary O_X-modules. The lifted-Frobenius unit retains smoothness and restricts to quasi-coherent coefficients; it adds Frobenius-lift data for the other equivalence.'
                concl='Supplies the ordinary smooth crystal/stratification/operator comparison used after Berthelot’s divided-module theorem. This row does not assert a new singular extension for the lifted unit.'
                detail='classical smooth comparison used as a proof step in the lifted theorem'
            if rid in ['root:024','root:025']:
                hyp+=' The full source has arbitrary coefficients and arbitrary smooth bases, whereas the chapter adds singular geometry with its stated coefficient/base restrictions; the full scopes are not nested.'
                concl+=' On the common smooth locally Noetherian scope, restriction to coherent or flat coefficients gives the corresponding known case.'
            if rid=='root:023':
                hyp='Smooth X/S and arbitrary modules in the source; the chapter explains extension of the local-lift construction to formally smooth X/S and both classical test sizes.'
                concl='The smooth ordinary comparison is the classical starting case; formal smoothness is the additional lifting hypothesis proved in the chapter.'
            if rid=='root:027':
                hyp='The section introduces coherent and flat ordinary comparisons for flat lfp morphisms over a locally Noetherian base. BO Proposition 2.11 supplies the smooth arbitrary-module predecessor.'
                concl='This is contextual credit for the common smooth cases, not an assertion that either full hypothesis scope contains the other.'
            if rid=='singular:016':
                hyp+=' The source does not assume reducedness, so its full geometric scope is not contained in the chapter lemma.'
                concl+=' The common reduced finite-type coherent specialization agrees; the full results have different geometric and coefficient scopes.'
            if rid.startswith('root:') and not row['source_url']:
                notes+=' Source address is the attached primary file; no independently verified external URL is asserted.'
            # A grouped source citation does not give its definitions the same
            # mathematical relation as its theorem. Split the mixed-role rows.
            partitions={
                'frobenius:001':[([gie13],'special'),([gie03,gie11],'context')],
                'frobenius:002':[([ds8],'special'),([ds4],'context')],
                'frobenius:005':[([b12t24],'general'),([b12s11],'context'),([b12r22],'proof')],
                'singular:024':[([b12t24],'general'),([b12s11],'context'),([b12s15,b12r22],'proof'),([b12r111],'context')],
            }
            for subkeys,subcode in partitions.get(rid,[(keys,rc)]):
                subdetail=detail
                subnotes=notes
                if rid in partitions:
                    subdetail+='; atom-specific role: '+REL[subcode]
                    subnotes+=' Mixed-role source row split: definitions/setup receive context, supporting comparisons receive proof-step links, and only the comparison theorem receives the equivalence/specialization relation.'
                if subkeys==[b12t24] and rid in ['frobenius:005','singular:024']:
                    subdetail='published theorem in the larger O-module category; chapter takes its quasi-coherent restriction and the classical smooth crystal reformulation'
                    subnotes+=' The literal all-O-module source theorem is not marked same as the QC chapter theorem. The index link is chapter special_case_of source, with the smooth ordinary-crystal/stratification identification specified.'
                add(unit,subkeys,subcode,subdetail,hyp,concl,row['treatment'],subnotes,[rid])

    def copy(unit,source_id,keys=None,code='context',detail=None,hyp=None,concl=None,notes=''):
        row=all_rows[source_id]
        keys=keys if keys is not None else row_specs[source_id][0]
        add(unit,keys,code,detail or 'explicit credit or comparison repeated in this chapter unit',
            hyp or row['hypothesis_comparison'],concl or row['conclusion_comparison'],row['treatment'],
            row['notes']+' '+notes,[source_id,'chapter-credit-audit'])

    # Unit-by-unit coverage and primary credits appearing in the integrated text.
    for sid,keys in [('root:023',[bo211]),('core:005',[j63]),('frobenius:001',[gie13]),('frobenius:005',[b12t24]),('frobenius:010',[mes4]),('singular:003',[bz311]),('singular:004',[bz43]),('singular:005',[bz45]),('singular:016',[es33]),('singular:007',[bo217]),('singular:025',[sr121]),('singular:009',[tz683]),('singular:010',[tz684]),('singular:014',[tz616])]:
        copy('section-introduction',sid,keys,notes='Introduction credits the corresponding result; no separate proof dependence is inferred merely from introductory placement.')
    copy('section-crystals','root:020',[g42])
    copy('remark-differential-operators','root:023',[bo211],code='context',
         hyp='Source smooth X/S, arbitrary modules; this remark states the differentially smooth locally finite-type operator/stratification theorem.',
         concl='The source’s operator/stratification component is the smooth geometric special case. Its additional crystal comparison is kept separate in the remark.',
         detail='smooth special case of the operator/stratification assertion in this composite remark')
    copy('remark-restriction','core:007',[jb5],notes='The adjacent prose introduces the ordinary test-enlargement extension; this is a related derived finite-type antecedent.')
    copy('remark-derived-comparison','core:006',[jb4],code='proof')
    copy('remark-derived-comparison','core:007',[jb5],code='proof',
         hyp='Here the comparison is used inside the finite-type derived setting of Jiang’s Appendix B, with its Noetherian and finite Tor-amplitude hypotheses.',
         concl='Supplies the derived big/small comparison at this intermediate step; the ordinary arbitrary-test extension is supplied separately by the chapter.')
    for unit in ['theorem-coherent-comparison','theorem-flat-comparison']:
        copy(unit,'core:005',[j63],code='proof',detail='substantial derived comparison input to the ordinary theorem',
             hyp='The chapter works affine locally over a locally Noetherian base with a flat finitely presented algebra. These satisfy the classical Noetherian, separated finite-type and finite Tor-amplitude hypotheses of Jiang’s theorem.',
             concl='The source supplies the derived categorical equivalence. The chapter’s completion, connectivity, and coefficient arguments are the additional steps producing the stated ordinary comparison.')
    copy('section-derived-input','core:005',[j63])
    copy('section-comparison','core:005',[j63])
    for sid,keys in [('singular:025',[sr121]),('singular:007',[bo216,bo217]),('singular:008',[tz51,tz52]),('singular:009',[tz683]),('singular:010',[tz684]),('singular:011',[tz612])]:copy('section-field',sid,keys)
    copy('section-relative-frobenius','frobenius:001',[gie13])
    copy('section-relative-frobenius','frobenius:004',[b10t24])
    copy('definition-frobenius-divided','frobenius:001',[gie11],
         hyp='Gieseker uses vector bundles and absolute Frobenius over an algebraically closed characteristic-p field; the chapter defines relative systems of arbitrary quasi-coherent modules over an arbitrary characteristic-p base.',
         concl='Identifies the classical finite-rank version of the divided-system construction; no categorical equivalence is asserted by this definition row.')
    copy('definition-frobenius-divided','frobenius:004',[b10s11],
         hyp='Berthelot defines divided systems of arbitrary O-modules in his smooth lifted-Frobenius setup; the chapter’s definition works for arbitrary characteristic-p X/S.',
         concl='The system and transition-isomorphism conventions agree on their common characteristic-p scope; the full geometric setups differ.')
    copy('remark-cartier-versus-infinite-descent','frobenius:004',[b10s15])
    copy('section-universal-homeomorphisms','singular:016',[es31,es33],
         hyp='Source connected finite-type schemes over an algebraically closed field, with coherent divided sheaves and no reducedness assumption; chapter uses reduced locally finite-type schemes over a perfect field and arbitrary quasi-coherent coefficients.',
         concl='Agrees on the common reduced finite-type coherent scope; the full coefficient and geometry scopes are kept separate.')
    copy('section-universal-homeomorphisms','singular:018',[lz23])
    copy('section-counterexamples','singular:014',[tz616])
    for unit in ['lemma-invisible-section','example-characteristic-two-witness']:
        copy(unit,'singular:014',[tz616],
             detail='prior nonfaithfulness question in a different geometric setting',
             hyp='TZ uses Spec(k^perf) over k=F_p(z), outside local finite presentation. The chapter constructs its section on every nilpotent test for a finite-free rank-p family; the witness specializes to p=2.',
             concl='Both concern invisible morphisms of ordinary crystals. The explicit section formula, monic detecting test, and characteristic-two involution are the chapter’s calculations, not attributed to TZ.')
    for sid,keys in [('singular:019',[y16,y211,y213]),('singular:020',[y214]),('singular:021',[jm63]),('singular:022',[jm27,jm71])]:copy('remark-cohomological-and-pro-comparisons',sid,keys)
    for tag in ['00DV','00IP','00HR']:
        add('proposition-coherent-target-faithfulness',[stk[tag]],'proof','actual algebraic proof step',
            'The proposition reduces to affine Noetherian tests and a finite target module; each cited lemma is applied with exactly these local ring/module hypotheses.',
            {'00DV':'Nilpotent Nakayama gives finiteness of the test value without assuming it first.','00IP':'Krull intersection kills the image after localization at a prime containing the graph ideal.','00HR':'A flat local map of local rings is faithfully flat, so vanishing descends.'}[tag],
            'Cite the existing Stacks label; do not claim this algebra input is new.',
            'Actual statement and proof read by the core worker; see reviews/core_stacks_reads.tsv.',['core-stacks:'+tag])
    for unit in ['remark-nilpotent-connectivity','remark-degree-zero']:
        for tag in ['0H82','061Z']:
            add(unit,[stk[tag]],'proof','existing connectivity/edge-map algebra used for degree zero',
                'Nilpotent ideal with arbitrary derived module for the connectivity step; connective cohomological complex for the tensor edge identification.',
                {'0H82':'Nilpotent reduction detects the required upper cohomological bound.','061Z':'The total-degree-zero edge identifies H^0 of derived pullback with ordinary pullback of H^0.'}[tag],
                'Use the source result with the stated grading and nilpotent specialization.',
                'Actual statement and proof read by the core worker; see reviews/core_stacks_reads.tsv.',['core-stacks:'+tag])

    # Three errata are separate source atoms; false wording is never a proof input.
    add('remark-cohomological-and-pro-comparisons',[osite],'context','source-definition erratum adjacent to the cohomological comparison',
        'Ordinary infinitesimal site of Y/S; U is an open subscheme of Y and is nilpotently immersed in T.',
        'The corrected site definition keeps the comparison theorem’s intended category; no theorem is refuted by this typographical correction.',
        'Record in LITERATURE_ERRATA.tsv; retain the valid theorem separately.',
        'Root visually checked printed p. 313. Short erratum quotation is confined to the errata table.',['root-errata:Ogus1975'])
    add('remark-differential-operators',[n216err],'context','graded-index erratum in the proof of a valid operator result',
        'Same hypotheses as Corollary 2.16; this atom is the proof display, not a second theorem.',
        'Replace the displayed exponent n−1 by n in the indicated associated-graded piece.',
        'Record typo and correction without marking Corollary 2.16 refuted.',
        'Root checked the primary published page and its surrounding proof.',['root-errata:NarvaezMacarro2009'])
    add('remark-divided-power-comparison',[bdj39],'context','literal unrestricted algebraic coefficient claim is refuted',
        'Remark 3.9 literally refers to all algebraic quasi-coherent modules with flat connection on D; this includes Q_p over D=Z_p.',
        'Q_p reduces to zero modulo every p^n, so it cannot define a faithful equivalence with the crystalline category. Formal completion and the appropriate quasi-nilpotence conditions are necessary.',
        'Record the root counterexample in LITERATURE_ERRATA.tsv; do not use the literal assertion as a chapter proof input.',
        'Root and core worker checked the statement and the explicit counterexample.',['root-errata:BhattDeJong2011'])
    add('remark-divided-power-comparison',[bdj28,bdj29,bdj35],'context','correct formal coefficient framework in the same source',
        'Completed PD envelope, compatible reductions, and topologically quasi-nilpotent connection as stated in Lemma 2.8, Remark 2.9, and Notation 3.5.',
        'These passages specify the framework retained in the cohomology theorem; they do not justify the unrestricted algebraic reformulation in Remark 3.9.',
        'Use as correction context with exact locators; preserve the scope of Theorem 3.6.',
        'Root/core source-reading receipts cover these exact passages.',['root-errata:BhattDeJong2011'])

    chapter=OUT/'chapter/stratifications.tex'
    text=chapter.read_text(encoding='utf-8')
    units=re.findall(r'\\label\{([^}]+)\}',text)
    assert len(units)==46 and len(set(units))==46,units
    covered={r['unit'] for r in relations}
    for unit in units:
        if unit not in covered:
            assert unit=='section-phantom',('Uncovered mathematical unit',unit)
            add(unit,[],None,'bookkeeping coverage; no outside mathematical assertion',
                '','','No mathematical relation or link is manufactured for the phantom section.',
                'This row exists solely to make the 46-unit coverage audit explicit.',['chapter-unit-coverage'])
    assert not ({r['unit'] for r in relations}-set(units))

    # Only exact unit/source/atomic-result-set/type duplicates are merged.
    # Distinct audited comparisons survive as separate clauses in that row.
    unique=[]; seen={}; dedup=[]
    for r in relations:
        signature=(r['unit'],r['bibkey'],tuple(r['result_keys']),r['relation_type'])
        if signature in seen:
            old=unique[seen[signature]]
            old['source_row_ids']=list(dict.fromkeys(old['source_row_ids']+r['source_row_ids']))
            for field in ['relation_detail','hypothesis_comparison','conclusion_comparison','treatment','notes']:
                old[field]=' ; '.join(dict.fromkeys([old[field],r[field]]))
            dedup.append({'unit':r['unit'],'source_row_ids':r['source_row_ids'],'retained_index':seen[signature]})
        else:seen[signature]=len(unique);unique.append(r)
    relations=unique
    used=defaultdict(list)
    next_id=1
    for r in relations:
        r['relation_id']=f'LIT-{next_id:04d}' if r['row_kind']=='literature-relation' else ''
        if r['relation_id']:next_id+=1
        r['result_ids']=[atoms[k]['id'] for k in r['result_keys']]
        for k in r['result_keys']:used[k].append(r)

    results=[]
    for key,atom in atoms.items():
        if key not in used:continue
        bib=atom['bibkey'];src=sources[bib]
        paths=[atom['path_override']] if atom['path_override'] else src['source_paths']
        # For the merged Stacks source record retain the actual file of each tag.
        url=' ; '.join(src['source_urls'])
        if bib=='Stacks':url='https://stacks.math.columbia.edu/tag/'+atom['id'].rsplit('-',1)[1]
        r=dict(atom)
        r.pop('path_override')
        r['source_path']=' ; '.join(paths);r['source_url']=url;r['source_version']=VERSIONS[bib]
        r['citation']=f"{CITATION_BASE[bib]}, {atom['statement']}, p./pp. {atom['printed_page']} ({VERSIONS[bib]})"
        r['source_row_ids']=list(dict.fromkeys(sid for rel in used[key] for sid in rel['source_row_ids']))
        r['read_scope']=' ; '.join(dict.fromkeys(rel['notes'].strip() for rel in used[key] if rel['notes'].strip()))
        r['relation_ids']=[rel['relation_id'] for rel in used[key]]
        results.append(r)
    byid={r['id']:r for r in results}
    for r in relations:
        r.pop('result_keys')
        selected=[byid[i] for i in r['result_ids']]
        r['statement']=' ; '.join(a['statement'] for a in selected)
        r['printed_page']=' ; '.join(a['statement']+': '+a['printed_page'] for a in selected)
        r['source_version']=VERSIONS.get(r['bibkey'],'')
        r['source_path']=' ; '.join(dict.fromkeys(p for a in selected for p in split_paths(a['source_path'])))
        r['source_url']=' ; '.join(dict.fromkeys(u for a in selected for u in split_paths(a['source_url'])))
        r['work']=CITATION_BASE.get(r['bibkey'],'')

    unit_coverage=[]
    for unit in units:
        rows=[r for r in relations if r['unit']==unit]
        ids=[r['relation_id'] for r in rows if r['relation_id']]
        unit_coverage.append(dict(unit=unit,kind=unit.split('-',1)[0],relation_ids=ids,
            coverage_type='actual-literature-relations' if ids else 'unit-coverage-only'))
    assert all(r['relation_type'] in REL.values() for r in relations if r['row_kind']=='literature-relation')
    assert all(r['result_ids'] and r['relation_id'] for r in relations if r['row_kind']=='literature-relation')
    assert all(r['id'].startswith(f'E:{RUN}:') or r['id'].startswith('E:stacks:') for r in results)
    assert len({r['id'] for r in results})==len(results)
    assert all(r['printed_page'] and r['statement'] for r in results)
    assert all((WORKSPACE/p).exists() for r in results for p in split_paths(r['source_path']))

    # Detect a genuinely unmapped chapter locator. Page numbers are removed
    # before matching; an equation or section is not conflated with its page.
    tokens=defaultdict(set)
    for r in results:tokens[r['bibkey']].add(r['locator_token'])
    citation_audit=[]
    for m in re.finditer(r'\\cite(?:\[([^\]]*)\])?\{([^}]+)\}',text,re.S):
        locator=m.group(1) or ''
        locator_tokens=[]
        for part in locator.split(';'):
            part=re.split(r'(?:manuscript\s+)?(?:pp?\.|pages?\s)',part)[0]
            locator_tokens.extend(re.findall(r'(?:\b[A-Z]\.\d+|\b\d+(?:\.\d+)+)',part))
        for bib in m.group(2).split(','):
            bib=bib.strip()
            missing=[x for x in locator_tokens if x not in tokens[bib]]
            assert bib in sources,(bib,locator)
            assert not missing,('unmapped source locator',bib,missing,locator)
            citation_audit.append({'bibkey':bib,'locator':locator,'line':text.count('\n',0,m.start())+1,'matched_locator_tokens':locator_tokens})

    payload={'schema_version':1,'run_id':RUN,'generated_at_utc':now,
             'scope':f'Exhaustive for the {len(all_rows)} audited source-table rows, the integrated chapter credits, and the three identified errata. No claim of exhaustive world-literature coverage.',
             'relation_direction':'The outside result is compared to the chapter unit; contextual rows do not assert inter-result implication.',
             'sources':sources,'results':results,'relations':relations,'unit_coverage':unit_coverage}
    (REV/'outside_results.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    fields=['relation_id','row_kind','unit','bibkey','work','source_version','statement','printed_page','source_path','source_url','relation','relation_detail','hypothesis_comparison','conclusion_comparison','treatment','notes','result_ids','source_row_ids']
    with (OUT/'LITERATURE.tsv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader()
        for r in relations:
            d={k:r.get(k,'') for k in fields};d['relation']=r['relation_type']
            d['result_ids']=' ; '.join(r['result_ids']);d['source_row_ids']=' ; '.join(r['source_row_ids'])
            w.writerow(d)
    audit={'generated_at_utc':now,'document_date':DATE,'auditor':'GPT-6 Astra Pro, effort not exposed, /root/independent_singular',
           'command':'python STACKS_EXT_01_LIBRARY_final/programs/merge_literature.py',
           'input_tables':inputs,'master_chapter':{'path':str(chapter.relative_to(WORKSPACE)),'sha256':digest(chapter),'units':len(units)},
           'input_rows_read':len(all_rows),'output_rows':len(relations),'genuine_relations':next_id-1,'atomic_results':len(results),'units_covered':len(unit_coverage),
           'coverage_only_units':[x['unit'] for x in unit_coverage if x['coverage_type']=='unit-coverage-only'],
           'exact_duplicates_merged':dedup,'normalization_vocabulary':list(REL.values()),
           'atomicity':'Separate numbered statements have separate IDs; grouped source rows list their atomic result IDs. Reused statements share one source/version ID.',
           'chapter_citation_audit':citation_audit,
           'checks':['Every audited input row mapped','Every source path exists','Every genuine relation has a stable relation ID and nonempty atomic result IDs','Every result has an exact source statement and inspected page locator','All 46 chapter labels covered','No mathematical relation manufactured for phantom section'],
           'source_audit_receipts':['reviews/singular_post_unblinding_this_run.md','reviews/singular_source_receipt.json','reviews/frobenius_proof_and_source_audit.md','reviews/core_literature.tsv','reviews/root_literature.tsv'],
           'output_sha256':{'LITERATURE.tsv':digest(OUT/'LITERATURE.tsv'),'reviews/outside_results.json':digest(REV/'outside_results.json')}}
    (REV/'literature_merge_audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:audit[k] for k in ['input_rows_read','output_rows','genuine_relations','atomic_results','units_covered','coverage_only_units']},ensure_ascii=False,sort_keys=True))

if __name__=='__main__': main()
