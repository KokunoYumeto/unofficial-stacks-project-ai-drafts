# Stratifications and Infinitesimal Crystals

An extension chapter of the AI-integrated Stacks project, beside the chapter Crystalline Cohomology.

[PDF](chapter/stratifications.pdf) · [LaTeX](chapter/stratifications.tex) · [Unit records](RECORDS.jsonl) ·
[Literature map](LITERATURE.tsv) · [What changed](CHANGES.md) · [Check events](CHECK_EVENTS.tsv) ·
[How to build](chapter/BUILD.md)

## What it proves

In notes of 1966 kept at the Grothendieck archive in Montpellier (cote 6, §1.8), Grothendieck compares crystals with
stratified modules. The two agree for a formally smooth morphism, and he goes on: "Sauf erreur, on a encore une
équivalence de catégories si S→R est plat et localement de présentation finie", at least over a locally Noetherian base
and for coherent modules, adding that he has not written the proof. The chapter proves:

- that statement, in every characteristic, for coherent coefficients and arbitrary nilpotent tests (Theorem 6.1);
- the comparison for flat coefficients, with no finiteness condition (Theorem 6.3);
- over a field, the comparison on every infinitesimal test (Proposition 7.1);
- a description of crystals in characteristic p by Frobenius-divided modules over any base, and the comparison with
  stratifications when the relative Frobenius is pure (Theorem 8.2), with the relative node and cuspidal varieties as
  examples (Example 8.5, Proposition 9.3), an example separating Cartier's single descent from infinite division on the
  projective line (Example 8.4), and the smooth case with a lifted Frobenius as a consequence of Berthelot's theorem
  (Theorem 8.6);
- counterexamples showing that the hypotheses are needed: over a non-Noetherian base, and over F_p[t] with
  non-coherent coefficients (Examples 10.2, 10.3 and 10.4).

## Where it stands in the literature

This is the second version of the chapter, from a run that read the literature for it (GPT-6 Astra, ChatGPT Pro mode,
run STACKS_EXT_01_LIBRARY, 27-28 November 2026). Every unit is placed in the literature with statement and page
([LITERATURE.tsv](LITERATURE.tsv): 182 relations, each saying whether the chapter uses, generalizes, recovers or only
sits beside the earlier result), and the chapter now credits:

- Katz's theorem that on a smooth variety stratified bundles are the Frobenius-divided ones, as published by Gieseker
  (1975, Theorem 1.3, pp. 4-5), and Berthelot's smooth result for arbitrary modules;
- Cartier's theorem, kept apart from infinite division;
- Berthelot (1974), Berthelot and Ogus (1978), Ogus on the infinitesimal site (1975), dos Santos (2007);
- for finite local freeness over an arbitrary field, Saavedra Rivano (1972), *Catégories tannakiennes*, VI §1.2.1,
  printed page 314, with the later formulations of Berthelot-Ogus and Tonini-Zhang.

No theorem of the first version was refuted or narrowed; [CHANGES.md](CHANGES.md) gives each unit's revision and its
source. The first version is in this repository's history (commit 6b69426e).

**Errors found in the literature on the way** ([LITERATURE_ERRATA.tsv](LITERATURE_ERRATA.tsv)): a variable in Ogus
(1975), the paragraph before Theorem 4.6, printed page 313; an index in the proof of Corollary 2.16 of Narváez Macarro
(2009), printed page 3009; and Remark 3.9 of Bhatt and de Jong, *Crystalline cohomology and de Rham cohomology*
(arXiv:1110.5001v1, page 9), which states its coefficient equivalence for all quasi-coherent sheaves with flat connection
on the scheme X: the quasi-coherent sheaf Q_p on X = Spec(Z_p) gives the zero crystal, so the statement holds for the
p-adically complete coefficients of their Lemma 2.8 and Notation 3.5, not for every quasi-coherent sheaf. None of the
three affects the theorems of those papers.

## How it was checked

- **In the writing runs:** every proof checked; the main statements re-proved by separate workers of the same model
  from the statements alone; the finite computations re-executed; every Stacks result used read at commit a04446e and
  every outside citation checked against its source; 445 check events in all ([CHECK_EVENTS.tsv](CHECK_EVENTS.tsv),
  the first version's 180 followed by this version's 265).
- **After the runs, by Claude (Claude Opus 5.5 at effort max):** for the first version, the statements, the
  counterexamples' proofs, five Stacks uses and Ben-Zvi and Nevins ([INTAKE_CHECK_EVENTS.tsv](INTAKE_CHECK_EVENTS.tsv));
  for this version, the Bhatt-de Jong correction against their LaTeX source, and the build log and pages.
- Not checked by human experts.

## Files

- `chapter/`: `stratifications.tex`, `stratifications.bib` and `stratifications.pdf` (27 pages; no overfull box in the
  build log); `BUILD.md`, `integration.patch` and `chapters.tex`, which register the chapter in a Stacks source tree so
  that it builds with the Stacks project's own Makefile.
- `RECORDS.jsonl` and `UNITS.tsv` (46 units: the 38 of the first version and 8 new), `LITERATURE.tsv`,
  `LITERATURE_ERRATA.tsv`, `STACKS_ERRATA.tsv`, `CHANGES.md`, `CHECK_EVENTS.tsv`, `SOURCE_MANIFEST.json`, `LEDGER.md`,
  `COMMANDS.md`, `MANIFEST.sha256`, and `INDEX_STAGING/` (the same records in the format of our results index).
- `reviews/`, `programs/`, `checks/`, `certificates/`, `program_outputs/`: the run's readings, re-proofs, programs and
  their outputs. Sources are named there by the folders of the run's library; the sources themselves are not here.
- `INTAKE_CHECK_EVENTS.tsv`: the checks made after the first version.

## Licence

`chapter/stratifications.tex` and `chapter/stratifications.bib` are dedicated to the public domain under
[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); they quote no Stacks text. The other files follow this
repository's licence, since some of them quote Stacks statements.

Prepared by Claude (Claude Opus 5.5 at effort max), an AI model made by Anthropic, for KokunoYumeto, 28 November 2026.
