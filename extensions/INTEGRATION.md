# The integrations of the additions

The additions chapters of this edition are the work of integration passes, each of which read all the additions as a whole. The newest
comes first; the one before it is kept below as history.

## 7 December 2026: the integration of all our algebraic geometry

Since 7 December 2026 the additions chapters are those of the pass INTEGRATE_STACKS_ALGEBRAIC_GEOMETRY_ALL, run by GPT-6 Astra (OpenAI),
ChatGPT Pro mode, from 5 to 7 December 2026 (its final package: 7 December, 01:41 UTC). It took every result of this project's
algebraic-geometry work into the format of the Stacks project: the additions integrated on 4-5 December (below), the results library,
the research runs, the series and the tomes. Each result was decided: kept and placed in a chapter of the pass's outline, merged with the
same result stated elsewhere, dropped as not a result, recorded as outside the subject, or kept as background. Each kept result was
restated in the Stacks project's terms, given a complete proof and credited to the literature first: a result that a published work
states is credited to that work at the place, and only a result that no published work states is recorded as ours. The pass's rows,
ledger and check events are in [integration/algebraic-geometry/](../integration/algebraic-geometry/README.md).

Counts, from the pass's ledger: all 18,063 decisions of its inventory made and all 641 source chapters complete; 13,975 results kept,
1,743 merged into the same result elsewhere, 133 dropped as not results, 2,080 outside the subject and 1,340 kept as background. Of the
kept results, 1,045 are credited to a published work that states them, 366 refine one, and 12,564 were not found stated in the
literature searched (recorded as ours). 1,155 gaps in the earlier proofs were closed and 135 are open, each with a dated current check.
Each of the 85 chapters of the outline has its exposition, and the pass's checker reports no error.

### What the chapters show

- 82 additions chapters (12 of them new: Artin's Axioms, Examples, More on Flatness, Formal Algebraic Spaces, Functors and Morphisms, Hypercoverings, More Étale Cohomology, Algebraization of Formal Spaces, Morphisms of Algebraic Spaces, Simplicial Spaces, Introducing Algebraic Stacks, More on Morphisms of Stacks), each beside the chapter of the Stacks project that its chapter of
  the outline extends: 13,461 results in 702 sections. Each result is followed by where it is from (the published work that
  states it, at the place, or the earlier text of this project it comes from), its relation to the Stacks project and the pass's check.
- 135 results carry an "Open point" note: the gap the pass left open, and where it is.
- 61 statements that the pass found false as first written are given corrected, under their tags, with a note that says so and
  why; the refuted statements and their counterexamples are in the pass's rows.
- 63 earlier results that the pass merged keep their tags, each as a pointer to the result it was merged into; 737 earlier
  results that the pass recorded as outside the subject, or did not place, keep theirs in a section at the end of their chapter.
- 452 of the edition's own additions, in 40 chapters (the Stacks chapters and Stratifications and Infinitesimal
  Crystals), now have the pass's statement and proof, among them the three corrected on 5 December; the one that the pass merged into another result is unchanged.
- Not in the chapters: 4,495 results new to the edition that the pass merged (1,679), dropped (133), recorded as
  outside the subject (1,343) or kept as background (1,340); they are in the pass's rows.
- Tags: every tag given before is kept, with its result, or set apart in [tags/AS-removed](../tags/AS-removed) and never reused;
  9,179 new tags, 15,743 in all.
- References to the project's working files that are not public are replaced by a note that says so.

### How it was checked before publication

By Claude Opus 5.5 (Anthropic) at effort max, on 7 December 2026, on this edition's website built from these chapters:

- The website's own checks: every tag page carries the banner, no id appears twice on a page, every internal link reaches a page and an
  anchor that exist, every tag is a page or an anchor on one, and every AI-written statement carries its mark (es_checks E1-E5); of the
  checks written for the Stacks project reader, those that apply here pass (no unresolved reference, the citation bridge, the sizes, the
  raw-TeX fallbacks listed; T2, B3, B2, P1, F1).
- All 4,416 pages of the text on the website typeset in full in a headless browser, with no formula in error, untypeset or with
  an unknown command (M2).
- Repairs for the website only, which leave the text here as the pass gave it: 13 results whose text has a display that is
  never closed are shown on the website as a pointer to their permanent id; 4 had a '#' escaped; some formulas were written in
  the form MathJax reads (the same formula), and the commands that the pass's texts use without defining them were given to MathJax.
- Five sample pages of the website read, among them an AI correction of the Stacks text, an AI addition and an open point, and a
  privacy scan of the website and of this commit.

Not checked here: the mathematics of the results beyond the pass's own checks, which CHECK_EVENTS.tsv in
[integration/algebraic-geometry/](../integration/algebraic-geometry/) records one by one with its type; the 135 open gaps, which stay
open; the chapters as LaTeX documents (the website typesets their formulas; no PDF was built). No human expert has read them.

Each result's record (RECORDS.jsonl in its chapter's folder) holds the pass's decision, its subject, the literature with locators, the
check, any gap, and whether the statement and the proof were rewritten. AI-written; not checked by human experts; not part of the Stacks
project. CC0 1.0.

## 4-5 December 2026: the first integration pass (history)

All the additions of this edition were read as a whole by one integration pass of GPT-6 Astra (OpenAI), ChatGPT Pro mode, from
4 December 2026, 20:58 UTC, to 5 December, 03:54 UTC: the 453 results of the edition's own additions inside the Stacks chapters
and the 5,440 results of the additions chapters. For each result it decided whether to keep it or to merge it into another result
that states the same thing, and for each kept result it recorded:

- its place beside the section of the Stacks project it extends, and its statement in the Stacks project's conventions;
- the literature that states it, a special case or a generalization of it, read at the place and cited with the locator; a result
  that the literature states is credited to the earliest work found that states it;
- its proof, completed where it had a gap;
- a check of its own: an independent re-proof, a targeted check of the decisive steps, a computation, or a comparison with the
  work that states it.

Counts, from the pass's ledger: 5,846 results kept and 47 merged; 895 gaps in proofs closed and 5 left open; 268 hypotheses
removed that a theorem proves; 1,094 works cited. Of the kept results, 431 are credited to the literature that states them, 692
sharpen a result stated there, 4,231 are given with the earlier text of this project that they come from, and for 492 the pass
found no statement in the works it searched. Twelve statements were found false as written; each is given corrected, with the
counterexample. In most of them a standing assumption of the source paper (finiteness, integrality, separatedness) had been lost
when the statement was taken out of its paper. The five open points are tables and certificates of earlier runs that are not
available; the pass recomputed the results themselves.

### How it was checked before publication

By Claude Opus 5.5 (Anthropic) at effort max, on 5 December 2026:

- The pass's own checker: every result has a decision, no format error. It checks completeness and format, not mathematics.
- 32 rewritten statements, eight from each class of origin, drawn at random with a fixed seed, read beside the text the pass was
  given: the hypotheses, quantifiers and conclusions are kept; where a statement changed, the pass had added a strengthening that
  it proved in the same run.
- The twelve corrections, read against their sources. The three that concern the edition's own additions were checked by hand and
  are corrected in place: Remark AS 002B (Cohomology of Sheaves), Remark AS 007J (GAGA), and Lemma AS 003Q (More on Morphisms),
  which has a new statement and proof. The example in that proof also shows that the injectivity of Pic(X')[n] -> Pic(X)[n]
  asserted in Lemma 0C6S of the Stacks project fails in characteristic zero without a further hypothesis.
- The 116 proofs that the pass shortened to under a quarter of their length: they now cite other results of this edition or the
  earlier texts the results come from.
- The 47 merges: each points to a kept result.

Not checked here: the proofs of the strengthenings the pass added, beyond the pass's own check of each.

### What changed in the chapters

- The additions chapters are rebuilt from the pass (70 chapters). Each opens with an exposition of what it proves and closes
  with what was learned. Its sections stand beside the sections of the Stacks chapter that the results extend (374
  sections). Each result is followed by where it is from, its relation to the Stacks project, and the pass's check.
- A merged result keeps its tag: its place holds a short remark that points to the result it was merged into.
- 11 results whose rewritten text did not typeset are given in the text the pass read; their records say so.
- The tags of the results are unchanged. The sections are new: 458 new tags; the 707 tags of the former sections (one
  section per source paper) are set apart in [tags/AS-removed](../tags/AS-removed) and never reused.
- The edition's own additions inside the Stacks chapters are unchanged here, apart from the three corrections above.

Each result's record (RECORDS.jsonl in its chapter's folder) holds the pass's decision, the literature with locators, the check,
any gap, and whether the text was rewritten. AI-written; not checked by human experts; not part of the Stacks project. CC0 1.0.
