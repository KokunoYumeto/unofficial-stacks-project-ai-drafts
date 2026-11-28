# Last primary-source leads: actual search and reading receipt

Date: 2026-11-28 (UTC). Reader: GPT-6 Astra Pro, effort not exposed, `/root/independent_singular`. This is a targeted source/credit check after the independent mathematical reconstructions were frozen; it is not a fresh independent proof or a distinct-model review.

## Saavedra Rivano: resolved by obtaining the actual book

The lead is Langer–Zhang, arXiv:2510.10582v1, introduction p. 1 and bibliography p. 20 ([Bha]) and p. 21 ([SR72]), citing Saavedra Rivano, *Catégories Tannakiennes*, LNM 265, VI §1.2. Exact-title searches with the first search engine initially returned the short 1972 BSMF paper, pp. 417–430. That paper is not the cited book and does not establish receipt of VI §1.2. The official Springer book page and chapter DOI 10.1007/BFb0059115 establish the chapter identity and printed range 305–379, but the public chapter preview contains only its two-page table of contents, pp. 305–306.

A second-engine search returned the distinct Columbia book file:

https://www.math.columbia.edu/~dejong/tannakian/1972_Book_Cat%C3%A9goriesTannakiennes.pdf

Downloaded source path: `work/fetched/singular/SaavedraRivano1972_book.pdf` (416 PDF pages; 19,722,537 bytes). SHA-256: `f4f9a76ec6dc415545ed81b31971adea1154d0a6b89bc45f1500e7aa48daf02d`. The source bytes and extracted text remain outside the deliverable. The cover, publication identity, and relevant text were read. Printed pp. 312–316 were read from the local PDF text; printed p. 314 (PDF page 312) was also rendered and visually inspected at `work/rendered/saavedra_pdf312.png`.

### Exact earlier statement

Saavedra Rivano (1972), VI §1.2.1, final paragraph, printed p. 314: if X is locally of finite type over a field k and E is a coherent module with a stratification relative to k, then E is finite locally free. The general field and local-finite-type assumptions begin on p. 312; the definition via compatible finite diagonal neighborhoods occupies pp. 312–313. There is no smoothness, reducedness, characteristic, or perfectness assumption in this paragraph.

The source proof reduces to a complete local ring and then an Artinian local ring, where ordinary descent is invoked. Its short Artinian description suppresses the preliminary residue-field/base-field reduction: for an arbitrary local Artinian k-algebra, the formal diagonal need not equal the whole product without such a reduction. The standard faithfully flat field-extension reduction makes the argument precise. The chapter's independently supplied rational-point/base-change argument gives the needed detail; no dependence on an unproved field-generalization is introduced.

This is an earlier published source than Berthelot–Ogus (1978), Proposition 2.16 and Note 2.17, for the local-freeness input in `proposition-comparison-over-field`. It is a **step of the unit's proof**, not a source for the entire singular ordinary-crystal comparison and the conclusion on every arbitrary classical test. The latter are supplied by the chapter's preceding comparison theorems. Source atom: `E:STACKS_EXT_01_LIBRARY:SaavedraRivano1972-vi-1.2.1-local-freeness`.

The same inspected page also contains VI §1.2.1.1: for smooth X over a characteristic-zero field, coherent stratifications are equivalent to integrable connections; and VI §1.2.2: for connected X locally of finite type over k, coherent stratified modules form a Tannakian category, with fiber functors after choosing a point over a field extension. Those are separately identified statements and must not be conflated with §1.2.1 or with the chapter's full coefficient comparison.

Bibliographic identity: Saavedra Rivano, N. (1972). *Catégories Tannakiennes*. Lecture Notes in Mathematics, 265. Springer-Verlag. https://doi.org/10.1007/BFb0059108 . Book first published 1972; Springer electronic metadata dates in 2006 do not change the historical publication date.

## Bhatt's standalone note: searched, not received

The exact Langer–Zhang citation reads B. Bhatt, *Notes on infinitesimal crystals in characteristic p*, preprint; it supplies no URL or date. In the introduction p. 1, Langer–Zhang attributes the F-finite Noetherian coherent stratification/F-divided-bundle comparison to its Theorem 2.1. In §2, they cite Proposition 1.3 for finite local freeness, Lemma 1.1 for nilpotent invariance, and Theorem 3.2 for h-descent. Exact-title/author searches in the first engine returned the Langer–Zhang reference rather than a public primary note; the author-page open returned HTTP403. Root independently tried both engines. No page numbers or firsthand theorem verification for the standalone note are claimed.

Langer–Zhang explicitly reproduces Bhatt's h-descent theorem and proof as Theorem 2.2; root, the core worker, and this worker read the complete reproduced proof directly on pp. 6–7, with the setup on pp. 5–6. This is an exact source-scope and attribution check; the deeper HLP23 and BS17 inputs are identified rather than independently reproved in this run. Thus an accessible, precisely credited primary presentation exists for that h-descent assertion. The chapter's conclusions do not rely on the inaccessible note: the actual comparison and invariance statements have their independent proofs and the already-read published sources recorded in the chapter. The note remains a transparently recorded bibliographical lead, not an unverified proof dependency or an asserted earliest-result source.


## Later direct checks in this targeted turn

The source definition pages 313 and 315 were also visually inspected. The bibliography entry on printed p. 408 identifies Grothendieck [4] as the 1968 Crystals chapter. Its Appendix, printed pp. 356–357, was read directly in the supplied scan; it gives the definitions and the smooth characteristic-zero connection comparison, without the general coherent local-freeness claim. The chapter therefore credits Saavedra VI §1.2.1 as the earlier received published local-freeness statement and retains Grothendieck for the definition ancestry already recorded elsewhere. No first-ever world-literature priority claim is made.

The modern Tannakian conclusion of VI §1.2.2 is not imported into the chapter: the book uses its own conventions, and connectedness alone would not impose End(1)=k in the modern neutral formulation (e.g. Spec(L) for a finite separable extension L/k). Only the precisely matching local-freeness assertion receives the new source atom.
