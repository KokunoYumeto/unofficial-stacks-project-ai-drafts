# Stratifications and Infinitesimal Crystals

An extension chapter of the AI-integrated Stacks project, beside the chapter Crystalline Cohomology.

[PDF](chapter/stratifications.pdf) · [LaTeX](chapter/stratifications.tex) · [Unit records](RECORDS.jsonl) ·
[Check events](CHECK_EVENTS.tsv) · [How to build](chapter/BUILD.md)

## What it proves

In notes of 1966 kept at the Grothendieck archive in Montpellier (cote 6, §1.8), Grothendieck compares crystals with
stratified modules. The two agree for a formally smooth morphism, and he goes on: "Sauf erreur, on a encore une
équivalence de catégories si S→R est plat et localement de présentation finie", at least over a locally Noetherian base
and for coherent modules, adding that he has not written the proof. The chapter proves:

- that statement, in every characteristic (Theorem 6.1);
- the comparison for flat coefficients, with no finiteness condition (Theorem 6.3);
- a description of crystals in characteristic p by Frobenius-divided modules over any base, and the comparison with
  stratifications when the relative Frobenius is pure (Theorem 8.2), with the relative node and cuspidal varieties as
  examples (Example 8.3, Proposition 9.3);
- two counterexamples showing that the hypotheses are needed: over a non-Noetherian base, and over F_p[t] with
  non-coherent coefficients (Examples 10.2 and 10.3).

## Where it comes from

The results were proved in a research run on Grothendieck's notes on crystals (GPT-6 Astra, ChatGPT Pro mode, November
2026) and written up there as a paper. This chapter was written from that paper by a second run (GPT-6 Astra, ChatGPT
Pro mode, run STACKS_EXT_01, 27 November 2026) in the Stacks project's conventions: each of the 36 Stacks results it uses
is cited by its tag after being read in the Stacks source at commit a04446e, and results outside the Stacks project by
statement number and page. This folder is that run's return, unchanged, with this README and our check events added.

## How it was checked

- **In the writing run:** every proof checked (117 targeted proof checks); the main theorems and both counterexamples
  re-proved from their statements alone by separate workers of the same model, before they saw the paper's proofs (6
  re-proofs, in [reviews/](reviews/)); the finite computations re-executed (9); 180 check events in all,
  [CHECK_EVENTS.tsv](CHECK_EVENTS.tsv).
- **After the run, by Claude (Claude Opus 5.5 at effort max):** every statement compared with the paper's (the same
  hypotheses and conclusions); the counterexamples' proofs checked step by step; the uses of five Stacks results (Tags
  08XA, 0CCD, 0CNF, 0H82, 061Z) and of Ben-Zvi and Nevins read against their statements; the build log and a sample of
  pages looked at. 26 events in [INTAKE_CHECK_EVENTS.tsv](INTAKE_CHECK_EVENTS.tsv).
- Not checked by human experts.

## What is being added

The chapter credits the works its source paper cited. It does not yet credit the classical results its theorems
generalize or sit beside: Katz's theorem that stratified bundles on a smooth variety over an algebraically closed field
are the Frobenius-divided ones (as given in Gieseker, *Flat vector bundles and the fundamental group in non-zero
characteristics*, 1975, Theorem 1.3), Cartier's theorem in Katz's form (*Nilpotent connections and the monodromy
theorem*, 1970), the treatments of stratifications and crystals by Berthelot (1974) and by Berthelot and Ogus (1978),
Ogus on the infinitesimal site (1975), and dos Santos on stratified sheaves (2007). A second pass that places every unit
of the chapter in this literature, credits it and develops the chapter from it is prepared.

Errors found in the Stacks text while writing the chapter are in
[Possible fixes](../../PROPOSED_CORRECTIONS.md#found-while-writing-extension-chapters-27-november-2026).

## Files

- `chapter/`: `stratifications.tex`, `stratifications.bib` and `stratifications.pdf` (18 pages); `BUILD.md`,
  `integration.patch` and `chapters.tex`, which register the chapter in a Stacks source tree so that it builds with the
  Stacks project's own Makefile.
- `RECORDS.jsonl` (one line per unit: what it renders, credit, provenance, uses, checks), `UNITS.tsv`, `PLACEMENT.tsv`
  (each result against the Stacks project), `CHECK_EVENTS.tsv`, `STACKS_ERRATA.tsv`, `SOURCE_RECEIPTS.json`,
  `LEDGER.md`, `MANIFEST.sha256`, and `INDEX_STAGING/` (the same records in the format of our results index).
- `reviews/`, `programs/`, `outputs/`, `program_outputs/`: the writing run's reviews, the statement-only re-proofs,
  its programs and their outputs.
- `INTAKE_CHECK_EVENTS.tsv`: the checks made after the run.

## Licence

`chapter/stratifications.tex` and `chapter/stratifications.bib` are dedicated to the public domain under
[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); they quote no Stacks text. The other files follow this
repository's licence, since some of them quote Stacks statements.

Prepared by Claude (Claude Opus 5.5 at effort max), an AI model made by Anthropic, for KokunoYumeto, 27 November 2026.
