#!/usr/bin/env python3
"""Reproduce the checked integration from the attached chapter and new fragments.

The initial integration is reproducible; later expert/reader corrections are
applied directly to the final chapter and recorded in CHANGES.md.
"""
from pathlib import Path
import re
import json

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT.parent / 'input'
old = INPUT / 'previous/STACKS_EXT_01_final/chapter/stratifications.tex'
text = old.read_text()
old_labels = re.findall(r'\\label\{([^}]+)\}', text)

def unit_span(source, label):
    mark = source.index('\\label{' + label + '}')
    starts = list(re.finditer(r'\\begin\{(definition|lemma|proposition|theorem|remark|example)\}', source[:mark]))
    start = starts[-1].start()
    kind = starts[-1].group(1)
    end = source.index('\\end{' + kind + '}', mark) + len('\\end{' + kind + '}')
    proof = re.match(r'\s*\\begin\{proof\}', source[end:])
    if proof:
        end = source.index('\\end{proof}', end) + len('\\end{proof}')
    return start, end

def get(source, label):
    a,b=unit_span(source,label)
    result=source[a:b]
    # The pinned reference environment is suppressed in print. Credits must show.
    return result.replace('\\begin{reference}\n','').replace('\\end{reference}\n','')

def replace(label, new):
    global text
    a,b=unit_span(text,label); text=text[:a]+new+text[b:]

def after(label, new):
    global text
    _,b=unit_span(text,label);text=text[:b]+'\n\n'+new+text[b:]

core=(ROOT/'reviews/core_revision.tex').read_text()
fro=(ROOT/'reviews/frobenius_revision.tex').read_text()
sin=(ROOT/'reviews/singular_revision.tex').read_text().replace('{BerthelotOgus}', '{BerthelotOgus1978}')
own=(ROOT/'reviews/root_revision.tex').read_text()

for label in ['lemma-test-enlargement','remark-derived-comparison','lemma-lift-stratification']:
    replace(label,get(core,label))
after('lemma-completed-cech',get(core,'remark-completed-cech-literature'))
after('remark-derived-comparison',get(core,'remark-derived-de-rham-literature'))
replace('remark-formally-smooth-comparison',get(own,'remark-formally-smooth-comparison'))
after('definition-stratification',get(own,'remark-differential-operators'))
after('lemma-test-enlargement',get(own,'remark-divided-power-comparison'))

intro=r'''\noindent
An ordinary infinitesimal crystal assigns modules to nilpotent
thickenings with Cartesian ordinary tensor pullbacks. An ordinary
stratification records compatible identifications on all finite
diagonal neighbourhoods. We compare these categories, including
singular schemes, arbitrary nilpotent tests, and the distinction between
coherent, flat, and arbitrary quasi-coherent coefficients.
The tests here do not carry divided powers; the comparison with the
different categories in Crystalline Cohomology, Definition
\ref{crystalline-definition-modules}, is explained in
Remark \ref{remark-divided-power-comparison}.

Grothendieck proposed the flat locally finitely presented comparison
with a locally Noetherian base and coherent modules in his 1966 notes
\cite[\S 1.8, manuscript pp. 4--5, images 6--7]{GrothendieckNotes}.
Theorem \ref{theorem-coherent-comparison} proves this assertion in every
characteristic. Theorem \ref{theorem-flat-comparison} treats arbitrary
flat coefficients under the same geometric hypotheses. The ordinary
comparison on a formally smooth scheme is classical
\cite[\S 4.2, pp. 332--334]{Grothendieck1968},
\cite[Proposition 2.11, pp. 2.13--2.15]{BerthelotOgus1978}.
The additional assertion here is the flat, possibly singular case.
It uses Jiang's derived comparison
\cite[Theorem 6.3, pp. 33--34]{Jiang}, together with the graph-completed
ordinary descent, lifting, degree-zero extraction, and arbitrary-test
arguments given below. In particular the ordinary coherent assertion
does not require the coefficients to be flat, and the flat assertion
does not require finite rank.

In characteristic $p$, the smooth finite-rank equivalence with
Frobenius divided modules is Katz's theorem, published by Gieseker
\cite[Theorem 1.3, pp. 4--5]{Gieseker1975}. Berthelot already proves
the smooth arbitrary-module result over arbitrary characteristic-$p$
bases and over suitable nilpotent bases with Frobenius liftings
\cite[Theorem 2.4, pp. 454--455]{Berthelot2012}.
Theorem \ref{theorem-frobenius-divided} establishes the ordinary
crystal description for possibly nonsmooth $X/S$, and comparison with
stratifications when relative Frobenius is pure. Its earlier
kernel-pair construction is credited to Ogus at the point of use;
effective descent for pure maps is due to Joyal--Tierney and
Mesablishvili \cite[Theorem 4, p. 41]{Mesablishvili}.
Theorem \ref{theorem-smooth-lifted-frobenius} records the smooth lifted
form as a consequence of Berthelot's theorem, without claiming a
nonsmooth mixed-characteristic extension.

The node and cuspidal examples clarify the range of the result.
The latter uses Ben-Zvi--Nevins invariance of ordinary stratifications
\cite[Theorem 3.11(2), pp. 11--12; Theorem 4.3, pp. 14--15;
Remark 4.5, p. 16]{BenZviNevins} and Frobenius divided invariance;
the coherent predecessor of that invariance is
\cite[Proposition 3.3(ii), p. 261]{EsnaultSrinivas2016}.
Finite local freeness over an arbitrary field is already stated by
Saavedra Rivano \cite[VI, Section 1.2.1, p. 314]{SaavedraRivano1972};
see also \cite[Note 2.17, p. 2.22]{BerthelotOgus1978}, and the broader
fibred-category formulation in
\cite[Theorem 6.8(3)--(4), pp. 22--25]{ToniniZhang}.
The two finite-free counterexample families strengthen the geometric
setting of the earlier failure in
\cite[Example 6.16, p. 26]{ToniniZhang}: they separately show the
need for a base hypothesis and a coefficient hypothesis.

These extensions and combinations are the contributions established
in the supplied paper and checked in this chapter. The cited smooth,
local-freeness, pure-descent, and cuspidal stratification theorems are
prior results. Cohomological, pro-module, and logarithmic comparisons
have their own hypotheses, summarized in
Remark \ref{remark-cohomological-and-pro-comparisons}.
Grothendieck's warning in \S 1.9 is addressed by the precise distinction
between Cartier descent and infinite division, and by
Example \ref{example-cartier-without-stratification}.

This is an AI-written extension of the Stacks Project. Its original
arguments and exposition were produced and checked by instances of
GPT-6 Astra Pro. The statement-only reconstructions recorded with this
chapter are by separate instances of the same model; they are neither
human checks nor formal verification. No Stacks tags are assigned here.
'''
a=text.index('\\noindent',text.index('\\label{section-introduction}'))
b=text.index('\\section{Diagonal neighbourhoods',a)
text=text[:a]+intro+'\n'+text[b:]
text=text.replace('% AI-written extension chapter, run STACKS_EXT_01, 27 November 2026.',
 '% AI-written extension chapter; revised run STACKS_EXT_01_LIBRARY, 28 November 2026.')

text=text.replace('For two factors this is the principal-parts construction of Algebra,',
 r'''The construction is classical: see
\cite[IV, 16.1.2, pp. 5--6; 16.3.1--16.3.4, pp. 14--15]{EGAFour1967}.
The source uses the diagonal immersion and local principal parts, so
global separatedness is not required. For two factors this is also the
principal-parts construction of Algebra,''')
after('definition-stratification',r'''\noindent
This is the ordinary notion in
\cite[Definition 2.10, pp. 2.11--2.12]{BerthelotOgus1978}.
The equivalent transitivity formulation on triple diagonal
neighbourhoods is \cite[II, Proposition 1.3.3, pp. 96--97]{Berthelot1974}.
Its pullback comparison for three lifts through a nilpotent immersion
is \cite[II, Proposition 1.3.7, p. 99]{Berthelot1974}.''')
after('remark-restriction',r'''\noindent
This restriction is the classical crystal-to-stratification
construction of \cite[\S 4.2, pp. 332--334]{Grothendieck1968}.
We keep its ordinary tensor convention on every test.''')
text=text.replace('All completions in this section are taken over Noetherian rings.',
 r'''Ordinary faithfully flat descent is
\cite[VIII, Theorem 1.1 and Corollaries 1.2--1.3, p. 196]{SGAOne1971};
see also \cite[Theorems 4.21 and 4.23, manuscript pp. 84--86]{Vistoli2005}.
The graph-completed assertion below is a separate consequence of
flat completion and a split reduction. All completions in this
section are taken over Noetherian rings.''')

for lab,credit in {
'theorem-coherent-comparison':r'''This is the ordinary coherent consequence of
\cite[Theorem 6.3, pp. 33--34]{Jiang} under the hypotheses specified in
Remark \ref{remark-derived-comparison}. The smooth case is already
\cite[Proposition 2.11, pp. 2.13--2.15]{BerthelotOgus1978}; the
lifting, degree-zero passage, ordinary full faithfulness, and
arbitrary-test extension supply the singular case below.''',
'theorem-flat-comparison':r'''The derived input is
\cite[Theorem 6.3, pp. 33--34]{Jiang}. The ordinary assertion here
permits arbitrary-rank flat coefficients and singular $X/S$.
For smooth $X/S$ the arbitrary-module result is already
\cite[Proposition 2.11, pp. 2.13--2.15]{BerthelotOgus1978}.'''
}.items():
    a,_=unit_span(text,lab);text=text[:a]+'\\noindent\n'+credit+'\n\n'+text[a:]

field=sin[sin.index('\\noindent'):sin.index('% INSERT before lemma-frobenius-divided-homeomorphism.')].strip()
a=text.index('\\label{section-field}')+len('\\label{section-field}')
b=text.index('\\begin{proposition}',a);text=text[:a]+'\n\n'+field+'\n\n'+text[b:]
fintro=fro[fro.index('\\noindent'):fro.index('% REPLACE the first two sentences')].strip()
a,_=unit_span(text,'theorem-frobenius-divided');text=text[:a]+fintro+'\n\n'+text[a:]
text=text.replace('By Lemma \\ref{lemma-test-enlargement}, it suffices to use the big\ninfinitesimal site. We first construct a crystal from a divided system.',
 'The construction below works on either infinitesimal site.\nWe first construct a crystal from a divided system.')
start=text.index('D^{d(q-1)+1}')
end=text.index('$$',start)+2
text=text[:end]+r'''
The kernel-pair identity, including products with more factors, is
already in \cite[Remark 4.12, pp. 315--316]{Ogus1975}.
The displayed bound makes its cofinality with ordinary powers explicit.
'''+text[end:]
after('theorem-frobenius-divided',get(fro,'remark-cartier-versus-infinite-descent')+'\n\n'+get(fro,'example-cartier-without-stratification'))
after('example-relative-node',get(fro,'theorem-smooth-lifted-frobenius'))
node=fro[fro.index('\\noindent',fro.index('% OPTIONAL ADDITION')):fro.index('% INSERT after the characteristic-p examples')].strip()
after('example-relative-node',node)
after('theorem-smooth-lifted-frobenius',fro[fro.rindex('\\noindent'):].strip())
after('remark-cartier-versus-infinite-descent',r'''\noindent
For earlier Cartier-operation results in a different formulation, see
\cite[Theorem 1, pp. 6-08--6-10; Theorem 2, pp. 6-14--6-16]{Seshadri1959}.
These concern logarithmic differentials and height-one quotients of
$p$-closed foliations, respectively; the arbitrary-module connection
equivalence used here is the precise statement of Katz cited above.''')

uh=sin[sin.index('\\noindent',sin.index('% INSERT before lemma-frobenius-divided-homeomorphism.')):sin.index('% REPLACE the Ben-Zvi--Nevins')].strip()
a,_=unit_span(text,'lemma-frobenius-divided-homeomorphism');text=text[:a]+uh+'\n\n'+text[a:]
cusp=sin[sin.index('\\noindent',sin.index('% REPLACE the Ben-Zvi--Nevins')):sin.index('% OPTIONAL REPLACEMENT')].strip()
a=text.index('\\noindent\nWe also use a published result on cuspidal quotients.')
b=text.index('\\begin{proposition}',a);text=text[:a]+cusp+'\n\n'+text[b:]
counter=sin[sin.index('\\noindent',sin.index('% INSERT in section-counterexamples')):sin.index('% OPTIONAL INSERTION')].strip()
a,_=unit_span(text,'lemma-invisible-section');text=text[:a]+counter+'\n\n'+text[a:]
cohom=get(own,'remark-cohomological-and-pro-comparisons')
derived=sin[sin.index('\\noindent',sin.index('% OPTIONAL INSERTION')):].strip()
cohom=cohom.replace('\\end{remark}', '\n'+derived+'\n\\end{remark}')
a=text.index('\\section{Scope and remaining questions}');text=text[:a]+cohom+'\n\n'+text[a:]

scope=r'''\noindent
The qualified assertion of Grothendieck's \S 1.8 is proved by
Theorem \ref{theorem-coherent-comparison}: the base is locally
Noetherian, the morphism is flat and locally of finite presentation,
and the evaluation is coherent. The flat-valued theorem allows
arbitrary rank. Their smooth cases and the local freeness statement
over a field were already classical; the ordinary singular comparison
and its exact passage from the derived input are the additional steps.

For arbitrary quasi-coherent coefficients, the results compared here
do not provide a general characterization of flat finitely presented
morphisms for which restriction is an equivalence. Formal smoothness
gives one classical sufficient condition. Pure relative Frobenius
gives another in characteristic $p$, including the node, but the cusp
shows that purity is not necessary. The mixed-characteristic lifted
theorem retains smoothness and chosen lifts. It therefore does not
settle the corresponding nonsmooth question.

The counterexamples delimit two possible extensions.
Example \ref{example-noetherian-nonfaithfulness} rules out a theorem
for all quasi-coherent coefficients over all Noetherian bases, even
for a finite free complete-intersection family. Example
\ref{example-nonnoetherian-nonfaithfulness} rules out removing the
base condition even for rank-one locally free coefficients.
Finding useful weaker base assumptions for the coherent comparison
is left open by these arguments. In particular, no assertion for all
coherent or weakly proregular base rings is proved here.

The results for PD crystals, pro-coherent coefficients, logarithmic
thickenings, and derived differential-operator categories cited above
answer related questions in different categories. Their hypotheses
and pullback conventions must be retained when using them. Likewise,
the cohomological comparisons do not establish an ordinary
coefficient-category equivalence merely by taking zeroth cohomology;
the boundedness argument of Remark \ref{remark-nilpotent-connectivity}
is the step that justifies that operation in this chapter.
'''
a=text.index('\\noindent',text.index('\\label{section-scope}'));b=text.index('\\input{chapters}',a)
text=text[:a]+scope+'\n'+text[b:]
(ROOT/'chapter/stratifications.tex').write_text(text)

bib=(old.parent/'stratifications.bib').read_text()
for name in ['root','core','frobenius','singular']:
    addition=(ROOT/f'reviews/{name}_bibliography.bib').read_text()
    if name=='root':addition=addition.replace('Liu, Shizhang','Liu, Haohao')
    if name=='singular':
        addition=re.sub(r'@book\{BerthelotOgus,.*?\n\}', '', addition,flags=re.S)
    bib+='\n'+addition
(ROOT/'chapter/stratifications.bib').write_text(bib)
labels=re.findall(r'\\label\{([^}]+)\}',text)
assert len(labels)==len(set(labels))
assert set(old_labels)<=set(labels)
result={'original_units':len(old_labels),'revised_units':len(labels),
        'added_labels':[l for l in labels if l not in old_labels],
        'all_original_labels_retained':True,'hidden_reference_environments':text.count('\\begin{reference}')}
(ROOT/'program_outputs/integration.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
