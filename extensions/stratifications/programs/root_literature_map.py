#!/usr/bin/env python3
"""Write the coordinator's exact primary-source comparison rows.

These are authored read receipts, not automated deductions from citations.
All source files are external to the returned package.
"""
from pathlib import Path
import csv
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT.parent
fields='unit bibkey statement printed_page source_path source_url relation hypothesis_comparison conclusion_comparison treatment notes'.split()
sources={
 'EGAFour1967':('input/latex_sources/EGA_FR/source/ega4/ega4-16-fr.tex',''),
 'SGAOne1971':('input/latex_sources/SGA1_EN/01_SGA1_EN_COMPLETE_PUBLISHED_SCOPE_READER.tex',''),
 'Berthelot1974':('input/library/berthelot_1974_cohomologie_cristalline/P. Berthelot - Cohomologie cristalline des schemas de caracteristique p O (1974).pdf',''),
 'BerthelotOgus1978':('input/library/berthelot_ogus_1978/Berthelot & Ogus, Notes on Crystalline Cohomology(Princeton, 1978).pdf',''),
 'Grothendieck1968':('input/sources/grothendieck_1968_crystals_de_rham_scan/CRCSscan.pdf',''),
 'NarvaezMacarro2009':('work/fetched/root/NarvaezMacarro2009.pdf','https://www.numdam.org/article/AIF_2009__59_7_2979_0.pdf'),
 'EsnaultShiho2018':('work/fetched/root/EsnaultShiho2018.pdf','https://www.numdam.org/article/AIF_2018__68_5_2109_0.pdf'),
 'Fiorot2011':('input/library/fiorot_2011/main.tex; work/fetched/root/Fiorot2011.pdf','https://arxiv.org/pdf/0710.0448v1'),
 'Vistoli2005':('input/library/vistoli_descent/descentmain.tex; work/fetched/root/Vistoli2005.pdf','https://arxiv.org/pdf/math/0412512v4'),
 'BhattDeJong2011':('input/library/bhatt_de_jong_2011/crystalline.tex; work/fetched/root/BhattDeJong2011.pdf','https://arxiv.org/pdf/1110.5001v1'),
 'Shiho2000':('work/fetched/Shiho2000.pdf','https://www.ms.u-tokyo.ac.jp/journal/pdf/jms070401.pdf'),
 'Liu2025':('work/fetched/Liu2025.pdf','https://irma.math.unistra.fr/~liu/Hinf%3DHSing.pdf'),
 'Hartshorne1975':('work/fetched/root/Hartshorne1975.pdf','https://www.numdam.org/article/PMIHES_1975__45__5_0.pdf'),
 'GrothendieckNotes':('input/ours/archive/cote6_scan006.tex; input/ours/archive/cote6_scan007.tex',''),
 'LangerZhang2025':('work/fetched/singular/LangerZhang_2510.10582.pdf','https://arxiv.org/pdf/2510.10582v1'),
}
for key,folder in [('Ogus1975','ogus_1975_infinitesimal_site'),('Grothendieck1966','grothendieck_1966_de_rham'),('KatzOda1968','katz_oda_1968'),('Illusie1976','illusie_1975_cohomologie_cristalline')]:
 p=next((BASE/'input/library'/folder).glob('*.pdf'))
 sources[key]=(str(p.relative_to(BASE)),'')
rows=[]
def add(units,key,statement,page,relation,hyp,conclusion,treatment,notes='Read exact cited statement and relevant surrounding conventions in this run.'):
 for unit in units.split():
  source,url=sources[key]
  if key=='EGAFour1967' and '17.1' in statement:
   source=source.replace('ega4-16-fr.tex','ega4-17-fr.tex')
  rows.append(dict(zip(fields,[unit,key,statement,page,source,url,relation,hyp,conclusion,treatment,notes])))

add('section-introduction theorem-coherent-comparison section-scope','GrothendieckNotes','section 1.8','manuscript 4-5; cote 6 images 6-7','settles the qualified question',
 'Archive explicitly qualifies flat locally finitely presented comparison by locally Noetherian base and coherent modules; chapter retains these conditions.',
 'Chapter supplies the ordinary comparison and arbitrary-test/coherent-evaluation formulation.',
 'Credit as the earlier question, not a published proof.','Read both supplied transcriptions in full. The archival scan was not independently fetched.')
add('definition-diagonal-neighbourhoods section-stratifications','EGAFour1967','IV 16.1.2; 16.3.1-16.3.4','5-6; 14-15','same construction',
 'EGA uses diagonal immersions and local principal parts for arbitrary morphisms; the chapter also treats nonseparated morphisms through affine charts.',
 'For two factors the same nilpotent quotients and two module structures occur; the chapter also writes higher small diagonals.',
 'Replace uncredited convention by exact earlier attribution.','Read supplied LaTeX only, with original-page markers; no EGA scan fetched or OCRed.')
add('definition-stratification','BerthelotOgus1978','Definition 2.10','2.11-2.12','same definition on the smooth locus',
 'The source works in its smooth principal-parts setup; chapter defines finite diagonal comparisons for any morphism.',
 'Both require identity, all orders, and triple cocycle. The extension of this definition to arbitrary morphisms uses the same finite-neighbourhood data.',
 'Credit original ordinary-stratification formulation.')
add('definition-stratification remark-restriction','Berthelot1974','II Proposition 1.3.3','96-97','general formalism containing this definition',
 'Source permits the broader formal groupoid formalism; chapter uses the ordinary diagonal groupoid.',
 'The transitivity condition is equivalent to the triple-diagonal identity used here.',
 'Cite earlier more general formalism, without reproving it.','Visually read scanned printed pp94-101; no text layer relied on.')
add('definition-stratification remark-formally-smooth-comparison','Berthelot1974','II Proposition 1.3.7','99','step of proof',
 'Ordinary stratification and a nilpotent thickening with maps into X; PD variants are separately specified in source.',
 'Comparisons among lifts are transitive, exactly the gluing mechanism used for the formally smooth extension.',
 'Credit the existing lift-comparison theorem.','Visually read statement and proof on printed p99.')
add('remark-differential-operators','EGAFour1967','IV Proposition 16.8.4','41','generalization of the smooth construction',
 'No smoothness assumption is required to represent differential operators by principal parts.',
 'The universal principal-parts Hom description underlies the operator algebra in the chapter.',
 'State the unconditional principal-parts representability separately from the stratification/action equivalence.')
add('remark-differential-operators','EGAFour1967','IV Definition 16.10.1','51','earlier definition and boundary example',
 'Differential smoothness means locally projective differentials and symmetric associated graded principal parts; local finite type gives finite rank.',
 'All principal-parts modules are finite locally free in the used finite-type case. Monomorphisms show the condition need not imply formal smoothness.',
 'Use the precise weaker geometric hypothesis only for operator/stratification equivalence.')
add('remark-differential-operators','EGAFour1967','IV Proposition 16.10.2','51-52','step of comparison',
 'Formally smooth algebras with discrete topologies; sheaf assertion is affine local.',
 'Formal smoothness implies differential smoothness.',
 'Cite, do not identify the converse.')
add('remark-differential-operators','Berthelot1974','II Propositions 4.1.1-4.1.2; Corollary 4.1.3','134-136','published generalization of the smooth operator statement',
 'Locally finite-type differentially smooth X/S; arbitrary modules. General groupoid propositions assume locally finite free principal parts.',
 'Ordinary stratifications are equivalent to left actions of the full ordinary differential-operator algebra extending the module action.',
 'Develop the chapter to this exact larger geometric scope; cite the known theorem.','Visually read pp132-137, especially full statements/proofs pp134-136.')
add('remark-differential-operators','NarvaezMacarro2009','Theorem 2.14; Corollary 2.16','3008-3009','same question in another algebraic setting',
 'Affine k-algebra; finite projective derivations for Theorem2.14, finite projective differentials plus differential smoothness for Corollary2.16.',
 'Hasse-Schmidt integrability and the divided-power description of the graded operator algebra hold locally on affine charts; no global HS extension or crystal comparison is asserted.',
 'Credit the precise operator consequence; retain affine-local qualification.','Read attached LaTeX §2.3 and published pp3003-3009. The graded-index typo on p3009 is separately recorded.')
add('remark-differential-operators','BerthelotOgus1978','Theorem 2.15','2.20','earlier smooth characteristic-zero result',
 'Smooth X/S with S a Q-scheme; arbitrary coefficient module.',
 'An integrable connection extends uniquely to an ordinary stratification.',
 'Cite known theorem; distinguish the characteristic-p one-level statement.')
add('section-crystals definition-infinitesimal-crystal','Grothendieck1968','section 4.1','331-332','same small-site definition',
 'Small tests have U open in X, nilpotent closed immersion U into T, and Zariski coverings.',
 'Chapter retains this ordinary site and explicitly adds the big-site convention.',
 'Credit original definition; do not confuse with PD tests.')
add('remark-restriction remark-formally-smooth-comparison section-introduction','Grothendieck1968','section 4.2','332-334','same local-lift comparison with an explicit extension',
 'Source treats the stratifying subsite and smooth X/S. Its construction uses only local nilpotent lifts; the chapter uses formal smoothness for these lifts.',
 'All ordinary quasi-coherent stratifications give Cartesian modules; the chapter explains both small and big all-test formulations.',
 'Cite the classical theorem; prove only the local-lift extension in short form.','Read pp331-335 and appendix pp356-357 from supplied PDF; smooth source proof is not claimed new.')
add('remark-formally-smooth-comparison','EGAFour1967','IV Definition 17.1.1; Proposition 17.1.6','56-59','step of proof',
 'Formal smoothness is lifting across nilpotent ideals on affine test schemes and is local on source and base.',
 'Supplies local lifts for any nilpotent test without finite presentation or Noetherian hypotheses.',
 'Specify the exact lifting hypothesis.','Read supplied ega4-17-fr.tex, original-page markers 56-59, including definition and locality proof.')
for unit in ['remark-formally-smooth-comparison','theorem-coherent-comparison','theorem-flat-comparison','theorem-smooth-lifted-frobenius','section-comparison']:
 add(unit,'BerthelotOgus1978','Proposition 2.11','2.13-2.16','published smooth case; chapter extends singular geometry where stated',
 'Source smooth X/S, arbitrary modules; the core chapter theorem has flat lfp X/S over locally Noetherian S and coherent or flat coefficients.',
 'Source equates ordinary stratifications, full differential-operator actions, and compatible nilpotent-test values; chapter adds the stated singular cases.',
 'Credit beside comparison; do not present smooth arbitrary coefficients as new.')
add('remark-divided-power-comparison','Berthelot1974','II Definition 1.3.6','98-99','same question in a different envelope setting',
 'Source separately defines ordinary, PD, and hyper-PD diagonal structures.',
 'They are distinct data in general; a fixed PD level is not substituted for ordinary all-order stratification.',
 'Add explicit convention boundary.','Printed pages visually inspected.')
add('remark-divided-power-comparison','Berthelot1974','IV Theorem 1.6.5','247 (statement; continuation 248)','same question in the PD setting',
 'Smooth Y over a PD base, p locally nilpotent, X the specified PD reduction; ordinary infinitesimal tests are not the source site.',
 'PD crystals correspond to integrable quasi-nilpotent connections on the smooth lifting.',
 'Cite the correct category and hypotheses; do not use for singular ordinary comparison.','Read IV1.6 pp242-247 visually; the theorem statement is on p247, continuation on p248 is not claimed independently reread by coordinator.')
add('remark-divided-power-comparison','BerthelotOgus1978','Theorem 6.6; Corollary 6.8','6.7-6.10','same question in the PD setting',
 'Closed immersion into a smooth ambient scheme over a PD base, with the relevant PD envelope and p-nilpotent setup.',
 'PD crystals, hyper-PD stratifications, and integrable quasi-nilpotent connections are equivalent in this setting.',
 'Use to distinguish ordinary, PD, and ambient-envelope comparisons.')
add('remark-divided-power-comparison','EsnaultShiho2018','section 1, equations (1.17)-(1.22)','2118-2120','published ordinary smooth lifted special case',
 'Algebraically closed k of char p; smooth X/k with chosen p-adic smooth formal Witt lifting; finite-presentation coefficients.',
 'Inf(X/W_n) is equivalent to coherent modules over the full ordinary differential operators on the lifting mod p^n.',
 'Credit exact published equations; do not use earlier manuscript numbering.')
add('remark-divided-power-comparison','EsnaultShiho2018','section 1, equations (1.13), (1.24)-(1.28)','2117; 2121-2122','same question in the isocrystal setting',
 'Smooth variety over algebraically closed char-p k, formal Witt lifting for operator descriptions; coefficient coherence and inversion of p are retained.',
 'Crystalline, convergent, and infinitesimal isocrystals are compared via distinct completed operator algebras and specified fully faithful functors.',
 'Do not infer ordinary singular coefficient equivalence.','Published version fixes the earlier manuscript full-subcategory wording on p2118. Both versions were compared.')
add('remark-divided-power-comparison','Illusie1976','sections 1.0-2.3','53-55','same question in the PD cohomological setting',
 'PD thickenings over truncated Witt rings, with smooth lifting for de Rham comparison; properness in finiteness assertions.',
 'Survey states PD-site and crystalline/de Rham cohomological comparisons, not the chapter ordinary singular coefficient equivalence.',
 'Place as PD context with exact sections.')
add('remark-divided-power-comparison','BhattDeJong2011','Theorems 3.2 and 3.6; Notation 3.5','7-8','same question in the PD cohomological setting',
 'p locally nilpotent, PD base Z_p; arbitrary quasi-coherent PD crystal; global computation uses a closed immersion into a finitely presented smooth Z_p-scheme.',
 'Higher crystalline differentials vanish after pushforward and completed-PD de Rham complex computes crystalline cohomology.',
 'Retain all formal and PD conventions; do not import the inaccurate unrestricted algebraization of Remark3.9.','Read attached source and primary PDF pp1,4,7-9. Exact Remark3.9 issue independently checked by core worker.')
add('section-completed-descent lemma-completed-cech lemma-coherent-full-faithfulness lemma-stratifications-flat-homeomorphism theorem-frobenius-divided','SGAOne1971','VIII Theorem 1.1; Corollaries 1.2-1.3','196','step of proof',
 'Faithfully flat quasi-compact morphism of schemes, arbitrary quasi-coherent modules; chapter uses finite faithfully flat covers or affine descent.',
 'Effective descent and equalizer description of morphisms justify ordinary module descent; completed graph exactness itself is separately proved.',
 'Credit foundational theorem at the completed-descent discussion and use Stacks labels for local proof inputs.','Read supplied English LaTeX and French original for same statements; pagination is original 1971 margin pagination, not guessed 2003 pagination.')
add('section-completed-descent lemma-stratifications-flat-homeomorphism','Vistoli2005','Theorems 4.21 and 4.23','manuscript 84-86','step of proof',
 'Arbitrary schemes and arbitrary quasi-coherent modules, fpqc topology.',
 'Affine module descent and the fpqc stack property include the descent steps of the chapter.',
 'Cite a detailed modern treatment; no coefficient finiteness introduced.','Read supplied descentmain.tex exact theorems and surrounding construction; PDF v4 verifies pages84-86.')
add('remark-cohomological-and-pro-comparisons','Grothendieck1966','Theorems 1 and 1 prime','95-96','same question in the cohomological setting',
 'Smooth algebraic varieties over C; algebraic de Rham and complex singular cohomology.',
 'Cohomology comparison is not an ordinary coefficient-category equivalence and does not use the naive singular de Rham complex.',
 'Credit smooth predecessor accurately.')
add('remark-cohomological-and-pro-comparisons','Hartshorne1975','IV Theorem 1.1','88-89','same question in the singular cohomological setting',
 'Finite-type C-scheme with a closed immersion into a smooth C-scheme; supports in a closed subset are also allowed.',
 'Algebraic formal-completion de Rham, analytic formal-completion de Rham, and singular cohomology agree.',
 'Credit singular cohomological predecessor; avoid claiming naive Kahler complex or ordinary coefficient equivalence.','Read exact setup on p88 and theorem on p89 from fetched published PDF; SHA256 recorded.')
add('remark-cohomological-and-pro-comparisons','Ogus1975','Theorem 4.6','313','same question in the cohomological setting',
 'Noetherian base; closed embedding into smooth ambient S-scheme; coherent ordinary crystal.',
 'Ordinary infinitesimal cohomology equals differential-operator cohomology on the ambient formal completion.',
 'State cohomology scope and retain noetherian hypothesis.','Read full §4 pp310-316 and visually inspected p313, including the site-definition typo recorded separately.')
add('remark-cohomological-and-pro-comparisons','Ogus1975','Corollary 4.7','314','same question in the proper cohomological setting',
 'Algebraically closed char-p k; proper Y embedded in smooth W_n(k)-scheme.',
 'Relates ordinary infinitesimal and etale cohomology with Witt coefficients.',
 'Retain the exact proper embedding hypotheses; not a category equivalence.')
add('remark-cohomological-and-pro-comparisons','Ogus1975','Theorem 4.9; Corollary 4.11','315','related cohomological statement with printed proof caveat',
 'Perfect k and smooth proper X for Theorem4.9, embedded into smooth W_n(k); algebraically closed field in Corollary4.11 and compatible integral setup.',
 'Comparison identifies Frobenius-stable crystalline contribution; source proof explicitly calls one compatibility unchecked.',
 'Record scope and source caveat; do not use this theorem as an input.','Read pp314-316; no independent repair of the author-stated unchecked compatibility is claimed.')
add('remark-cohomological-and-pro-comparisons','KatzOda1968','Theorem 1','204','same question for cohomology with connections',
 'Smooth morphism between smooth schemes over an arbitrary field; relative de Rham cohomology.',
 'Canonical integrable Gauss-Manin connection, compatible with products. In positive characteristic this does not by itself give an ordinary stratification.',
 'Credit the actual connection theorem; do not silently assert infinite Frobenius descent.','Read pp199-204, including construction and proof of integrability.')
add('remark-cohomological-and-pro-comparisons','Fiorot2011','Theorems 2.10, 5.6, 6.2','author manuscript 5-6, 12-14, 15','same question in the pro-coefficient setting',
 'Smooth separated Noetherian scheme of finite type over C; pro-coherent coefficients; derived differential complexes localized as specified.',
 'Induced-object acyclicity, derived differential-complex equivalence, and pro-crystal/stratification equivalence. Geometry remains smooth.',
 'Correct the catalogue suggestion of beyond-smooth geometry; distinguish pro-objects from ordinary inverse limits.','Read supplied LaTeX and arXivv1 statements/proof sections; journal pages433-452 identify publication, not the inspected theorem pagination.')
add('remark-cohomological-and-pro-comparisons','Shiho2000','Definitions 3.2.12-3.2.13; Proposition 3.2.14','578-580','same question in the logarithmic setting',
 'Fine log schemes with log smoothness; coherent crystals on exact log nilpotent thickenings and etale covers; formal variant uses isocoherent modules.',
 'Log stratifications and log infinitesimal crystals are equivalent; trivial-log smooth cases overlap, but singular ordinary comparison does not follow.',
 'Keep log exactness, topology, and coefficient conditions explicit.','Read fetched primary PDF pages70-72, printed578-580.')
add('remark-cohomological-and-pro-comparisons','Liu2025','Theorem 14.1','58-59','same question in the cohomological setting; later preprint',
 'Schemes locally of finite type over C; algebraic and analytic infinitesimal sites and singular cohomology.',
 'Cohomological comparison, not the ordinary singular coefficient-category equivalence of this chapter.',
 'Mark explicitly as December2,2025 preprint by Haohao Liu.','Read December2 version, not earlier August version; exact fetched hash in source manifest.')
add('lemma-test-enlargement remark-cohomological-and-pro-comparisons','Liu2025','Lemmas 12.1-12.2; Corollary 12.3','52-54','related finite-type test comparison',
 'Locally finite-type scheme over a field; source constructs finite-type receiving tests and comparison of relevant topoi/cohomology.',
 'Polynomial lifting and filtered receiving tests overlap with the chapter proof; source does not assert equivalence of all sheaf topoi merely from these lemmas.',
 'Cite as a later related account, not the source of the current independent ordinary-module proof.')

add('section-universal-homeomorphisms lemma-frobenius-divided-homeomorphism','LangerZhang2025','Theorem 2.2 (Bhatt)','6-7','same question in another coefficient and covering setting',
 'The source concerns finite locally free absolute Frobenius divided bundles on locally Noetherian F_p-schemes and arbitrary h-covers. The chapter lemma uses arbitrary quasi-coherent relative divided modules for a finite universal homeomorphism between reduced schemes locally of finite type over a perfect field. These full scopes are not nested; the F_p finite-bundle specialization is common.',
 'The source proves effective h-descent in its finite-bundle category. It is a stronger covering statement with a smaller coefficient category, not a proof of arbitrary-coefficient invariance in the chapter.',
 'Credit Bhatt as the theorem author, through the proof reproduced with his permission in the identified Langer–Zhang preprint. Retain as context, not a new theorem or a proof dependency of the arbitrary-module lemma.',
 'Coordinator and independent_core read the full setup and printed proof on pp. 5–7. Its Halpern-Leistner–Preygel and animated Frobenius inputs are imported results, not independently reconstructed here. The standalone unpublished Bhatt note was not located through either search engine; no separate citation or claim about its other contents is made.')

out=ROOT/'reviews/root_literature.tsv'
with out.open('w',newline='') as f:
 w=csv.DictWriter(f,fields,delimiter='\t');w.writeheader();w.writerows(rows)
print(f'{len(rows)} coordinator comparison rows written to {out}')
